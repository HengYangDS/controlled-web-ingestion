# Changelog

All notable changes to Controlled Web Ingestion are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- The Python lock resolves for macOS and Linux only, so it no longer carries Windows wheels or
  packages that neither system installs. No package version changed.

## [0.1.0] - 2026-11-12

### Added

- The `web-ingest` command line, the repository's single entry point. `ingest` admits, collects and
  stages one request; `promote` explicitly promotes one staging receipt; `prepare-rag` prepares a
  body-redacted bridge manifest without delivering content to a sink; `validate-workloads` runs the
  reviewed workload set and writes one body-redacted evidence record.
- Policy-bound admission of explicitly authorized public web sources, acquisition through a
  replaceable adapter, and receipts that keep raw bodies, credentials and private targets out of
  tracked records.
- The repository checks, run locally with `mise run check` and in both Forges' pipelines: tests,
  schema and declaration evidence, documentation, source topology, the CI projection, formatting
  and secret scanning.
- `VERSION` as the only version source, and the MIT License.

[Unreleased]: https://github.com/HengYangDS/controlled-web-ingestion/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/HengYangDS/controlled-web-ingestion/releases/tag/v0.1.0
