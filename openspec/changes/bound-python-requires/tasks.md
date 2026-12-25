# Tasks

## 1. Declaration

- [x] 1.1 Set `requires-python = ">=3.14,<3.15"` in `pyproject.toml` and state the same bound in
      `AGENTS.md`. Done when both files carry the bound and `AGENTS.md` no longer says "without an
      upper bound".
- [x] 1.2 Re-resolve `uv.lock` with `uv lock`. Done when the lock's `requires-python` reads uv's
      normalized `==3.14.*` and no package version has changed.

## 2. Records and checks

- [ ] 2.1 Record the change in `CHANGELOG.md` under `[Unreleased]`. Done when the documentation check
      passes.
- [ ] 2.2 Run each command of the `check` task on the lane head. Done when every one exits 0.
