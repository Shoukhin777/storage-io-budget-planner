# Created and owned by Shoukhin.
import unittest
from tool import plan
def c(i,n,b):return dict(id=i,iops=n,bytes_per_op=b)
def run(*items,ops=100,rate=1000):return plan(dict(capacity_iops=ops,capacity_bytes_per_second=rate,classes=list(items)))
class Tests(unittest.TestCase):
    def test_fit(self):
        r=run(c("a",10,20),c("b",20,10))
        self.assertTrue(r["fits"]);self.assertEqual(r["requested_bytes_per_second"],400)
    def test_iops(self):
        r=run(c("a",200,1));self.assertEqual(r["uniform_scale_limit"],{"numerator":1,"denominator":2});self.assertEqual(r["limiting_resources"],["iops"])
    def test_bytes(self):
        r=run(c("a",50,100));self.assertEqual(r["uniform_scale_limit"],{"numerator":1,"denominator":5});self.assertFalse(r["fits"])
    def test_tie(self):
        r=run(c("a",200,10));self.assertEqual(r["limiting_resources"],["bytes_per_second","iops"])
    def test_exact_boundary(self):
        r=run(c("a",100,10));self.assertTrue(r["fits"]);self.assertEqual(len(r["limiting_resources"]),2)
    def test_empty(self):
        r=run();self.assertTrue(r["fits"]);self.assertEqual(r["limiting_resources"],[])
    def test_zero_class(self):self.assertEqual(run(c("a",0,10))["requested_iops"],0)
    def test_invalid(self):
        for items in ([c("a",False,1)],[c("a",1,0)],[c("a",-1,1)],[c("a",1,1)]*2):
            with self.assertRaises(ValueError):run(*items)
        with self.assertRaises(ValueError):run(ops=0)
