# Tasks

## 1. Presentation module and CLI

- [x] 1.1 Create `src/web_ingestion/presentation.py` with `Result`, `Problem`, `render_document`,
      `render_frame`, `emit` and `configure_logging`. Done when unit tests cover the document
      header (`schema_version`, `ok`, `problem`), the frame's first line and wrapping, and the
      logger's human and JSON selection with the `LOG_FORMAT` override.
- [x] 1.2 Render the four `web-ingest` subcommands and their refusals through the presentation
      module, add `--json`, and exit non-zero on a refusal. Done when the CLI contract tests pass
      and a refusal prints a document with `problem`.
- [x] 1.3 Record the output contract in `docs/reference/cli.md` and one `[Unreleased]` bullet in
      `CHANGELOG.md`. Done when the documentation check and formatter pass.
- [x] 1.4 Declare `COLUMNS`, `FIRECRAWL_ENDPOINT` and `LOG_FORMAT` as runtime inputs in
      `system/surfaces.toml`. Done when the lane's admission check reports no product reference
      gap.

## 2. Tools

- [x] 2.1 Render the four CI checks and the benchmark runner through the presentation module and
      log their diagnostics through the configured logger. Done when their tests pass and no
      module outside the presentation module writes to standard output or standard error.
- [x] 2.2 Run `mise run check` and the repository test suite at the head this Change archives.
      Done when every command passes.

## Workflow follow-up

- Archive the Change, run the full proof at the archived head under one host ticket, land,
  publish `dev` and `main` to both forges and retire the lane.
- When an ETHOS release carries the Screen Surface model, a follow-up Change moves the pin, adds
  `[screen].modules = ["src/web_ingestion/presentation.py"]` to `.ethos/profile.toml`, and
  verifies that the paradigm report names no screen gap.
