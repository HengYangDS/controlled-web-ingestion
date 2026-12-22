# Proposal

## Why

ETHOS 0.2.0-beta.18 was published on 2026-12-22 and is the newest release; it is the first release
whose `.ethos/profile.toml` accepts the Screen Surface `[screen]` declaration. The repository's
`screen-surface-output` Change (2026-12-21) repaired the output code and deferred both the
`[screen].modules` declaration and the pin move until a release carried that model. Under the
pinned 0.2.0-beta.17 the `[screen]` section is refused as an unknown key.

## What Changes

- `.config/mise/config.toml` pins `github:HengYangDS/ethos` at 0.2.0-beta.18 and
  `.config/mise/mise.lock` carries its three platform rows; every other tool keeps its version,
  checksum and URL.
- The repository-family runtime is bound to 0.2.0-beta.18 with 0.2.0-beta.17 kept as the
  rollback.
- `.ethos/profile.toml` declares `[screen] modules = ["src/web_ingestion/presentation.py"]`, the
  one authored module that writes the screen streams; the other authored Python files have no
  raw screen writes.
- `README.md` names 0.2.0-beta.18 and `CHANGELOG.md` records the pin and the declaration under
  `[Unreleased]`.

Not breaking: the shipped verification model in 0.2.0-beta.18 is identical to 0.2.0-beta.17, so
the generated Forge pipelines do not change; no product behavior, command, schema or stored
record changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change moves the governing ETHOS release and declares the presentation module; no
OpenSpec capability requirement changes, so `skip_specs: true` applies.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.ethos/profile.toml`, `README.md` and
`CHANGELOG.md`.

Out of scope: any other supply move, the `## CLI Surface` contract that is not in beta.18, and
code changes.
