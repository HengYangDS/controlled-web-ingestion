## Why

Two owners decide how this repository's text is formatted. `mise run check`, `mise run fix`
and three proof gates run the locked Prettier, Taplo and Ruff directly, while ETHOS — the
tool this repository declares as its governor — owns the same decision through its format
ownership and already checks it in its own `source-format` gate. The two can disagree: on
2026-12-10 aigw-cli's own Prettier step rewrote asterisk emphasis to underscores in an active
Change's design, and ETHOS's OpenSpec lint then refused it, which cost a full proof.

## What Changes

- `mise run check` replaces its Prettier, Taplo and Ruff steps with
  `ethos lane format --check`.
- `mise run fix` replaces the same three steps with `ethos lane format --apply`, and runs it
  before the pipeline projection it writes.
- `.ethos/profile.toml` drops the three repository format gates; ETHOS's `source-format`
  gate remains the proof's format check.
- Mise no longer installs `node`, `npm:prettier`, `ruff` or `taplo`: nothing in this
  repository runs them afterwards, because ETHOS ships its own. Their lock entries and the
  npm package lock that mise wrote for Prettier go with them.
- **BREAKING** for contributors: `mise run fix` now needs ETHOS write admission and refuses
  outside an admitted lane, before it writes anything; `.config/checks/prettier/prettierignore`
  is removed, because with the package lock gone it excludes nothing ETHOS would format.
  ETHOS still reads `prettier.toml`, `taplo.toml` and `ruff.toml` as increments.
- OpenSpec's Markdown loses its layout check: ETHOS leaves those carriers to OpenSpec, whose
  validation judges structure, and nothing else formats them. Their spacing and emphasis
  stay linted, and the pipeline files stay checked by regeneration.
- `CHANGELOG.md` records the change under `[Unreleased]`.

Out of scope: hosted CI, which runs four Python checks and gitleaks and has never run a
formatter; the product's behaviour.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: this changes how the repository checks itself, not what it does.
`skip_specs: true` records that.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.config/mise/locks/`,
`.config/checks/prettier/prettierignore` (removed), `.config/checks/taplo/taplo.toml`,
`.ethos/profile.toml`, `tests/contract/test_documentation_format.py`,
`docs/reference/conventions.md` and `CHANGELOG.md`.
