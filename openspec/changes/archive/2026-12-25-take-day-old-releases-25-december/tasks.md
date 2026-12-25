# Tasks

## 1. Supply

- [x] 1.1 Upgrade `uv.lock` with `uv lock --upgrade`. Done when only the four packages that the
      proposal names have moved.
- [x] 1.2 Move `mise_version` to 2026.12.16 in `.config/ci/verification.toml` and regenerate the
      workflow. Done when `ethos lane project --check` passes and the workflow's diff is that
      version alone.

## 2. Records and checks

- [x] 2.1 Record the move in `CHANGELOG.md` under `[Unreleased]`. Done when the documentation check
      passes.
- [x] 2.2 Run each command of the `check` task on the lane head. Done when every one exits 0.
