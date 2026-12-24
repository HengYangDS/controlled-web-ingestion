# Proposal

## Why

The repository takes the newest stable releases older than 24 hours. Read on 2026-12-24 at 04:05
UTC, one locked Python package has a newer release past that age. No Mise tool, hosted mise release
or container image is past it.

## What Changes

- `uv.lock` moves `openai` 3.74.1 to 3.76.1, a dependency of `unclecode-litellm` only. No other
  package moves.
- `CHANGELOG.md` records the move under `[Unreleased]`.

Not breaking: no product behavior, command, schema or stored record changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names a package release, so `skip_specs: true` applies.

## Impact

`uv.lock` and `CHANGELOG.md`.

Out of scope: `mise` v2026.12.16, published 2026-12-23 at 18:13 UTC, which is still inside the
24-hour window; the Firecrawl API, Playwright service and NuQ Postgres images, which keep their
reviewed digests; the Redis 8.12.2 and RabbitMQ 4.4.2 images, which are at their newest release;
Python 3.15, which the repository does not take; the ETHOS pin, already at its newest release; and
the package version, which stays at 0.1.0.
