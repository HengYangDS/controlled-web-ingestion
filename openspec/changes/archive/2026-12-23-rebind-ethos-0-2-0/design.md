# Design

## Context

See [proposal.md](proposal.md). The repository declares ETHOS through the bare GitHub pin in
`.config/mise/config.toml` with `locked_verify_provenance = true` and the platform rows in
`.config/mise/mise.lock`; the repository-family runtime selection lives in the Git common directory
(`.git/ethos/runtime/`). The 0.2.0 release is installed on this host (runtime
`2e61104bf81e7deb`, source `4521849e`), and its shipped verification model equals beta.18's.

## Goals / Non-Goals

**Goals:**

- Run the repository's gates and lifecycle commands on ETHOS 0.2.0 and keep 0.2.0-beta.18 as the
  rollback.
- Keep every other tool's locked version, checksum and URL.

**Non-Goals:**

- Changing any product source, schema, stored record or gate.
- Changing the generated GitHub Actions workflow (the 0.2.0 model equals beta.18's).
- Moving the ETHOS pin beyond 0.2.0 or redesigning the CLI surface.

## Decisions

1. **Pin 0.2.0, the stable release.** It is the published successor to 0.2.0-beta.18; the owner
   approved moving every managed repository.
2. **Regenerate the lock with `mise lock github:HengYangDS/ethos`.** The lock's diff must update
   the ETHOS rows to 0.2.0 and leave every other entry's version, checksum and URL unchanged.
3. **Bind the runtime with the 0.2.0 console's `ethos hook install --runtime … --reason …`.** The
   accepted `dev` pin is beta.18 until this Change lands, so the lane departs with a reason and
   keeps beta.18 as the rollback.
4. **Confirm the workflow stays unchanged.** The 0.2.0 and beta.18 shipped `verification.cue`
   files are byte-identical, so `ethos lane project --check` must pass with no drift.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.18 fails under 0.2.0] → The lane runs `mise run check`
  and the full proof; a failure is repaired at its owner, or the family binds the retained
  beta.18 runtime again.
- [A lock regeneration moves another tool] → The diff is read entry by entry; a moved entry is
  restored or the lock is redone naming only the ETHOS tool.

## Migration Plan

Bump the pin, regenerate the lock, bind the runtime with the 0.2.0 console, update the records,
run the checks and proof, land and publish `dev` and `main` on GitHub. To roll back, restore the
pin and lock and bind the retained 0.2.0-beta.18 runtime from a Work Lane with `ethos hook
install --runtime <0.2.0-beta.18 runtime> --reason <text>`.
