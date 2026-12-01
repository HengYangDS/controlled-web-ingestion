# Controlled Web Ingestion

A policy-bound, evidence-driven ingress capability for explicitly authorized
public web sources. It proves admission, acquires through a replaceable
adapter, and emits only a body-redacted receipt. It is not a standing crawler,
content store, RAG writer or framework showcase.

```text
intent -> policy -> route -> acquisition -> receipt -> promotion -> bridge -> evidence
```

## Status

Frozen since 14 November 2026. The repository runs ETHOS 0.2.0-beta.12 and the supply of 14
November; uv stays at 0.13.7, the version its hosted job images are pinned to. It takes ETHOS binds
and the owner's fleet-wide platform decisions, which move no version; its lock resolves for macOS
and Linux only since 1 December 2026. It takes no supply Change that moves a version, and it thaws
when a named consumer adopts it or a security advisory needs a fix.

## Boundary

- Firecrawl is on-demand, disposable and loopback-only; it is one adapter, not
  the repository identity.
- Crawl4AI, Crawlee, Scrapy plus Trafilatura, and Jina Reader are comparison or
  adapter candidates in the benchmark evidence lane.
- Raw bodies, HTML, Markdown, raw responses, credentials, private targets and
  account state never enter tracked receipts, evidence or Git history.
- No default MCP/Agent tool, Hermes/Open WebUI integration, direct RAG sink,
  shared listener or persistent crawler is authorized.
- GitHub and GitLab are independent, complete repository and CI/CD planes;
  neither is a snapshot or substitute for the other.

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
