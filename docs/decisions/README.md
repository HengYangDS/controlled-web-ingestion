---
subject: controlled-web-ingestion:docs:decisions
role: index
state: canonical
relations:
  part_of: ../README.md
---

# Decision Records

Purpose: list the decision records of Controlled Web Ingestion by number, with the status of each
and the day it was decided.

See also: the Docs Registry contract at `docs/governance/docs-registry.md`, which `ethos status
--json` names among the documentation sources; it fixes this page's form and the metadata, body and
marks of each record.

| Record                                                                                                       | Status                       | Date       |
| ------------------------------------------------------------------------------------------------------------ | ---------------------------- | ---------- |
| [DR-0001: Adopt ETHOS as governance, not runtime ownership](dr-0001-ethos-adopter-boundary.md)               | Accepted, updated by DR-0005 | 2026-10-14 |
| [DR-0002: Separate the published root from the ETHOS authoring train](dr-0002-delivery-train-boundary.md)    | Accepted, updated by DR-0005 | 2026-10-14 |
| [DR-0003: Operate GitHub and GitLab as independent delivery planes](dr-0003-dual-hosted-delivery.md)         | Superseded by DR-0005        | 2026-10-14 |
| [DR-0004: Controlled Web Ingestion is the repository identity](dr-0004-controlled-web-ingestion-position.md) | Accepted                     | 2026-10-14 |
| [DR-0005: GitHub is the sole hosted delivery plane](dr-0005-github-sole-hosted-delivery.md)                  | Accepted                     | 2026-12-23 |

Accepted: in force. Superseded: a later record replaced it whole. Deprecated: no longer in force,
with no successor. Rejected: a ruling not to adopt, in force. A record that updates another
replaces or adds to a marked part of it.
