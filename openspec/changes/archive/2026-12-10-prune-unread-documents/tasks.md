# Tasks

## 1. Documents

- [x] 1.1 Move the dependency paragraph into `docs/decisions/decision-index.md` and remove
      `docs/decisions/decision-dependency-map.md`; done when the documentation check passes. The
      index carries the paragraph under its own heading, and `check_documentation.py` passes on 28
      canonical documents.
- [x] 1.2 Remove `docs/_meta/taxonomy.toml`, `docs/decisions/decision-code-links.md` and
      `evolution/ledger.toml`; done when no current file outside the archived Changes names a
      removed path and the documentation check passes. A search of the tracked tree finds no such
      reference, and the documentation check passes.

## Workflow follow-up

- Resulting-HEAD proof, integration, official archive and exact lane retirement are native ETHOS and
  OpenSpec records.
- Hosted acceptance follows publication: the published `dev` push starts the GitHub workflow by
  itself, and it and the GitLab pipeline pass. `main` follows through one pull request and one merge
  request.
