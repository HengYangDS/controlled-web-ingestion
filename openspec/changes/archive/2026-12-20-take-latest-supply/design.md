# Design

## Context

See [proposal.md](proposal.md). The repository declares its release age in two places that agree:
the project's `exclude-newer = "24 hours"` for the Python lock and Mise's
`minimum_release_age = "24h"` for its tools. The CI model in `.config/ci/pipeline.cue` owns the uv
version, the GitLab job image and the GitHub Actions; both Forge pipelines are generated from it by
`tools/ci/project.py`. The repository declares one Python minor, 3.14, and one uv image.

## Goals / Non-Goals

**Goals:**

- Every pinned supply at the newest stable release the 24-hour bound admits, each through its own
  native resolver.

**Non-Goals:**

- Python 3.15. The repository pins Python 3.14 for its tools; a new minor interpreter is not a
  supply move.
- Moving the ETHOS pin; it is a separate binding.
- Any change to the ingestion behaviour beyond what the moved packages bring.

## Decisions

1. **Resolvers write the locks.** `uv lock --upgrade` for `uv.lock` and `mise upgrade --bump` for
   the Mise tools and their lock; no lock entry is edited by hand. Python upgrades within 3.14 so
   the pin keeps its minor.
2. **One uv for Mise and the job image.** The CI model names one uv release, and the GitLab
   Python 3.14 job image is that release's `python3.14-trixie` image, pinned by its index digest as
   read from the registry.
3. **Regenerate both pipelines from the model.** `tools/ci/project.py --write` writes
   `.github/workflows/verify.yml` and `.gitlab-ci.yml`; `--check` proves no drift.

## Risks / Trade-offs

- `tokenizers` 0.23.3 → 1.0.0 is a major update. → The repository's tests run on recorded fixtures
  and the lock stays within the 24-hour bound; a regression shows in the checks and is diagnosed
  before landing.
- The runners admit only listed digests and never pull, so the new uv image must be admitted and
  loaded on the Linux CI guest before the GitLab pipeline runs. → It is a shared-CI step outside this
  repository, tracked in the Workflow follow-up; the GitHub pipeline proves the head in the meantime.

## Migration Plan

One lane and one commit set, the repository's checks and the full proof at its head, then the normal
landing. Rollback is the revert of that commit set; the runners keep the old image and its digest
until the new pipeline passes.
