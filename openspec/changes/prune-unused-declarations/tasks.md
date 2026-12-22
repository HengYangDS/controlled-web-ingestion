# Tasks

## 1. Declarations

- [ ] 1.1 Drop the `cue` tool pin from `.config/mise/config.toml` and regenerate
      `.config/mise/mise.lock`. Done when the lock has no `cue` entry and every other entry keeps
      its version, checksum and URL.
- [ ] 1.2 Drop `.ethos/workspace.toml` from `openspec.material_paths` in `.ethos/profile.toml`.
      Done when the boundary contract test passes.

## 2. Records and checks

- [ ] 2.1 Record the removal in `CHANGELOG.md` under `[Unreleased]`. Done when the documentation
      check passes.
- [ ] 2.2 Run `mise run check` on the lane head. Done when it exits 0.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Propose on GitHub, wait for its checks, land, close out, publish `dev` and `main` on both
  forges, retire the GitHub proposal, preserve the lane evidence and retire the lane.
