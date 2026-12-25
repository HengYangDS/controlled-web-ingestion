# Design

## Context

See [proposal.md](proposal.md). The owner's constraint of 2026-12-25 allows two forms for
`requires-python`: `>=3.12,<3.15` or `>=3.14,<3.15`. The repository's accepted floor is 3.14
(raised on 2026-12-09), so the second form applies. `pyproject.toml` is the single owner of the
Python range: Ruff's `target-version = "py314"` follows the floor, Mise installs Python 3.14.11,
and the GitHub job runs one Python job from the Mise configuration. `uv.lock` copies
`requires-python` and its resolution markers, so the resolver rewrites it from the manifest.
`AGENTS.md` is the repository's own instruction file and states the boundary; it is changed in the
same commit as the manifest so the two cannot disagree.

## Goals / Non-Goals

**Goals:**

- Declare `requires-python = ">=3.14,<3.15"` as the one accepted form in the manifest and in
  `AGENTS.md`, with the lock re-resolved from it.

**Non-Goals:**

- Lowering the floor to 3.12, raising the Mise Python version, changing the GH workflow matrix or
  changing product behavior.

## Decisions

1. **The manifest stays the source.** `pyproject.toml` carries the range; `uv.lock` and `AGENTS.md`
   are brought to it, not the reverse.
2. **No new gate.** No ETHOS gate checks the upper bound on this host today; the constraint is
   recorded in the owner record (C-47) and the repository's `AGENTS.md`.

## Risks / Trade-offs

- [A future 3.15 release would be blocked until the bound is raised] → that is the intent of the
  constraint; raising it later is a one-line manifest change and a re-lock.
- [`uv lock` moves a package besides the lock header] → the diff is checked; a package move past
  the 24-hour age rule would be a separate supply change and is not expected here.

## Migration Plan

Edit the manifest and `AGENTS.md`, run `uv lock`, record the change, check, prove, and publish `dev`
and `main` on GitHub. To roll back, revert the commit.
