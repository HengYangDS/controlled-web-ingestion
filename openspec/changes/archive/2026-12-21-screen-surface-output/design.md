# Design

## Context

See [proposal.md](proposal.md). ETHOS's Screen Surface contract
(`docs/governance/product-design-contract.md`) is the standard. The installed 0.2.0-beta.14 does
not yet model `[screen]` in the repository profile, so this Change repairs the code now and the
declaration follows with the release that carries the model.

## Goals / Non-Goals

**Goals:**

- One presentation module derives both renderings of a command result and configures the
  structured logger once.
- Every JSON document written to standard output is a two-space indented object headed by
  `schema_version` then `ok`, or by a refusal's `problem`.
- Diagnostics go through `logging` to standard error; no other module writes to a stream directly.

**Non-Goals:**

- Declaring `[screen].modules` or moving the ETHOS pin; the installed profile model refuses
  `[screen]` (`extra_forbidden:screen`).
- Changing a command's arguments, exit-status meaning, evidence schema or stored record.
- Colour or ANSI styling; the contract permits colour only on a terminal, so emitting none is
  conforming.

## Decisions

1. **One presentation module, `src/web_ingestion/presentation.py`.** It owns `Result`, `Problem`,
   `render_document`, `render_frame`, `emit` and `configure_logging`. `web-ingest` builds a
   `Result` for each subcommand and its refusals; the CI scripts and the benchmark runner build a
   `Result` and call `emit`, and log failures through the configured logger. Alternative:
   declare the existing files as screen modules and only indent their JSON, as ETHOS did for its
   own repository. Rejected because the contract asks each program's presentation module to
   derive both renderings and its structured logger to own diagnostics; routing all six call
   sites through one module leaves one place that writes to the screen.
2. **The stream chooses the rendering; `--json` forces the document.** When standard output is a
   terminal and `--json` is absent, `emit` writes the human frame; otherwise it writes the machine
   document. This keeps piped and CI output parseable as JSON and keeps every existing caller
   that parses standard output working. Alternative: human frame always unless `--json`, as
   ETHOS's own CLI does. Rejected because the CI scripts have no `--json` flag and their callers
   read JSON from a pipe.
3. **Refusals are results.** `web-ingest` catches the domain errors it already raises
   (`IngestionError`, `PromotionError`, `BridgeError`, `ValidationFailure`), the runtime and
   schema failures (`RuntimeFailure`, `SchemaValidationError`), `ValueError` (an invalid URL
   port or a malformed adapter payload), operating-system or transport errors (`OSError`,
   `RuntimeError`) and subprocess errors (`subprocess.SubprocessError`, including a runtime
   command's timeout), and renders a refusal document or frame with `problem` title, evidence,
   impact and fix, exiting 1. Other exceptions still propagate.
4. **Logging is configured once in the presentation module.** One handler on the `web_ingestion`
   logger resolves `sys.stderr` at emit time, so a redirected stream is honoured. It formats
   human on a terminal and one JSON object per line otherwise; `LOG_FORMAT` (`human` or `json`)
   overrides. Records carry one of the contract's four levels (`error`, `warn`, `info`,
   `debug`; `info` by default, `debug` enabled by the caller), the message and any structured
   attributes; results are never logged.
5. **Runtime inputs are declared in `system/surfaces.toml`.** ETHOS admits an environment
   variable only when a native declaration owns it, and it judges a patch against the previous
   commit, so `system/surfaces.toml` declaring `COLUMNS`, `FIRECRAWL_ENDPOINT` and `LOG_FORMAT`
   lands in its own commit before the code that reads them; `FIRECRAWL_ENDPOINT` was already read
   at the base and is declared because the same file's postimage is observed as a whole.

## Risks / Trade-offs

- A consumer comparing the raw text of a script's standard output sees the new header and
  indentation → every in-repo consumer parses the JSON; no in-repo consumer compares raw text.
- A terminal invocation of `web-ingest` now prints a human frame instead of JSON → `--json`
  restores the document; scripts and tests run with a non-terminal stream and keep the document.
- The paradigm still reports the screen gaps until the `[screen]` declaration lands with the next
  ETHOS release → the obligations are report-only, and the follow-up Change records the
  declaration and pin move.
- A malformed command line still exits 2 with argparse's usage text on standard error and no
  document → `parse_args` keeps argparse's exit-status meaning (a non-goal) and the parser tests
  rely on its `SystemExit`; a refusal document for usage errors is left to a separate Change.

## Migration Plan

One lane: `system/surfaces.toml` declaring the three runtime inputs lands in its own commit
before the code that reads them, followed by the presentation module, the six call sites, their
tests, the CLI reference and the changelog, then the review fixes; the repository's checks and
the full proof at the head; then the normal landing. Rollback is the revert of that commit set.
