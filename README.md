# network-flow-capacity-lab

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Compute theoretical maximum flow and minimum-cut bottlenecks in a directed capacity graph.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Nodes, directed links, capacities and source/destination |
| Output | Maximum flow, per-link flow and minimum cut |
| Limits | Abstract model, not real throughput measurement or routing configuration. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py input.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Networking #MaximumFlow #GraphAlgorithms #CapacityPlanning #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
