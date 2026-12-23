# Proposal

## Why

The disposable Firecrawl topology pins Redis 8.10.3 and RabbitMQ 4.4.0. Redis 8.12.2 and 8.10.5 are
security releases of 2026-12-08. Both fix commands that kept running as the `default` user after their
client's user was deleted or its authentication was revoked; 8.12.2 also fixes a Lua debugger flaw, a
configuration injection in Sentinel and a crash in Vector Sets. RabbitMQ 4.4.2 was published on
2026-12-14. On 2026-12-24 the owner authorized moving both images and starting Docker once on this host
to accept them. The acceptance command, `web-ingest validate-workloads`, ran once; within that run it
starts and removes the topology three times.

## What Changes

- `system/supply-chain/firecrawl-provenance.json` records Redis 8.12.2 and RabbitMQ 4.4.2 with their
  index digests, local image identities and verification times.
- `system/projections/firecrawl-isolated-compose.yaml` pins the same two digests.
- `evidence/verification/` gains the record of the runtime acceptance that ran on the new images.
- `CHANGELOG.md` records the move under `[Unreleased]`.

Not breaking: no command, schema, policy, workload, limit or published port changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement on the Firecrawl runtime asks for digest references and names no release, so
`skip_specs: true` applies.

## Impact

The two system files above, one new evidence record and `CHANGELOG.md`.

Out of scope: the Firecrawl API, Playwright service and NuQ Postgres images, which keep their reviewed
digests; the authorized workloads; any standing service.
