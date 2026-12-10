---
subject: controlled-web-ingestion:decision-index
role: index
state: canonical
relations:
  canonical_for: decision lookup and dependencies
---

# Decision Index

- [0001 — ETHOS adopter boundary](dr-0001-ethos-adopter-boundary.md)
- [0002 — Delivery-train boundary](dr-0002-delivery-train-boundary.md)
- [0003 — Dual hosted delivery](dr-0003-dual-hosted-delivery.md)
- [0004 — Controlled Web Ingestion position](dr-0004-controlled-web-ingestion-position.md)

## Dependencies

`0004` establishes repository identity. `0001` constrains how ETHOS may govern that identity
without assuming runtime ownership. `0002` separates authoring from the release root. `0003`
requires GitHub and GitLab to remain independent, complete delivery planes.
