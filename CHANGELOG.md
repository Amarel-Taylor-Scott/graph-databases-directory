# Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-06-22

### Added
- Curated directory of 20 graph databases across 3 categories (property-graph
  databases, RDF triplestores, and embedded/in-process graph engines), with
  open-source / source-available / proprietary metadata and the exact license for
  each (verified from the project's own `LICENSE` file).
- `graphdb-dir` CLI: list (filters: category/open-source/proprietary), search,
  categories, stats, export (json/csv), generate.
- Auto-generated README, registry-integrity tests, and CI (incl. README-in-sync check).
