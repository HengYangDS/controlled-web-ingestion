# Design

## Context

See [proposal.md](proposal.md). `pyproject.toml` sets `exclude-newer = "24 hours"`, so the resolver
itself applies the age rule to Python packages: `uv lock --upgrade --dry-run` resolves the set with
those four packages moved. PyPI shows chardet 7.8.0 uploaded 2026-12-24 at 00:33 UTC, httpcore2 and
httpx2 2.18.2 at 2026-12-23 19:01 UTC, and regex 2026.12.23 at 2026-12-23 18:37 UTC. `mise outdated`
reports every tool up to date. GitHub shows hosted mise v2026.12.16 published 2026-12-23 at 18:13 UTC
and v2026.12.17 published 2026-12-24 at 22:37 UTC, still inside the window. The container images were
read against their registry records: the Redis and RabbitMQ pins match the newest release of their
lines, and the Firecrawl images keep the digests their Change reviewed.

## Goals / Non-Goals

**Goals:**

- Take every release of a locked Python package, a Mise tool or hosted mise past the 24-hour age, and
  only those.

**Non-Goals:**

- Moving Python to 3.15, the ETHOS pin, the package version or a container image.

## Decisions

1. **Resolvers write the lock.** `uv lock --upgrade` writes `uv.lock`; no entry is edited by hand.
2. **The workflow is generated.** `ethos lane project --apply` writes
   `.github/workflows/verify.yml` from the parameter, and `--check` proves that there is no drift.

## Risks / Trade-offs

- [A new package release breaks the tests or the comparison adapters] → the repository's checks
  and the full proof run on the locked set; a failing package is held back at its earlier version.
- [The hosted job fails with the newer mise] → the pull request's hosted check runs it before `dev`
  moves.

## Migration Plan

Upgrade the lock, move the parameter, regenerate the workflow, check, prove, and publish `dev` and
`main` on GitHub. To roll back, revert the commit.
