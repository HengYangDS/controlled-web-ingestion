## Why

ETHOS 0.3.0-beta.1 was published on 2026-12-26 at 00:12:51 UTC as a pre-release, tagged
`v0.3.0-beta.1` (annotated tag `c2788643`, peeling to `c007b0881`), with the release declaration
`ethos-0.3.0-beta.1.mise.toml`. The owner's rule R-68 asks every governed repository to move its
pin to each new ETHOS release at once. The same release carries the shared rule of Change
`measures-serve-their-outcome` (the design rule on derived measures and protected outcomes), and
the owner's C-48 asks the fleet's third-party supply to move to its latest stable release. This
repository pins ETHOS 0.2.0 with python 3.14.11, uv 0.14.0 and gitleaks 8.30.1. The C-47 bound
of `requires-python` to `>=3.14,<3.15` already landed on `dev` at `073b99f`.

## What Changes

- Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.2.0 to 0.3.0-beta.1 and
  regenerate `.config/mise/mise.lock` with native `mise lock`.
- Update `uv.lock` to the latest stable releases admitted by the 24-hour age (crawl4ai 0.9.6 ->
  0.9.7, rpds-py v2026.9.1 -> v2026.12.2, tokenizers v1.0.0 -> v1.0.1, and any other the lock
  reports).
- Apply the paradigm repair (`ethos lane repair-paradigm --apply`) so `openspec/config.yaml`'s
  design rules carry the new shared design rule on derived measures and protected outcomes.
- Rebind the repository runtime to 0.3.0-beta.1 through `ethos hook install`.
- Record the move under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No schema, tool or profile section changes.

Out of scope: the release of a new package version; source changes under `src/`, `tools/` or
`system/`; the rename Change on `work/20261225-rename-to-web-ingest-gate`, which stays its own
Change; the publication to the forge and the Lane's retirement, which follow landing.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The toolchain specification names the product and how its version is declared, not the
release; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `openspec/config.yaml`, `uv.lock`,
`CHANGELOG.md`, and the host's runtime binding.
