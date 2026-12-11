# network-flow-capacity-lab

Created and owned by Shoukhin.

Solve directed network maximum flow and identify a minimum cut with exact integer capacities.

Python 3.10+. Standard library only. Save the example as input.json and run `python tool.py input.json`.

```json
{
  "nodes": [
    "source",
    "relay",
    "sink"
  ],
  "links": [
    {
      "id": "a",
      "source": "source",
      "destination": "relay",
      "capacity": 8
    },
    {
      "id": "b",
      "source": "relay",
      "destination": "sink",
      "capacity": 5
    },
    {
      "id": "c",
      "source": "source",
      "destination": "sink",
      "capacity": 2
    }
  ],
  "source": "source",
  "destination": "sink"
}
```

Uses Edmonds-Karp residual-network augmentations with exact integer capacities. Parallel and opposite directed links are distinct; zero-capacity links are allowed. At most 200 nodes and 2000 links are accepted. Reports the modeled maximum flow, per-link allocation and a residual-reachable minimum cut. Flow may be split without overhead, latency or protocol constraints; this is an upper bound on throughput within the supplied abstract model, not an actual benchmark or routing configuration. No network access is performed.

Tests: `python -m unittest -v`.

MIT License. See LICENSE.
