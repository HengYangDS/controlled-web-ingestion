# Design

## Context

ETHOS reads the Python target for two purposes. Its checks take Ruff's declared target, or the
lower bound of `requires-python` when none is declared, and refuse a target above that bound. Its
formatter takes Ruff's declared target, or the paradigm's default `py312` when none is declared,
and does not read `requires-python`. ETHOS passes the configuration file to Ruff explicitly, and
Ruff does not infer a missing target from `requires-python` for a configuration passed that way.

## Goals / Non-Goals

**Goals:**

- Ruff judges and lays out the code at the Python version the repository supports.
- The current documents name no Python version that a declaration already owns.

**Non-Goals:**

- Changing the supported Python versions, the pipeline, dependencies or code behavior.
- Making ETHOS derive the target from `requires-python`; that belongs to ETHOS.

## Decisions

### Set the target rather than remove it

Removing the line would leave the checks at the floor, 3.14, and the formatter at the paradigm's
default, 3.12. Declaring `py314` gives both the same target. The line can go when ETHOS derives the
formatter's target from `requires-python` as well. Until then a floor change must move this line
too: ETHOS refuses a floor lowered below the target, but a floor raised above it passes silently, as
it did on 9 December.

### Point the documents at the declarations

The conventions page names Ruff's configuration as the owner of the formatter's target and
`pyproject.toml` as the floor that target follows. The topology page's gate list and acceptance
criterion name the locked matrix that `.config/ci/pipeline.cue` declares. The next floor change then
touches the declarations only.

### Keep historical records as written

The July 2026 implementation plan, the evidence under `evidence/` and `docs/evidence/`, and the
archived Changes describe the matrix that ran then; editing them would rewrite history.

## Risks / Trade-offs

- [Laid-out code no longer parses on Python 3.12 or 3.13] → `requires-python` already excludes
  them, and no pipeline job runs them.
- [The new target raises Ruff findings the gates reject] → The lane's checks run before commit, and
  each finding is fixed in this Change or the target stays.
- Rollback is a revert of the implementation commit.
