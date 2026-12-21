---
name: graph-databases-directory
description: Pure-stdlib curated directory and CLI for graph databases across labelled-property graphs, RDF/SPARQL triplestores, and embedded in-process graph engines with exact OSI vs source-available license classification.
---

# graph-databases-directory

Use this skill to list, search, filter by license/category, export, and regenerate the curated directory of labelled-property graph databases, RDF/SPARQL triplestores, and embedded graph engines (`graphdb-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Verified licensing model (`data.py`): distinguishes OSI-approved open-source licenses (`open_source=True`), non-OSI source-available licenses such as BSL 1.1 and SSPLv1 (`open_source=False` with exact license name), and closed commercial offerings (`Proprietary`).
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all graph databases or filter by category / OSI open-source status
python3 main.py list
python3 main.py list --category embedded
python3 main.py list --open-source

# 2. Search across database names, query languages, notes, and tags
python3 main.py search sqlite
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/graph_dbs.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Integration

Inside an **Analog `0-100` Org Brain** (`org-brain-generator`), typed property-graph nodes and edges store continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, Authority, and Contention weights calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` exploratory or contested edges traversable in the manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Curated database registry: [data.py](data.py)
- License terms: [LICENSE](LICENSE)
