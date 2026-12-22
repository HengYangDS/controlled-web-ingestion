# Design

## Context

See [proposal.md](proposal.md). The repository declares ETHOS through the bare GitHub pin
`"github:HengYangDS/ethos" = "<version>"` in `.config/mise/config.toml`, with
`locked_verify_provenance = true` and the platform rows in `.config/mise/mise.lock`. The
repository-family runtime selection lives in the Git common directory (`.git/ethos/runtime/`), so
binding in the lane moves every checkout of the family at once and the predecessor stays as the
rollback. `ethos hook install` runs in the invoking installation and is never re-executed into the
selected runtime, so the beta.17 console is the one that binds it.

## Goals / Non-Goals

**Goals:**

- Run the repository's gates and lifecycle commands on 0.2.0-beta.17 and keep the
  `ethos lane project --check` gate passing under it and under the 0.2.0-beta.18 candidate.
- Keep every other tool's locked version, checksum and URL; mise may add metadata such as
  `checksum_source`.
- Keep the 0.2.0-beta.14 runtime as the rollback until the landing is accepted.

**Non-Goals:**

- Changing any product source, schema or stored record.
- Moving the `cue` pin or any other tool.
- Releasing this repository.

## Decisions

1. **Pin 0.2.0-beta.17, the newest published release.** The GitHub release list on 22 December
   2026 shows 0.2.0-beta.17 as the newest tag; ETHOS's beta.18 release tag is held under ETHOS's
   DR-0029 until this repository's `dev` carries the repair. Alternative: wait for beta.18.
   Rejected because the drift repair is independent of the next tag and beta.17 already carries
   the changed model.
2. **Regenerate the lock only for ETHOS.** `mise lock` re-resolves every tool; the Change accepts
   its result only where every other entry keeps its version, checksum and URL. The only other
   delta is `checksum_source = "mise-versions"` added to `cue`'s macos-arm64 row, whose version
   and digest are unchanged.
3. **Bind the runtime with the beta.17 console's `ethos hook install`.** The selection follows the
   accepted branch's exact pin; the beta.14 runtime stays in `ROLLBACK`. Alternative: leave the
   runtime at beta.14 and render the projection with a one-off beta.17 invocation. Rejected because
   the projection gate runs `ethos` from the bound runtime during the proof, so the gate would keep
   comparing against beta.14's model.
4. **The upload condition in the contract test is the model's string.** The test asserts the
   complete expected step, including the `if` condition rendered by the pinned release.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.14 fails under 0.2.0-beta.17] → The lane runs the
  repository's checks before the proof; a failure is repaired at its owner, or the family binds the
  retained 0.2.0-beta.14 runtime again.
- [A full lock moves another tool] → The lock diff is read entry by entry; a moved entry is
  restored or the lock is redone with `mise lock --paths` naming only the pin.
- [The GitLab pipeline rendering changes with the model] → The regenerated `.gitlab-ci.yml` is
  diffed; any change is kept only if the model renders it and the tests match.

## Migration Plan

Bump the pin, regenerate the lock, bind the runtime with the beta.17 console, regenerate the
projections and update the test and documents; run the checks, archive, prove, land and publish
`dev` and `main` on both forges. To roll back, restore the pin and lock and bind the retained
0.2.0-beta.14 runtime from a Work Lane with the current console's
`ethos hook install --runtime <0.2.0-beta.14 runtime> --reason <text>`.
