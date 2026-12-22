# Tasks

## 1. Pin and runtime

- [x] 1.1 Pin `github:HengYangDS/ethos` at `0.2.0-beta.18` in `.config/mise/config.toml` and
      regenerate `.config/mise/mise.lock`. Done when the lock names beta.18 with the three
      platform rows and `provenance = "github-attestations"`, and every other lock entry keeps
      its version, checksum and URL.
- [x] 1.2 Bind the repository-family runtime to 0.2.0-beta.18 with the beta.18 console's
      `ethos hook install --runtime … --reason …`, keeping 0.2.0-beta.17 as the rollback. Done
      when `.git/ethos/runtime/CURRENT` names the beta.18 runtime, `ROLLBACK` names the beta.17
      runtime, and `ethos --version` in the lane reads 0.2.0-beta.18.

## 2. Screen Surface declaration

- [x] 2.1 Add `[screen] modules = ["src/web_ingestion/presentation.py"]` to `.ethos/profile.toml`.
      Done when the profile loads under beta.18 and the paradigm report names no `screen-output`
      or `structured-logging` gap.
- [x] 2.2 Confirm the generated Forge pipelines still conform under beta.18. Done when
      `ethos lane project --check` passes.

## 3. Records and checks

- [x] 3.1 Name 0.2.0-beta.18 in `README.md` and record the pin and the declaration in
      `CHANGELOG.md` under `[Unreleased]`. Done when the documentation check passes.
- [x] 3.2 Run `mise run check` on the lane head. Done when it exits 0.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Propose on GitHub, wait for its checks, land, close out, publish `dev` and `main` on both
  forges, retire the GitHub proposal, preserve the lane evidence and retire the lane.
