# Proposal

## Why

Since 9 December 2026 the repository supports only Python 3.14: `pyproject.toml` declares
`requires-python = ">=3.14"` and each forge runs one Python 3.14 job. Ruff's configuration in
`.config/checks/ruff/ruff.toml` still sets `target-version = "py312"`, so the code is linted and
laid out as if it had to run on 3.12. ETHOS 0.2.0-beta.14 refuses a Ruff target above the declared
floor but accepts one below it, so nothing reports the difference. Two current documents also still
name the 3.12-to-3.14 matrix that the floor raise removed.

## What Changes

- Set Ruff's `target-version` to `py314`, the floor that `pyproject.toml` declares.
- Lay out the Python files whose layout changes at that target. Python 3.14 accepts an `except`
  clause that lists several exceptions without parentheses (PEP 758), and Ruff's formatter drops
  them.
- Apply Ruff's safe fixes for the three findings that ETHOS's rule floor raises at that target:
  `Generator` loses the default type arguments Python 3.13 made optional, and a test annotation
  loses quotes that 3.14's deferred annotations make unnecessary.
- `docs/reference/conventions.md` and `docs/architecture/controlled-web-ingestion-topology.md` point
  at the declarations that own the supported versions instead of naming them.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The supported interpreter, behavior and interfaces stay as they are, so `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`.config/checks/ruff/ruff.toml`, the Python files the formatter lays out again, and two documents.
Out of scope: removing the target line, which design.md explains; and the implementation plan,
evidence records and archived Changes of July 2026, which record what ran then.
