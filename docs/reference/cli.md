---
subject: controlled-web-ingestion:cli
role: reference
state: active
relations:
  canonical_for: user-facing command contract
---

# CLI Reference

`web-ingest` is the only user-facing runtime entry point.

```bash
web-ingest ingest --url URL --purpose TEXT --mode static|browser|crawl \
  --max-pages N --timeout-seconds N --stage-root ABSOLUTE_PATH [--json]
web-ingest promote --stage-root ABSOLUTE_PATH --receipt RECEIPT --confirm [--json]
web-ingest prepare-rag --bridge-root ABSOLUTE_PATH --receipt RECEIPT --confirm [--json]
web-ingest validate-workloads --evidence ABSOLUTE_PATH [--json]
```

Static mode uses the in-memory Trafilatura adapter. Browser and crawl modes preflight before any
container starts, then run one disposable, loopback-only Firecrawl topology under native Compose
and remove it after the request. `prepare-rag` writes a `sink: null` bridge manifest; it never
delivers content to a RAG sink. `validate-workloads` runs the reviewed workload set described in
[Runtime Validation](runtime-validation.md).

## Output

Every command writes one result through `web_ingestion.presentation`. On a terminal it renders a
human frame: the command and its state on the first line, then the labelled fields, then the next
command or the fix. Off a terminal, or when `--json` follows the subcommand, it writes one JSON
object with `schema_version` and `ok` first, then the command's fields, or a `problem` object with
`title`, `evidence`, `impact` and `fix`. A refusal writes the same result and exits with status 1.

The CI checks and the benchmark runner write the same result to standard output and log their
diagnostics to stderr through the `web_ingestion` logger: a human line on a terminal and one JSON
object per line otherwise. `LOG_FORMAT=human` or `LOG_FORMAT=json` overrides the stream.
