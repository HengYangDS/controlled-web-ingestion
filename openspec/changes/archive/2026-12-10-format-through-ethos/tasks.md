## 1. Implementation

- [x] 1.1 `mise run check` runs `ethos lane format --check` in place of its Prettier, Taplo
      and Ruff steps. Done when `.config/mise/config.toml` says so.
- [x] 1.2 `mise run fix` runs `ethos lane format --apply` before the pipeline projection, with
      the head read in the same command, in place of the same three steps. Done when the
      task says so.
- [x] 1.3 `.ethos/profile.toml` declares no repository format gate. Done when its gate list
      and gate tables name none of `controlled-web-ingestion-format-documents`, `-toml` or
      `-python`.
- [x] 1.4 Mise installs none of `node`, `npm:prettier`, `ruff` or `taplo`. Done when
      `.config/mise/config.toml` and `.config/mise/mise.lock` name none of them and
      `.config/mise/locks/` holds no file.
- [x] 1.5 `.config/checks/prettier/prettierignore` is removed and no tracked file outside this
      Change, `CHANGELOG.md` and the archive names it. Done when a repository search finds
      none.
- [x] 1.6 `tests/contract/test_documentation_format.py` no longer reads the ignore file and
      still refuses a record root whose files `.gitattributes` does not mark `linguist-vendored`,
      and `docs/reference/conventions.md` describes formatting through ETHOS. Done when both
      say so.
- [x] 1.7 `CHANGELOG.md` records the change under `[Unreleased]`. Done when it reads so.

## 2. Verification

- [x] 2.1 `mise run check` passes on the lane head. Done when it exits 0.
- [x] 2.2 An independent review of the whole change has no open finding. Done when every
      finding is answered in code or in design.md.
