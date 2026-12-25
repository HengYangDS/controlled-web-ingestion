# Proposal

## Why

The owner set a constraint on 2026-12-25: every ETHOS-governed Python repository declares its
supported Python range as `>=3.12,<3.15` or `>=3.14,<3.15`. This repository declares
`requires-python = ">=3.14"` without an upper bound, and `AGENTS.md` names that form as a boundary.

## What Changes

- `pyproject.toml` sets `requires-python = ">=3.14,<3.15"`. The 3.14 floor stays; Python 3.15 and
  newer are excluded.
- `AGENTS.md` states the same bound in its non-negotiable boundaries instead of "without an upper
  bound".
- `uv.lock` is re-resolved from the new constraint; no package version is intended to change.
- `CHANGELOG.md` records the change under `[Unreleased]`.

Not breaking for a 3.14 environment: the installed lock, the Mise Python 3.14.11 and every command
stay as they are. A consumer on 3.15 or newer can no longer install the package.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the Python version or `requires-python`, so `skip_specs: true` applies.

## Impact

`pyproject.toml`, `uv.lock`, `AGENTS.md` and `CHANGELOG.md`.
