---
subject: controlled-web-ingestion:publication-boundary
role: reference
state: canonical
relations: {}
---

# Publication Boundary

This repository is a portable, body-redacted publication of Controlled Web
Ingestion. It includes source, reviewed declarations, schemas, tests,
documentation and curated evidence. It excludes raw responses, credentials,
mutable logs, virtual environments, caches, container state and private runtime
configuration.

GitHub is the repository's sole complete hosted repository and CI/CD plane. It
must contain the reviewed candidate head before publication and must record its
own protected-main review and hosted verification result; see
`docs/decisions/dr-0005-github-sole-hosted-delivery.md`.
