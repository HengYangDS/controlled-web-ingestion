# Tasks

## 1. Supply

- [x] 1.1 Declare in `.config/ci/runners.toml` that the GitLab runner's Docker executor runs each
      job's named image, so a job image is an owned reference. Done when the declaration is in the
      baseline that the image move is admitted against.
- [x] 1.2 Re-resolve `uv.lock` with `uv lock --upgrade` under `exclude-newer = "24 hours"`. Done
      when `uv lock --check` passes and each removal is explained by an upstream dependency change.
      34 updated, four removed (the dependencies `courlan` 1.4.0 and `trafilatura` 2.3.1 declared);
      `uv lock --check` passes.
- [x] 1.3 Move `cue`, `node`, Prettier, Ruff and uv with `mise upgrade --bump`, keeping Python at
      3.14.10. Done when the configuration and its locks name the new versions and
      `mise install --locked` installs them. `mise ls --current` reports each new version.
- [x] 1.4 Move the CI model's uv, the three GitLab job images and `astral-sh/setup-uv`, and
      regenerate both pipelines. Done when `tools/ci/project.py --check` passes and each image digest
      is the registry's index digest for its tag. The check passes; the same read returns the
      three uv 0.13.7 digests the model held before.

## 2. Records and checks

- [x] 2.1 State the end of the freeze in `README.md` and record the move in `CHANGELOG.md`. Done
      when the repository's formatters accept both.
- [x] 2.2 Run every `mise run check` command at the committed head. Done when each passes. All
      nine pass on the tree of `8c26ba9`, 89 tests included.

## Workflow follow-up

- The full proof runs on the archived head under one host ticket; its Attestation is the acceptance.
- Before the GitLab pipeline, the two runners admit and load the three uv 0.13.13 images on the Linux
  CI guest in one isolation window, the old images kept; the pipeline on `dev` is the acceptance.
