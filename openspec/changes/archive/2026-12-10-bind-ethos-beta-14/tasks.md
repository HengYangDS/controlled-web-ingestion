## 1. Declaration

- [x] 1.1 Add `.config/mise/config.toml` and `CHANGELOG.md` to `material_paths` in
      `.ethos/profile.toml`. Done when `ethos status` reports no
      `openspec_material_path_uncovered` gap for either path.
- [x] 1.2 Declare `[tools."http:ethos"]` at `0.2.0-beta.14` in
      `.config/mise/config.toml`, with the three platform rows, the release's
      checksums and `bin_path = "ethos/bin"`. Done when `mise exec -- ethos
--version` in this worktree reads `0.2.0-beta.14`.
- [x] 1.3 Lock it with native `mise lock http:ethos`. Done when the lock names the
      same version and three platforms with the declared digests, and the lock diff
      holds no other tool entry.
- [x] 1.4 Record the declaration in `CHANGELOG.md` under `[Unreleased]`.

## 2. Verification

- [x] 2.1 `mise run check` passes on the lane head. It ran at c6d1b1b under a host
      ticket queued 10:22:40 CST: 89 tests in 6.603s, every schema, documentation,
      format and secret check clean, 5m25s from queue to the log's last write.
