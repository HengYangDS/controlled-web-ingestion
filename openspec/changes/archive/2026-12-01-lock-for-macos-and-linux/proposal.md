# Proposal

## Why

The owner decided on 25 November 2026 that the repositories he governs support macOS and Linux only,
and on 1 December 2026 that the Windows dependencies left in their locks are removed. `uv.lock`
still resolves for every platform, so it carries Windows wheels and Windows-only markers that no
job, release or developer of this repository installs. The owner also decided on 1 December 2026
that every repository follows the latest stable Keep a Changelog, 2.0.0, which keeps the format of
1.1.0.

## What Changes

- Declare `[tool.uv] environments` for macOS and Linux in `pyproject.toml`, in the form ETHOS uses
  for itself, and relock so that `uv.lock` resolves for those two systems only. No package version
  moves.
- Cite Keep a Changelog 2.0.0 in `CHANGELOG.md` and record this Change under `[Unreleased]`. Earlier
  entries are not rewritten.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The ingestion contracts are unchanged, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`pyproject.toml`, `uv.lock` and `CHANGELOG.md`. The pipelines keep their jobs, matrix, commands and
pins. `tasks.md` is the sole progress ledger.
