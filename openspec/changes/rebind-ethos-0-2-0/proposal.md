# Proposal

## Why

ETHOS 0.2.0 was published on 2026-12-23 as the stable release (`v0.2.0` tag at `4521849e`), and
the owner approved moving every managed repository to it. `.config/mise/config.toml` still pins
`github:HengYangDS/ethos` at the prerelease 0.2.0-beta.18. The repository moves to each new
ETHOS release as soon as it is published.

## What Changes

- `.config/mise/config.toml` moves `github:HengYangDS/ethos` from 0.2.0-beta.18 to 0.2.0, and
  `.config/mise/mise.lock` is regenerated for that tool with native `mise lock`.
- The repository-family runtime is bound to the installed 0.2.0 runtime, with 0.2.0-beta.18 kept
  as the rollback.
- `README.md` names 0.2.0 and `CHANGELOG.md` records the move under `[Unreleased]`.

Not breaking: the shipped verification model in 0.2.0 is byte-identical to 0.2.0-beta.18's, so
`.github/workflows/verify.yml` does not change; no product behavior, command, schema or stored
record changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No OpenSpec capability requirement names the ETHOS release; `skip_specs: true` applies.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `README.md` and `CHANGELOG.md`, plus the
repository-family runtime selection under `.git/ethos/runtime/`.

Out of scope: any other supply move, the `## CLI Surface` contract, and code changes.
