---
subject: controlled-web-ingestion:decisions
role: index
state: canonical
relations: {}
---

# Decisions

The accepted decisions establish repository identity, ETHOS adoption scope and the delivery-train
boundary, and independent hosted delivery.

| Record                                                 | Ruling                                                                 | Status   |
| ------------------------------------------------------ | ---------------------------------------------------------------------- | -------- |
| [DR-0001](dr-0001-ethos-adopter-boundary.md)           | Adopt ETHOS as governance, not runtime ownership                       | accepted |
| [DR-0002](dr-0002-delivery-train-boundary.md)          | Separate the published root from the ETHOS authoring train             | accepted |
| [DR-0003](dr-0003-dual-hosted-delivery.md)             | Operate GitHub and GitLab as independent delivery planes               | accepted |
| [DR-0004](dr-0004-controlled-web-ingestion-position.md) | Controlled Web Ingestion is the repository identity                   | accepted |

## Dependencies

`DR-0004` establishes repository identity. `DR-0001` constrains how ETHOS may govern that identity
without assuming runtime ownership. `DR-0002` separates authoring from the release root. `DR-0003`
requires GitHub and GitLab to remain independent, complete delivery planes.
