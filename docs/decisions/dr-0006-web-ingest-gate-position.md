---
subject: web-ingest-gate:decision:web-ingest-gate-position
role: decision
state: canonical
decision_id: DR-0006
decision_status: accepted
date: 2026-12-26
relations:
  current_owner:
    - ../../pyproject.toml
    - ../architecture/controlled-web-ingestion-topology.md
  supersedes: DR-0004
---

# DR-0006: Web Ingest Gate is the admission gate and redacted-evidence contract

## Context

DR-0004 named the repository Controlled Web Ingestion and described it as a controlled ingress
capability. The expert committee of 2026-12-26 found that acquisition and extraction are served
well by mature tools (Scrapy, Crawlee, Crawl4AI, Firecrawl, Trafilatura, Jina Reader), and that the
repository's own value lies elsewhere: the fail-closed admission judgement, the body-redacted
receipt, explicit promotion and auditable evidence. The repository owner chose that narrower
position and the name `web-ingest-gate`.

## Decision

This repository is **Web Ingest Gate**. Its canonical project name is `web-ingest-gate`; its prose
name is _Web Ingest Gate_.

It is the admission gate and redacted-evidence contract for web ingestion: it decides whether a
requested target, route and budget are admissible, and emits a body-redacted receipt that later
systems can audit. Acquisition and extraction belong to replaceable adapters; the repository does
not compete with them and is not a content store, standing crawler or RAG writer.

## Alternatives Rejected

- **Keep the identity of DR-0004:** rejected because the name "Controlled Web Ingestion" reads as a
  general acquisition product and hides where the repository's value lies.
- **Widen into an acquisition and extraction toolkit:** rejected because mature tools already cover
  it and the repository's invariants do not.

## Consequences and Boundary

The canonical name, profile id, gate ids, documentation subjects and schema titles move to
`web-ingest-gate`; the Change `rename-to-web-ingest-gate` does this. The invariants of DR-0004 stay:
no body, HTML, Markdown or raw response in tracked records, explicit promotion, no default RAG
sink, Firecrawl only on demand and loopback-only. Where current behavior falls short of this
narrower contract (for example, crawled pages not each admitted, the allowlist not read on
`ingest`), the gap is work for a later Change and this record claims no behavior change.

Historical records that name Controlled Web Ingestion, and the path
`docs/architecture/controlled-web-ingestion-topology.md` that they link, stay as written.

## Evidence and Revisit

Decided by the repository owner on 2026-12-26 after the expert committee report; the GitHub
repository and local checkout were renamed first. Revisit only if the owner admits acquisition or
extraction into the product boundary.
