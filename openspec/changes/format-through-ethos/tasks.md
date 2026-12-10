## 1. Implementation

- [ ] 1.1 `mise run check` runs `ethos lane format --check` in place of its Prettier
      step. Done when `.config/mise/config.toml` says so.
- [ ] 1.2 `mise run fix` runs `ethos lane format --apply` after the pipeline projection,
      with the head read in the same command. Done when the task says so.
- [ ] 1.3 `.config/checks/prettier/prettierignore` is removed and no tracked file outside
      the OpenSpec archive names it. Done when a repository search finds none.
- [ ] 1.4 `CHANGELOG.md` records the change under `[Unreleased]`. Done when it reads so.

## 2. Verification

- [ ] 2.1 `mise run check` passes on the lane head. Done when it exits 0.
- [ ] 2.2 An independent review of the whole change has no open finding. Done when every
      finding is answered in code or in design.md.
