# Tasks

## 1. Ruff target

- [x] 1.1 Set `target-version = "py314"` in `.config/checks/ruff/ruff.toml`, lay out the Python
      files the formatter changes at that target and apply Ruff's safe fixes for the findings
      ETHOS's rule floor raises there; done when ETHOS's format check passes and its rule floor
      reports no finding at `py314`. Three files are laid out again, three findings are fixed, and
      both pass.

## 2. Documents

- [x] 2.1 Point `docs/reference/conventions.md` at Ruff's configuration and the floor it follows,
      and the gate list and acceptance criterion of
      `docs/architecture/controlled-web-ingestion-topology.md` at the matrix
      `.config/ci/pipeline.cue` declares; done when no current document outside the July 2026
      records names Python 3.12 or 3.13 and the documentation check passes. A search of the current
      documents finds none, and the documentation registry gate passes.

## Workflow follow-up

- Resulting-HEAD proof, integration, official archive and exact lane retirement are native ETHOS and
  OpenSpec records.
- Hosted acceptance follows publication: the published `dev` push starts the GitHub workflow by
  itself, and it and the GitLab pipeline pass. `main` follows through one pull request and one merge
  request.
