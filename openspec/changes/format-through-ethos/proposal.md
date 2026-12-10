## Why

Two owners decide how this repository's text is formatted. `mise run check` and
`mise run fix` run the locked Prettier directly over `**/*.{md,yaml,yml,json}`,
excluding only the OpenSpec archive, while ETHOS — the tool this repository
declares as its governor — owns the same decision through its format ownership:
it leaves official OpenSpec artifacts to OpenSpec and requires asterisk emphasis
there. On 2026-12-10 the same collision cost aigw-cli a full proof: its own check
rewrote asterisk emphasis to underscores in an active Change's design, and
ETHOS's OpenSpec lint then refused it.

## What Changes

- `mise run check` replaces its Prettier step with `ethos lane format --check`.
- `mise run fix` replaces its Prettier step with `ethos lane format --apply`, after
  the pipeline projection it already writes.
- **BREAKING** for contributors: `.config/checks/prettier/prettierignore` is removed
  with the commands that read it; ETHOS's ownership decides which path each
  formatter owns, and it still reads `.config/checks/prettier/prettier.toml`.
- `CHANGELOG.md` records the change under `[Unreleased]`.

Out of scope: hosted CI, which runs four Python checks and gitleaks and has never run
the formatter; Taplo and Ruff, which format TOML and Python and keep their steps; the
product's behaviour.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: this changes how the repository checks itself, not what it does.
`skip_specs: true` records that.

## Impact

`.config/mise/config.toml`, `.config/checks/prettier/prettierignore` (removed) and the
documents that name them. ETHOS's check read 104 files here on 2026-12-10 with no
change written.
