## 1. The move

- [x] 1.1 Raise `requires-python` to `>=3.14` in `pyproject.toml`, update the `AGENTS.md` boundary
      line, reduce the `verify.yml` matrix to Python 3.14, and remove the GitLab `python 3.12` and
      `python 3.13` jobs with their images. Done when `grep -c` finds `3.12` or `3.13` in none of
      the four files outside the Change's own artifacts. Done on 2026-12-09: `requires-python`
      reads `>=3.14`, `AGENTS.md`'s boundary line follows it, no `3.12` or `3.13` remains in
      `pyproject.toml`, `AGENTS.md` or `.config/ci/pipeline.cue`, and both pipelines were
      regenerated through the projection patch.
- [x] 1.2 Re-resolve `uv.lock` under the repository's own configuration. Done when
      `uv lock --check` passes, its header reads `>=3.14`, and the diff moves nothing but the
      floor's records and the wheels `uv` prunes for excluded interpreters. Done on 2026-12-09:
      the header reads `>=3.14`, `backports-zstd` 1.8.1 leaves the graph because the 3.14 standard
      library supplies zstd, and 719 wheel rows for the excluded interpreters are pruned;
      nothing else moved.
- [x] 1.3 Record the move under `Unreleased` in `CHANGELOG.md`. Done when the format checks pass.
      Done on 2026-12-09; the format checks pass.

## 2. Check

- [x] 2.1 Run `mise run check` on the lane under one host ticket. Done when it passes and the test
      count is recorded here. Done on 2026-12-09: `mise run check` passes under one host ticket,
      89 tests.
