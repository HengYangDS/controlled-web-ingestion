# Design

## Context

See [proposal.md](proposal.md). `pyproject.toml` sets `exclude-newer = "24 hours"`, so the resolver
itself applies the age rule to Python packages: `uv lock --upgrade --dry-run` resolves the set with
`openai` 3.76.1 alone moved. PyPI shows 3.76.1 uploaded 2026-12-23 at 03:13 UTC. `mise outdated`
reports every tool up to date, and the only newer hosted mise release is inside the window. The
container images were read against their registry records: the Redis and RabbitMQ pins match the
newest release of their lines, and the Firecrawl images keep the digests their Change reviewed.

## Goals / Non-Goals

**Goals:**

- Take every release of a locked Python package, a Mise tool or hosted mise past the 24-hour age, and
  only those.

**Non-Goals:**

- Moving Python to 3.15, the ETHOS pin, the package version or a container image.

## Decisions

1. **The resolver writes the lock.** `uv lock --upgrade` writes `uv.lock`; no entry is edited by hand.

## Risks / Trade-offs

- [The new `openai` release breaks the tests or the comparison adapters] → the repository's checks
  and the full proof run on the locked set; a failing package is held back at its earlier version.
- [The hosted check resolves a different set] → the hosted job installs from the committed lock
  with `--locked`.

## Migration Plan

Upgrade the lock, record the move, check, prove, and publish `dev` and `main` on GitHub. To roll
back, revert the commit.
