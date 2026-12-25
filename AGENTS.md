# Web Ingest Gate Instructions

This repository is Web Ingest Gate: the admission gate and redacted-evidence
contract for web ingestion, implemented as portable, body-redacted code. It is
not a standing scraping service.

Use the installed ETHOS product. Run `ethos status --json` in the target
worktree and follow its current result; the version-matched guidance it reports
under `governance_context.agent_guidance.path` is the operating contract.
OpenSpec owns accepted Change intent and its task progress. Before changing
tracked files, obtain a passing current `ethos lane prewrite` decision for the
exact root and paths. This file grants no mutation authority, and no host state,
projection or visible Work Lane does.

## Non-negotiable boundaries

- Preserve `requires-python >=3.14,<3.15`; use the locked
  project environment rather than global Python packages.
- Do not persist body, HTML, Markdown, raw responses, credentials, private
  targets or account-state data in records, evidence, fixtures or Git history.
- `web-ingest` is the sole user-facing entry point. Do not expose raw
  Firecrawl as MCP, a default Agent tool, Hermes/Open WebUI integration or an
  automatic RAG writer.
- Firecrawl is on-demand, disposable and loopback-only. Do not add a daemon,
  reuse a pre-existing Redis/Postgres/listener, or change Docker daemon settings
  to make a validation pass.
- New targets require an explicit allowlist, purpose, budget, robots/MIME
  policy and evidence. Do not generalize from the reviewed public workloads.

## Verification

- Unit, contract and integration tests: `uv run --locked python tools/ci/run_tests.py`.
- Schema/declaration/evidence validation: `uv run --locked python tools/ci/validate_schemas.py`.
- Runtime validation is explicit: `uv run --locked web-ingest validate-workloads --evidence PATH`.

## Text layout

Follow [repository conventions](docs/reference/conventions.md): one blank line
separates adjacent semantic units; Python module-level definitions use two;
machine-readable files do not use decorative blank lines. Preserve final LF,
UTF-8, and no trailing whitespace.
