# Proposal

## Why

The repository has been frozen since 14 November 2026 on that day's supply. On 8 December 2026 the
owner asked that every ETHOS-governed repository's supply move to its latest stable release, and
answered that this repository is included: the freeze ends, and the repository takes the same
supply refresh as the rest of the fleet under the 24-hour release age it already declares.

## What Changes

- `uv.lock` re-resolves with `uv lock --upgrade` under the project's `exclude-newer = "24 hours"`:
  34 packages update and four leave because upstream no longer needs them (`courlan` 1.5.0 drops
  `babel` and `tld`; `trafilatura` 2.4.0 drops `justext`, which brought `lxml-html-clean`).
- `.config/mise/config.toml` and its locks move `cue` 0.17.1 → 0.18.0, `node` 26.13.1 → 26.14.0,
  Prettier 3.10.1 → 3.10.2, Ruff 0.17.5 → 0.17.6 and uv 0.13.7 → 0.13.13 through
  `mise upgrade --bump`; Python stays at 3.14.10, the interpreter the repository pins.
- `.config/ci/pipeline.cue` moves the declared uv to 0.13.13, the three GitLab job images to the uv
  0.13.13 images by digest, and `astral-sh/setup-uv` to v10.4.2 by commit; both Forge pipelines are
  regenerated from it.
- `README.md` states that the freeze ended on 8 December 2026, and `CHANGELOG.md` records the move.

Not breaking: the ingestion contracts, the command line and the evidence schemas do not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The supply moves change versions, not the ingestion contracts, so `skip_specs: true` applies.

## Impact

`uv.lock`, `.config/mise/config.toml`, `.config/mise/mise.lock`, `.config/mise/locks/npm-prettier/`,
`.config/ci/pipeline.cue`, `.github/workflows/verify.yml`, `.gitlab-ci.yml`, `README.md` and
`CHANGELOG.md`. The GitLab runners admit job images by digest and do not pull, so the three new
images are admitted and loaded on the Linux CI guest before the GitLab pipeline runs; that is a
change to shared CI outside this repository. Out of scope: Python 3.15, which the pinned interpreter
does not take, and any change to the ingestion behaviour.
