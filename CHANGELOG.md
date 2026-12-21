# Changelog

All notable changes to Controlled Web Ingestion are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- `web-ingest`, the CI checks and the benchmark runner render their results through
  `web_ingestion.presentation`: one JSON document with `schema_version` and `ok` off a terminal or
  with `--json` on the `web-ingest` subcommands, a human frame on a terminal, and a `problem` of
  title, evidence, impact and fix on refusal; a `web-ingest` refusal now exits with status 1
  instead of raising. Diagnostics go to stderr through the `web_ingestion` logger, as a human
  line on a terminal and one JSON object per line otherwise, with `LOG_FORMAT` overriding the
  stream.
- The repository declares the ETHOS release that governs it: `.config/mise/config.toml`
  pins `github:HengYangDS/ethos` 0.2.0-beta.14 with `locked_verify_provenance` on, in
  place of the `http:ethos` table that adoption now reports as a conflict; an install
  checks each archive against its GitHub artifact attestation as well as its published
  digest, and the lock records `provenance = "github-attestations"` for all three
  platforms. `.ethos/profile.toml` lists that path and this file among the paths a
  Change may touch. No product behavior changes.
- Formatting has one owner, ETHOS's format ownership: `mise run check` runs
  `ethos lane format --check` and `mise run fix` runs `ethos lane format --apply` in place of
  their Prettier, Taplo and Ruff steps, and the proof drops its three repository format gates
  for ETHOS's `source-format`. Mise no longer installs `node`, `npm:prettier`, `ruff` or
  `taplo`, and `.config/checks/prettier/prettierignore` is removed; `.gitattributes` is now the
  one list of the vendored roots. OpenSpec's configuration, its specifications and the active
  Changes are no longer rewritten by a formatter, so no format check covers them; OpenSpec
  validation judges structure, not layout. No product behavior changes.
- The supply moves to the newest stable releases older than 24 hours, ending the freeze of 14
  November: the Python lock updates 34 packages and drops four that upstream no longer needs
  (`courlan` 1.5.0 drops `babel` and `tld`; `trafilatura` 2.4.0 drops `justext`, which brought
  `lxml-html-clean`); Mise moves `cue` 0.18.0 and uv 0.13.13; the GitLab job images move to
  uv 0.13.13 by digest and `astral-sh/setup-uv` to v10.4.2 by commit. Python stays at 3.14.10.
- The supply moves again to the newest stable releases older than 24 hours: the Python lock
  updates 20 packages, `tokenizers` 0.23.3 → 1.0.0 the one major update, and drops none; Mise
  moves `cue` 0.18.1, Python 3.14.11 and uv 0.14.0; the GitLab job image moves to uv 0.14.0 by
  digest. Gitleaks stays at 8.30.1 and ETHOS at 0.2.0-beta.14.
- The Python lock resolves for macOS and Linux only, so it no longer carries Windows wheels or
  packages that neither system installs. No package version changed.
- The Mise lock's Python moves from python-build-standalone build 20261026 to 20261201, still
  CPython 3.14.10, on its three platforms, each checksum equal to the release's published digest.
- The Python floor rises to 3.14: `requires-python` reads `>=3.14`, the GitHub matrix and the
  GitLab pipelines run 3.14 alone, and `backports-zstd` leaves the lock because the 3.14 standard
  library supplies zstd. A consumer on 3.12 or 3.13 can no longer install wib.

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
