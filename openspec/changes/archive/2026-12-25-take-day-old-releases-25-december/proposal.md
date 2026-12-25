# Proposal

## Why

The repository takes the newest stable releases older than 24 hours. Read on 2026-12-25 at 10:27
UTC, four locked Python packages and the mise release that the hosted job installs have newer
releases past that age. No container image has one past it.

## What Changes

- `uv.lock` moves chardet 7.7.0 to 7.8.0, httpcore2 2.18.1 to 2.18.2, httpx2 2.18.1 to 2.18.2 and
  regex 2026.12.19 to 2026.12.23. No other package moves.
- `.config/ci/verification.toml` moves `mise_version` from 2026.12.15 to 2026.12.16, and
  `ethos lane project` regenerates `.github/workflows/verify.yml` from it.
- `CHANGELOG.md` records the move under `[Unreleased]`.

Not breaking: no product behavior, command, schema or stored record changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names a package or tool release, so `skip_specs: true` applies.

## Impact

`uv.lock`, `.config/ci/verification.toml`, `.github/workflows/verify.yml` and `CHANGELOG.md`.

Out of scope: hosted mise v2026.12.17, published 2026-12-24 at 22:37 UTC, which is still inside the
24-hour window; the Firecrawl API, Playwright service and NuQ Postgres images, which keep their
reviewed digests; the Redis 8.12.2 and RabbitMQ 4.4.2 images, which are at their newest release;
Python 3.15, which the repository does not take; the ETHOS pin, already at its newest release (v0.2.0);
and the package version, which stays at 0.1.0.
