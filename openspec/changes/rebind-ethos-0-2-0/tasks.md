# Tasks

## 1. Pin and runtime

- [x] 1.1 Pin `github:HengYangDS/ethos` at `0.2.0` in `.config/mise/config.toml` and regenerate
      `.config/mise/mise.lock`. Done when the lock names 0.2.0 with the three platform rows and
      `provenance = "github-attestations"`, and every other lock entry keeps its version, checksum
      and URL.
- [x] 1.2 Bind the repository-family runtime to the installed 0.2.0 runtime with the 0.2.0
      console's `ethos hook install --runtime … --reason …`, keeping 0.2.0-beta.18 as the
      rollback. Done when `.git/ethos/runtime/CURRENT` names the 0.2.0 runtime, `ROLLBACK` names
      the beta.18 runtime, and `ethos --version` in the lane reads 0.2.0.

## 2. Pipeline

- [x] 2.1 Confirm the generated GitHub Actions workflow still conforms under 0.2.0. Done when
      `ethos lane project --check` passes and `.github/workflows/verify.yml` is unchanged.

## 3. Records and checks

- [x] 3.1 Name 0.2.0 in `README.md` and record the move in `CHANGELOG.md` under `[Unreleased]`.
      Done when the documentation check passes.
- [x] 3.2 Run `mise run check` on the lane head. Done when it exits 0.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Propose on GitHub, wait for its checks, land, close out, publish `dev` and `main` on GitHub,
  retire the GitHub proposal, preserve the lane evidence and retire the lane.
