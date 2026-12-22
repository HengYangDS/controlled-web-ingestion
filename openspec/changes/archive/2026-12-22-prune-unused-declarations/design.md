# Design

## Context

See [proposal.md](proposal.md). The repository declares its tools in `.config/mise/config.toml`
with `locked = true`. ETHOS's projection owns the CUE compile with its bundled cue; the
repository's `cue` pin was left from the projection renderer removed in
`repository-paradigm-conformance` (2026-12-21). `.ethos/profile.toml` keeps `.ethos/workspace.toml`
in `openspec.material_paths` by the deliberate decision of
`2026-10-16-adopt-shared-signature-and-rules` ("so a binding declared later still needs a
Change"); this Change does not touch it.

## Goals / Non-Goals

**Goals:**

- Every declared tool is used by the repository or its gates.
- No other tool moves; every gate still runs on the same locked tools.

**Non-Goals:**

- Changing any product source, schema, stored record or gate.
- Changing `.ethos/profile.toml` or the material-path decision.
- Touching the vendored historical records under `docs/plans/`, `docs/history/` and `evidence/`.
- Moving the ETHOS pin or any other supply.

## Decisions

1. **Drop the `cue` pin rather than keep it for future use.** Nothing invokes it; ETHOS compiles
   `pipeline.cue` with its own CUE. Alternative: keep it in case a future check calls cue. Rejected
   because a tool the repository does not use is supply without a consumer; a future need would
   re-add it in its own Change.
2. **Regenerate the lock with `mise lock`.** The lock's diff must prune the `cue` entry and leave
   every other entry's version, checksum and URL unchanged.

## Risks / Trade-offs

- [A hidden caller runs `cue`] → The audit searched the configuration, tasks, gates, tools, tests
  and the hosted pipelines for `cue`; what remains is the `pipeline.cue` source, the comments that
  name it, and the `kind = "cue"` projection entries in `.config/checks/ci-projection/policy.toml`,
  which ETHOS reads with its own bundled CUE. The lane runs the repository's checks and the full
  proof on the new tree.
- [A lock regeneration moves another tool] → The diff is read entry by entry; a moved entry is
  restored or the lock is redone with `mise lock` naming only the tools in use.

## Migration Plan

Edit the configuration, regenerate the lock, run the checks and proof, land and publish `dev` and
`main` on both forges. To roll back, restore the `cue` pin and its lock entry.
