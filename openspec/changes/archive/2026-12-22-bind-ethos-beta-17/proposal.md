# Proposal

## Why

The repository pins ETHOS 0.2.0-beta.14, whose shipped verification model renders the GitHub
upload step as `if: always()`. ETHOS changed that common model after beta.14: 0.2.0-beta.17
renders `if: ${{ !cancelled() && hashFiles('build/evidence/ci/verification.json') != '' }}`.
Under 0.2.0-beta.17 and the 0.2.0-beta.18 candidate the repository's own projection gate
(`ethos lane project --check`) reports `generated_projection_drift:.github/workflows/verify.yml`,
so the repository blocks ETHOS's beta.18 release tag under ETHOS's DR-0029, while under the
pinned beta.14 it passes.

## What Changes

- `.config/mise/config.toml` pins `github:HengYangDS/ethos` at 0.2.0-beta.17, the newest published
  release; `mise.lock` is regenerated for that entry and no other tool moves.
- The repository-family runtime is bound to 0.2.0-beta.17 through the console's
  `ethos hook install`; the 0.2.0-beta.14 runtime stays as the rollback.
- `.github/workflows/verify.yml` is regenerated from the verification model that 0.2.0-beta.17
  ships; `.gitlab-ci.yml` is regenerated from the same model and changes only if the model does.
- The CI contract test asserts the upload step's new condition instead of `always()`.
- `README.md` names 0.2.0-beta.17 and `CHANGELOG.md` records the pin move under `[Unreleased]`.

Not breaking: no product behavior, command, schema or stored record changes; the hosted GitHub
job uploads the verification report when the run is not cancelled and the report exists.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change moves the governing ETHOS release and its generated pipeline, and no OpenSpec
capability requirement changes, so `skip_specs: true` applies.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.github/workflows/verify.yml` (and
`.gitlab-ci.yml` if the model changed it), `tests/contract/test_ci_runtime_bootstrap.py`,
`README.md` and `CHANGELOG.md`.

Out of scope: any other supply move, the `cue` pin, and a release or tag of this repository.
