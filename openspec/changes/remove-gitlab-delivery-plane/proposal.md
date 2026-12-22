# Proposal

## Why

On 2026-12-22 the owner directed that the Controlled Web Ingestion project be removed from GitLab
(17:38:55 CST), the project was permanently deleted, and the `gitlab` remotes were removed from
the local checkouts. The repository still declares GitLab as a publication peer in
`.ethos/release.toml`, ships a GitLab CI projection `.gitlab-ci.yml` with its parameters, a GitLab
runner entry and a GitLab projection in the CI-projection policy, and documents GitHub and GitLab
as two independent delivery planes (DR-0003). Every publication to the declared GitLab peer now
fails because the plane no longer exists.

## What Changes

- `.ethos/release.toml` declares GitHub as the sole publication peer; the GitLab peer entry is
  removed. `.ethos/profile.toml` adds `.ethos/release.toml` to its OpenSpec material paths so a
  Change can admit an edit to the publication declaration.
- `.config/ci/verification.toml`, `.config/ci/runners.toml`, `.config/ci/pipeline.cue` and
  `.config/checks/ci-projection/policy.toml` drop the GitLab parameters, runner and projection;
  `.gitlab-ci.yml` is deleted.
- A new decision record DR-0005 makes GitHub the sole hosted delivery plane, supersedes DR-0003
  and updates DR-0001 and DR-0002 in part; the decisions index records the change.
- The `delivery-governance` specification states one complete hosted plane (GitHub), removes the
  GitLab runner-pair requirement and updates the protected-publication and local-carrier
  requirements; the `governance-closeout` specification names the GitHub endpoint and the GitHub
  publication peer.
- Current documentation and contract tests describe GitHub alone; `CHANGELOG.md` records the
  removal.

Not breaking: the GitHub Actions workflow is unchanged and compiles the same GitHub job; no product
behavior, command, schema or stored record changes. Historical evidence, chronicles, dated plans,
archived OpenSpec changes and history documents stay as written.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `delivery-governance`: hosted delivery becomes one complete GitHub plane; the GitLab runner-pair
  requirement is removed.
- `governance-closeout`: the hosted-verification and publication-topology requirements name the
  GitHub endpoint and the GitHub peer.

## Impact

`.ethos/profile.toml`, `.ethos/release.toml`, `.config/ci/verification.toml`, `.config/ci/runners.toml`,
`.config/ci/pipeline.cue`, `.config/checks/ci-projection/policy.toml`, `.gitlab-ci.yml` (deleted),
`tests/contract/test_ci_runtime_bootstrap.py`, `tests/contract/test_source_topology.py`,
`docs/decisions/`, `docs/reference/`, `docs/start/adopter-governance.md`,
`docs/architecture/controlled-web-ingestion-topology.md`, `docs/evidence/README.md`, `README.md`
and `CHANGELOG.md`.

Out of scope: re-creating a GitLab project, changing the GitHub workflow or its gates, and
rewriting historical evidence or archived records.
