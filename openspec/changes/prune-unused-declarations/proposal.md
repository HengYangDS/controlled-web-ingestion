# Proposal

## Why

Two declarations outlived what they served. `.config/mise/config.toml` still pins `cue = "0.18.1"`
and `.config/mise/mise.lock` still locks it, but no command in the repository or its gates calls
`cue`: `ethos lane project` compiles `.config/ci/pipeline.cue` with the CUE bundled in ETHOS
0.2.0-beta.17, and the old projection renderer that used the pin is gone. `.ethos/profile.toml`
lists `.ethos/workspace.toml` among the OpenSpec material paths, but the file does not exist and
`tests/contract/test_ethos_boundary.py` asserts that the repository needs no workspace binding.

## What Changes

- `.config/mise/config.toml` drops the `cue` tool pin and `.config/mise/mise.lock` drops its
  entry; every other tool keeps its version, checksum and URL.
- `.ethos/profile.toml` drops `.ethos/workspace.toml` from `openspec.material_paths`.
- `CHANGELOG.md` records the removal under `[Unreleased]`.

Not breaking: no product behavior, command, schema or stored record changes; the tools the gates
use (python, uv, gitleaks, ETHOS) stay pinned and locked.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change removes two unused declarations and no OpenSpec capability requirement changes,
so `skip_specs: true` applies.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.ethos/profile.toml` and `CHANGELOG.md`.

Out of scope: any other tool or supply move, and the vendored historical records under
`docs/plans/`, `docs/history/` and `evidence/`.
