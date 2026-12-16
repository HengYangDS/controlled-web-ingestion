## Why

The repository selects ETHOS 0.2.0-beta.14 through the `http:ethos` table and its three platform
rows. The release's distribution form publishes one pin instead, `"github:HengYangDS/ethos" =
"<version>"` under `[tools]` with `locked_verify_provenance = true` under `[settings]` and no other
option for that tool, and reads a configuration that holds the `http:ethos` table as an
`adoption_conflict` (`docs/architecture/adoption-profiles.md` and `openspec/specs/distribution/spec.md`
in the ETHOS checkout, read 16 December 2026).

The owner asked on 16 December at 18:29 to change the remaining eight adopters now. This repository
is one of them and runs no session of its own, so the 工具供应链 session executes this Change.

dmgr's Change `ethos-github-pin` landed on main `fbd1cf355`; filmkit's landed on 16 December, and
its install logged "GitHub artifact attestations verified" with no token in the environment. Unproved
in both: that a `provenance = "github-attestations"` lock record names the attestation's signer
workflow or source ref, because Mise has no option that binds either.

What the pin changes here: an install checks each archive against its GitHub artifact attestation as
well as the digest its `SHA256SUMS` lists, and the lock records `provenance =
"github-attestations"`.

## What Changes

- `.config/mise/config.toml`: `[settings]` gains `locked_verify_provenance = true`; the
  `[tools."http:ethos"]` table and its platform sub-table leave, and
  `"github:HengYangDS/ethos" = "0.2.0-beta.14"` takes their place under a comment that names the
  release.
- `.config/mise/mise.lock`: regenerated with native `mise lock`; every ETHOS entry names its
  platform's archive and carries `provenance = "github-attestations"`, and every other entry keeps
  its version, checksum and platform rows.
- Install the locked supply and read the installed console's version; each ETHOS digest equals the
  row the table held.
- Record the move under `Changed` in the Changelog's `Unreleased` section.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The pin changes the governance runtime's distribution form, not the ingestion capability, its
policy, schemas, evidence or gates, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock` and `CHANGELOG.md`. Out of scope: the
repository's sources, tests, declared gates and policies; the ETHOS version itself, which stays
0.2.0-beta.14; and the host's `http-ethos` installation, which the 工具供应链 session removes once
every adopter has moved.

Every command named here is light except the repository's check, which runs as the child of one host
ticket.
