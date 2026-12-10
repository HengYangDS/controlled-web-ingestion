## Why

`.ethos/profile.toml` makes this repository an ETHOS adopter and names both Forge
peers, yet `.config/mise/config.toml` declares no ETHOS tool. `mise exec -- ethos`
therefore refuses: Mise reports that ETHOS is installed but not activated because no
config file names it. Every CI job and every agent must spell an absolute
installation path instead.

The profile also lists its material paths one by one, and that list covers neither
`.config/mise/config.toml` nor `CHANGELOG.md`, so no Change can first declare the
tool that runs its own gates.

## What Changes

- `.ethos/profile.toml` adds `.config/mise/config.toml` and `CHANGELOG.md` to
  `material_paths`, so a Change may touch them.
- `.config/mise/config.toml` declares `[tools."http:ethos"]` at `0.2.0-beta.14`,
  with the three platform rows the release publishes in its `SHA256SUMS` and
  `bin_path = "ethos/bin"`.
- `.config/mise/mise.lock` gains that entry through native `mise lock http:ethos`;
  no other tool entry moves.
- `CHANGELOG.md` records the declaration under `[Unreleased]`.

Out of scope: the runtime selection in the Git common-dir, which already reads
0.2.0-beta.14; the product's behavior, its tests and its specifications; the release.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This Change changes no behavior of the product: it declares the tool that
governs the repository and widens the paths its own governance may consider.

## Impact

- One profile list gains two entries; one tool entry and its lock entry are added;
  the Changelog gains one line.
- No product code, test, schema or specification changes, and no dependency
  resolves differently.
