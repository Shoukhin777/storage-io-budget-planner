# Storage IO Budget Planner

Created and owned by Shoukhin.

Estimate whether a mixed read/write workload fits declared aggregate IOPS and byte-rate budgets.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "capacity_iops": 10000,
  "capacity_bytes_per_second": 100000000,
  "classes": [
    {
      "id": "read-small",
      "iops": 4000,
      "bytes_per_op": 4096
    },
    {
      "id": "write-large",
      "iops": 1000,
      "bytes_per_op": 65536
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Positive IOPS and byte-per-second ceilings, independent workload classes with requested IOPS and positive bytes per operation. |
| Output | Requested operations and bytes per second, per-class demand, exact uniform scale limit, limiting resource and fit status. |
| Limitations | A two-resource linear model; assumes all classes scale proportionally. Does not model latency, queue depth, cache, parity, amplification or device-specific behavior. No actual disk I/O or tuning. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Storage #Iops #CapacityPlanning #Performance #Io #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
