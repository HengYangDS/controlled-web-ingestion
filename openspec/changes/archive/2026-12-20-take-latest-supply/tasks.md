# Tasks

## 1. Supply

- [x] 1.1 Re-resolve `uv.lock` with `uv lock --upgrade` under `exclude-newer = "24 hours"`. Done
      when `uv lock --check` passes and each update is within the bound. 20 updated, none removed;
      `uv lock --check` passes and resolves 145 packages.
- [x] 1.2 Move `cue`, Python within 3.14 and uv with `mise upgrade --bump`, leaving Gitleaks and the
      ETHOS pin in place. Done when the configuration and its lock name the new versions and
      `mise install --locked` installs them. `mise ls --current` reports cue 0.18.1, Python 3.14.11
      and uv 0.14.0; Gitleaks 8.30.1 and ETHOS 0.2.0-beta.14 stay.
- [x] 1.3 Move the CI model's uv and its GitLab job image digest, and regenerate both pipelines.
      Done when `tools/ci/project.py --check` passes and the image digest is the registry's index
      digest for its tag. The check passes; the registry index digest for
      `ghcr.io/astral-sh/uv:0.14.0-python3.14-trixie` is `sha256:aacd0adc…30ba`.

## 2. Records and checks

- [x] 2.1 Record the move under `Changed` in `CHANGELOG.md`. Done when the repository's formatters
      accept it. `ethos lane format --check` passes.
- [x] 2.2 Run every `mise run check` command at the committed head. Done when each passes. All
      seven pass on the tree of `8e68a13`, 88 tests included.

## Workflow follow-up

- Archive this Change, run the full proof at the archived head under one host ticket; its
  Attestation is the acceptance.
- Before the GitLab pipeline, the runners admit and load the uv 0.14.0 image on the Linux CI guest,
  the old image kept; the pipeline on `dev` is the acceptance.
- Publish `dev` and `main` to both forges, read the hosted jobs back, then retire the lane.
