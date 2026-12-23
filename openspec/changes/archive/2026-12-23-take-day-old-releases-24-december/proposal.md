# Proposal

## Why

The repository takes the newest stable releases older than 24 hours. Read on 2026-12-23 at 16:20
UTC, five locked Python packages and the mise release that the hosted job installs have newer
releases past that age. Two container images do too; they are out of scope for the reason below.

## What Changes

- `uv.lock` moves crawlee 1.11.8 to 1.11.9, hyperframe 6.1.0 to 6.2.1, pygments 2.21.0 to 2.21.1,
  soupsieve 4.1.5 to 4.1.6 and trimesh 5.2.5 to 5.2.6. No other package moves.
- `.config/ci/verification.toml` moves `mise_version` from 2026.12.14 to 2026.12.15, and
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

Out of scope: the Redis and RabbitMQ images that `system/projections/firecrawl-isolated-compose.yaml`
pins. Redis 8.10.5, a security release, and RabbitMQ 4.4.2 are available, but an image move needs the
explicit runtime authorization that `docs/reference/runtime-validation.md` asks for, so it takes a
Change of its own. Also out of scope: Python 3.15, which the repository does not take; the ETHOS pin, already at its newest
release; the package version, which stays at 0.1.0.
