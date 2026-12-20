# Proposal

## Why

The repository's supply pins the 8 December 2026 releases: `uv` 0.13.13, `cue` 0.18.0, Python
3.14.10 and a `uv.lock` resolved that day. The owner handed this repository's work to one session on
20 December 2026 and asked it to update the supply and carry the change through. The repository
already takes the newest stable releases older than 24 hours, so the supply moves to the releases
that bound admits today.

## What Changes

- `uv.lock` re-resolves with `uv lock --upgrade` under the project's `exclude-newer = "24 hours"`:
  20 packages update and none leave (`tokenizers` 0.23.3 → 1.0.0 is the one major update).
- `.config/mise/config.toml` and its lock move `cue` 0.18.0 → 0.18.1, Python 3.14.10 → 3.14.11
  and `uv` 0.13.13 → 0.14.0 through `mise upgrade --bump`; Gitleaks stays at 8.30.1 and ETHOS at
  0.2.0-beta.14.
- `.config/ci/pipeline.cue` moves the declared uv to 0.14.0 and the one GitLab uv job image to the
  uv 0.14.0 Python 3.14 trixie image by its index digest; both Forge pipelines are regenerated from
  it.
- `CHANGELOG.md` records the move.

Not breaking: the ingestion contracts, the command line and the evidence schemas do not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The supply moves change versions, not the ingestion contracts, so `skip_specs: true` applies.

## Impact

`uv.lock`, `.config/mise/config.toml`, `.config/mise/mise.lock`, `.config/ci/pipeline.cue`,
`.github/workflows/verify.yml`, `.gitlab-ci.yml` and `CHANGELOG.md`. The GitLab runners admit job
images by digest and do not pull, so the uv 0.14.0 image is admitted and loaded on the Linux CI
guest before the GitLab pipeline runs; that is a change to shared CI outside this repository. Out of
scope: Python 3.15, which the repository's pinned minor does not take, the ETHOS pin (a separate
binding) and any change to the ingestion behaviour.
