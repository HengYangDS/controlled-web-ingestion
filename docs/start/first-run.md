---
subject: web-ingest-gate:start
role: how-to
state: canonical
relations:
  governed_by: docs/architecture/controlled-web-ingestion-topology.md
---

# Web Ingest Gate

Web Ingest Gate is the admission gate and redacted-evidence contract for web
ingestion. It admits or refuses a requested public target, route and budget and
emits a body-redacted receipt; acquisition and extraction belong to replaceable
adapters. It is neither a standing crawler nor a content store. A request proceeds only through:

```text
intent -> policy -> route -> acquisition -> redacted receipt -> explicit promotion -> sinkless bridge -> evidence
```

## First proof

```bash
uv run --locked web-ingest --help
uv run --locked python tools/ci/run_tests.py
uv run --locked python tools/ci/validate_schemas.py
```

The only interactive data-plane command is `web-ingest`; it has `ingest`, `promote`, `prepare-rag`
and `validate-workloads` subcommands. Browser and crawl modes run one disposable, loopback-only
Firecrawl topology under native Compose. They require explicit local runtime authorization and are
not ordinary CI work.

## Read in this order

1. [Position decision](../decisions/dr-0006-web-ingest-gate-position.md)
2. [Topology](../architecture/controlled-web-ingestion-topology.md)
3. [Contracts](../reference/contracts.md)
4. [CLI reference](../reference/cli.md)
5. [Runtime validation](../reference/runtime-validation.md)
6. [Evidence index](../evidence/README.md)
7. [ETHOS adopter governance](adopter-governance.md)
