# Design

## Context

See [proposal.md](proposal.md). The repository declares ETHOS through the bare GitHub pin in
`.config/mise/config.toml` with `locked_verify_provenance = true` and the platform rows in
`.config/mise/mise.lock`; the repository-family runtime selection lives in the Git common directory
(`.git/ethos/runtime/`). The Screen Surface contract asks a repository to name the exact modules
that write its screen streams as `modules` under `[screen]` in `.ethos/profile.toml`; the
repository paradigm reports writes outside them as `screen-output` or `structured-logging`.

## Goals / Non-Goals

**Goals:**

- Run the repository's gates and lifecycle commands on 0.2.0-beta.18 and keep 0.2.0-beta.17 as the
  rollback.
- Declare the presentation module as the one screen writer.
- Keep every other tool's locked version, checksum and URL.

**Non-Goals:**

- Changing any product source, schema, stored record or gate.
- Changing the generated Forge pipelines (the beta.18 model equals beta.17's).
- Moving the ETHOS pin beyond beta.18 or adopting the `## CLI Surface` contract.

## Decisions

1. **Pin 0.2.0-beta.18, the newest published release.** It carries the Screen Surface profile model
   and fixes the repository pin to the release the beta.18 candidate verification tested.
2. **`[screen] modules = ["src/web_ingestion/presentation.py"]`.** With the beta.18 screen forms
   and the same blanking the paradigm uses, a scan of every tracked non-test Python file found no
   `print`, `sys.stdout.write` or `sys.stderr.write` match; `presentation.py` writes through a
   local `target` and `tools/ci` and `tools/benchmark` render through
   `web_ingestion.presentation.emit`. Under beta.18 `ethos status` and the readiness proof report
   no `screen-output` or `structured-logging` gap, and the declaration names the one authored
   module that writes the screen streams.
3. **Regenerate the lock with `mise lock`.** The lock's diff must update the ETHOS rows and leave
   every other entry's version, checksum and URL unchanged.
4. **Bind the runtime with the beta.18 console's `ethos hook install --runtime … --reason …`.**
   The accepted `dev` pin is beta.17 until this Change lands, so the lane departs with a reason.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.17 fails under 0.2.0-beta.18] → The lane runs the
  repository's checks and the full proof; a failure is repaired at its owner, or the family binds
  the retained 0.2.0-beta.17 runtime again.
- [The `[screen]` declaration names a path that does not exist or misses a writer] → The paradigm
  report refuses unknown declared paths; the scan and the proof gates cover the writers.
- [A lock regeneration moves another tool] → The diff is read entry by entry; a moved entry is
  restored or the lock is redone with `mise lock` naming only the tools in use.
- [The pin is younger than the 24h release-age setting] → `mise lock github:HengYangDS/ethos`
  resolved 0.2.0-beta.18 and a clean-HOME `mise install --locked --dry-run` resolves the exact
  locked pin without an age refusal; the first hosted `mise install --locked` confirms it.

## Migration Plan

Bump the pin, regenerate the lock, bind the runtime with the beta.18 console, add the `[screen]`
declaration, update the records, run the checks and proof, land and publish `dev` and `main` on
both forges. To roll back, restore the pin and lock and bind the retained 0.2.0-beta.17 runtime
from a Work Lane with `ethos hook install --runtime <0.2.0-beta.17 runtime> --reason <text>`.
