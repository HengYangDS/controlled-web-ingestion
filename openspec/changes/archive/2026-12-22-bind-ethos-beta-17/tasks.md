# Tasks

## 1. Pin and runtime

- [x] 1.1 Pin `github:HengYangDS/ethos` at `0.2.0-beta.17` in `.config/mise/config.toml` and
      regenerate `.config/mise/mise.lock`. Done when the lock names beta.17 with the three
      platform rows and `provenance = "github-attestations"`, and every other lock entry keeps its
      version and checksum (mise also added `checksum_source = "mise-versions"` to `cue`'s
      macos-arm64 row; its version and digest are unchanged).
- [x] 1.2 Bind the repository-family runtime to 0.2.0-beta.17 with the beta.17 console's
      `ethos hook install`, keeping 0.2.0-beta.14 as the rollback. Done when
      `.git/ethos/runtime/CURRENT` names the beta.17 runtime, `ROLLBACK` names the beta.14
      runtime, and `ethos --version` in the lane reads 0.2.0-beta.17.

## 2. Projections and tests

- [x] 2.1 Regenerate `.github/workflows/verify.yml` and `.gitlab-ci.yml` from the verification
      model 0.2.0-beta.17 ships through `ethos lane project`. Done when
      `ethos lane project --check` passes and the only rendering change is the upload step's `if`
      condition (and any other model change is accounted for).
- [x] 2.2 Update `tests/contract/test_ci_runtime_bootstrap.py` to assert the new upload
      condition. Done when the contract tests pass.

## 3. Records and checks

- [x] 3.1 Name 0.2.0-beta.17 in `README.md` and record the pin move in `CHANGELOG.md` under
      `[Unreleased]`. Done when the documentation check passes.
- [x] 3.2 Run `mise run check` on the lane head. Done when it exits 0.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Propose on GitHub, wait for its checks, land, close out, publish `dev` and `main` on both
  forges, retire the GitHub proposal, preserve the lane evidence and retire the lane.
