# Controlled Web Ingestion

A policy-bound, evidence-driven ingress capability for explicitly authorized
public web sources. It proves admission, acquires through a replaceable
adapter, and emits only a body-redacted receipt. It is not a standing crawler,
content store, RAG writer or framework showcase.

```text
intent -> policy -> route -> acquisition -> receipt -> promotion -> bridge -> evidence
```

## Status

The repository runs ETHOS 0.2.0-beta.18 and takes the fleet's supply: the newest stable releases
older than 24 hours. It was frozen from 14 November to 8 December 2026, when the owner thawed it
for the fleet-wide supply refresh. Its lock resolves for macOS and Linux only since 1 December 2026.

## Boundary

- Firecrawl is on-demand, disposable and loopback-only; it is one adapter, not
  the repository identity.
- Crawl4AI, Crawlee, Scrapy plus Trafilatura, and Jina Reader are comparison or
  adapter candidates in the benchmark evidence lane.
- Raw bodies, HTML, Markdown, raw responses, credentials, private targets and
  account state never enter tracked receipts, evidence or Git history.
- No default MCP/Agent tool, Hermes/Open WebUI integration, direct RAG sink,
  shared listener or persistent crawler is authorized.
- GitHub is the repository's sole hosted delivery plane: it carries the
  repository, GitHub Actions and the protected publication path.

## Start

```bash
uv run --locked web-ingest --help
uv run --locked python tools/ci/run_tests.py
uv run --locked python tools/ci/validate_schemas.py
```

Read [the start guide](docs/start/first-run.md), then the
[topology](docs/architecture/controlled-web-ingestion-topology.md),
[contracts](docs/reference/contracts.md),
[Research contract](docs/reference/research-contract.md), and
[evidence index](docs/evidence/README.md).

## License

The code is licensed under the [MIT License](LICENSE).
