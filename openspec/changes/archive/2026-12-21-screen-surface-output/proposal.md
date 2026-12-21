# Proposal

## Why

ETHOS's product design contract (`Screen Surface`) asks each governed repository to render a
command's result through one presentation module, to write machine documents as two-space
indented JSON headed by `schema_version` and the outcome, and to send diagnostics to standard
error through the language's structured logger. The repository paradigm reports nine gaps for
this repository at `ee18d34`: five `screen-output` gaps (`src/web_ingestion/cli.py`,
`tools/benchmark/run_framework_comparison.py`, `tools/ci/check_documentation.py`,
`tools/ci/check_source_topology.py`, `tools/ci/validate_schemas.py`) and four
`structured-logging` gaps (`tools/ci/check_documentation.py`, `tools/ci/check_source_topology.py`,
`tools/ci/project.py`, `tools/ci/validate_schemas.py`). The R-65 relay asks each governed
repository to repair its gaps in its own Change.

## What Changes

- A presentation module `src/web_ingestion/presentation.py` owns both renderings of a command
  result: a two-space indented JSON document headed by `schema_version` then `ok`, or a refusal's
  `problem` of title, evidence, impact and fix, and a human frame headed by the command and its
  state. It also configures the `logging` logger once for diagnostics on standard error: a human
  record on a terminal and one JSON object per line otherwise, with `LOG_FORMAT` overriding.
- `web-ingest` renders its four subcommands and their refusals through the module. A refusal exits
  non-zero with a document or frame instead of a traceback; `--json` forces the document.
- The benchmark runner and the four CI scripts render their results through the module and log
  their diagnostics through the configured logger. Their JSON documents gain the header and the
  two-space indent.
- `system/surfaces.toml` declares `COLUMNS`, `FIRECRAWL_ENDPOINT` and `LOG_FORMAT` as runtime
  inputs, because ETHOS admits an environment variable only when a native declaration owns it.
- Tests, `docs/reference/cli.md` and `CHANGELOG.md` record the output contract.

Not breaking: commands, arguments, evidence schemas and exit-status meaning do not change.
Consumers parse the JSON documents, so the added header and whitespace change no parsed value.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The command contract lives in `docs/reference/cli.md`, and no OpenSpec capability
requirement changes, so `skip_specs: true` applies.

## Impact

`src/web_ingestion/presentation.py` (new), `src/web_ingestion/cli.py`,
`tools/benchmark/run_framework_comparison.py`,
`tools/ci/validate_schemas.py`, `tools/ci/check_documentation.py`,
`tools/ci/check_source_topology.py`, `tools/ci/project.py`, `system/surfaces.toml` (new), their
tests, `docs/reference/cli.md` and `CHANGELOG.md`.

Out of scope: declaring `[screen].modules` in `.ethos/profile.toml` and moving the ETHOS pin. The
installed 0.2.0-beta.14 refuses the `[screen]` section (`extra_forbidden:screen`), so a follow-up
Change adds the declaration and the pin move when a release carries the Screen Surface model.
