# Created and owned by Shoukhin.
"""Offline mixed storage IOPS and throughput budget calculation."""
import argparse,json
from fractions import Fraction

def integer(x,lo):
    if type(x) is not int or not lo<=x<=10**15:raise ValueError("invalid integer")
    return x
def rational(x):return {"numerator":x.numerator,"denominator":x.denominator}
def plan(d):
    if not isinstance(d,dict):raise ValueError("object required")
    cap_ops=integer(d.get("capacity_iops"),1);cap_bytes=integer(d.get("capacity_bytes_per_second"),1)
    classes=d.get("classes")
    if not isinstance(classes,list) or len(classes)>10000:raise ValueError("invalid classes")
    rows=[];seen=set()
    for c in classes:
        if not isinstance(c,dict):raise ValueError("class object required")
        i=c.get("id")
        if not isinstance(i,str) or not i.strip() or len(i)>128 or i in seen:raise ValueError("invalid ID")
        seen.add(i);ops=integer(c.get("iops"),0);size=integer(c.get("bytes_per_op"),1)
        rows.append({"id":i,"iops":ops,"bytes_per_op":size,"bytes_per_second":ops*size})
    total_ops=sum(x["iops"] for x in rows);total_bytes=sum(x["bytes_per_second"] for x in rows)
    ratios={"iops":Fraction(cap_ops,total_ops),"bytes_per_second":Fraction(cap_bytes,total_bytes)} if total_ops else {}
    scale=min([Fraction(1)]+list(ratios.values()))
    limiting=sorted(k for k,v in ratios.items() if v==scale and v<=1)
    return {"requested_iops":total_ops,"requested_bytes_per_second":total_bytes,
            "capacity_iops":cap_ops,"capacity_bytes_per_second":cap_bytes,
            "fits":total_ops<=cap_ops and total_bytes<=cap_bytes,
            "uniform_scale_limit":rational(scale),"limiting_resources":limiting,
            "classes":sorted(rows,key=lambda x:x["id"])}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=plan(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid storage budget")
if __name__=="__main__":main()
