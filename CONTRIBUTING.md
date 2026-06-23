# Contributing

This is a curated directory of public **graph databases**. Listings are pointers
to upstream repos/products — no third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with the correct category
   (`property_graph` / `rdf_triplestore` / `embedded`), the `open_source` flag, the
   EXACT license, a short note, and the link. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Keep the focus on **graph databases** — not *vector databases* (similarity search
  over embeddings), and not general SQL/document stores unless their primary model
  is a graph.
- **Get the license right.** Graph-DB licensing is messy: confirm the SPDX id or
  license name from the project's **own `LICENSE` file**, not a blog post.
  - OSI/permissive/copyleft → `open_source=True` (🟢).
  - Business Source License / SSPL / other source-available → `open_source=False`
    with the named license (🔃).
  - Closed commercial → `open_source=False`, license `"Proprietary"` (🔒).
- `python main.py generate` must leave `README.md` unchanged in CI.
