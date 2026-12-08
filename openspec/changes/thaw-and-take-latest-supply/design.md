# Design

## Context

See proposal.md for why. The repository declares its release age in two places that agree: the
project's `exclude-newer = "24 hours"` for the Python lock and Mise's `minimum_release_age = "24h"`
for its tools. The CI model in `.config/ci/pipeline.cue` owns the uv version, the GitLab job images
and the GitHub Actions; both Forge pipelines are generated from it by `tools/ci/project.py`.

## Goals / Non-Goals

**Goals**

- Every pinned supply at the newest stable release the 24-hour bound admits, each through its own
  native resolver.

**Non-Goals**

- Python 3.15. The repository pins Python 3.14.10 for its tools; a new minor interpreter is not a
  supply move.
- Any change to the ingestion behaviour beyond what the moved packages bring.

## Decisions

1. **Resolvers write the locks.** `uv lock --upgrade` for `uv.lock` and `mise upgrade --bump` for
   the Mise tools and their locks; no lock entry is edited by hand.
2. **One uv for Mise and the job images.** The CI model names one uv release, and the three GitLab
   images are that release's `python3.12`, `python3.13` and `python3.14` trixie images, pinned by
   their index digests as read from the registry.
3. **Admit the images on the runners before the GitLab pipeline.** The runners allow only listed
   digests and never pull, so the new digests are added to the two runners' allowed images and the
   images loaded on the guest in one isolation window, with the old images kept for rollback.

## Risks / Trade-offs

- `trafilatura` 2.4.0 no longer uses jusText as a fallback extractor. → The repository's tests run
  on recorded fixtures; a changed extraction shows there and is diagnosed before landing.
- The isolation window briefly stops every project's Linux jobs on the shared guest. → It is opened
  only when no job of this project runs, and closed in the same step.

## Migration Plan

One lane and one commit set, the repository's checks and the full proof at its head, then the normal
landing. Rollback is the revert of that commit set; the runners keep the old images and their
digests until the new pipeline passes.
