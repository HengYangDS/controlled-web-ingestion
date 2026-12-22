# Design

## Context

See [proposal.md](proposal.md). The repository declares its tools in `.config/mise/config.toml`
with `locked = true` and its Change-touchable paths in `.ethos/profile.toml`. ETHOS's projection
owns the CUE compile with its bundled cue; the repository's `cue` pin was left from the
projection renderer removed in `repository-paradigm-conformance` (2026-12-21). The workspace
binding path was left from the adoption layout; the repository paradigm now fixes branch roles
and the commit signature, so `tests/contract/test_ethos_boundary.py` asserts the file is absent.

## Goals / Non-Goals

**Goals:**

- Every declared tool and material path is used by the repository or its gates.
- No other tool moves; every gate still runs on the same locked tools.

**Non-Goals:**

- Changing any product source, schema, stored record or gate.
- Touching the vendored historical records under `docs/plans/`, `docs/history/` and `evidence/`.
- Moving the ETHOS pin or any other supply.

## Decisions

1. **Drop the `cue` pin rather than keep it for future use.** Nothing invokes it; ETHOS compiles
   `pipeline.cue` with its own CUE. Alternative: keep it in case a future check calls cue. Rejected
   because a tool the repository does not use is supply without a consumer; a future need would
   re-add it in its own Change.
2. **Regenerate the lock with `mise lock`.** The lock's diff must prune the `cue` entry and leave
   every other entry's version, checksum and URL unchanged.
3. **Drop `.ethos/workspace.toml` from `openspec.material_paths`.** The file is absent by design
   and the boundary test asserts its absence; listing it only allows a path the repository has
   decided not to have.

## Risks / Trade-offs

- [A hidden caller runs `cue`] → The audit searched the configuration, tasks, gates, tools, tests
  and the hosted pipelines for `cue`; only comments and `pipeline.cue` remain. The lane runs the
  repository's checks and the full proof on the new tree.
- [A lock regeneration moves another tool] → The diff is read entry by entry; a moved entry is
  restored or the lock is redone with `mise lock --paths` naming only the tools in use.

## Migration Plan

Edit the configuration and profile, regenerate the lock, run the checks and proof, land and
publish `dev` and `main` on both forges. To roll back, restore the `cue` pin and its lock entry
and the `.ethos/workspace.toml` material path.
