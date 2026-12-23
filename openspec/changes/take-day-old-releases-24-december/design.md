# Design

## Context

See [proposal.md](proposal.md). `pyproject.toml` sets `exclude-newer = "24 hours"`, so the resolver
itself applies the age rule to Python packages. `mise_version` is a parameter of the verification
model that ETHOS ships; the workflow is generated from it. `mise outdated --bump` reports nothing
else to take except Python 3.15.

## Goals / Non-Goals

**Goals:**

- Take every release past the 24-hour age, and only those.

**Non-Goals:**

- Moving Python to 3.15, the ETHOS pin or the package version.

## Decisions

1. **Resolvers write the lock.** `uv lock --upgrade` writes `uv.lock`; no entry is edited by hand.
2. **The workflow is generated.** `ethos lane project --apply` writes
   `.github/workflows/verify.yml` from the parameter, and `--check` proves that there is no drift.

## Risks / Trade-offs

- [A new package release breaks the tests or the comparison adapters] → `mise run check` and the
  full proof run on the locked set; a failing package is held back at its earlier version.
- [The hosted job fails with the newer mise] → the pull request's hosted check runs it before `dev`
  moves.

## Migration Plan

Upgrade the lock, move the parameter, regenerate the workflow, check, prove, and publish `dev` and
`main` on GitHub. To roll back, revert the commit.
