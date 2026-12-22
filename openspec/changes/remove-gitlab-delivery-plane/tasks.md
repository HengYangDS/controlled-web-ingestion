# Tasks

## 1. Publication declaration and CI projection

- [ ] 1.1 Add `.ethos/release.toml` to the OpenSpec material paths in `.ethos/profile.toml`, then
      remove the GitLab peer from `.ethos/release.toml`, leaving GitHub as the sole publication
      peer. Done when `ethos status --json` reports no publication topology gap and the declared
      peer list is `["github"]`.
- [ ] 1.2 Remove the GitLab parameters from `.config/ci/verification.toml`, the GitLab runner from
      `.config/ci/runners.toml`, the GitLab projection from
      `.config/checks/ci-projection/policy.toml`, and update the comment in
      `.config/ci/pipeline.cue`; delete `.gitlab-ci.yml`. Done when `ethos lane project --check`
      passes and `.github/workflows/verify.yml` is unchanged.
- [ ] 1.3 Update the contract tests so they assert the complete declared plane set is GitHub alone
      and no longer read `.gitlab-ci.yml`. Done when `uv run --locked python
tools/ci/run_tests.py` passes.

## 2. Decision and specification

- [ ] 2.1 Add DR-0005 making GitHub the sole hosted delivery plane; mark DR-0003 superseded and
      DR-0001 and DR-0002 updated in part; update `docs/decisions/README.md`. Done when
      `ethos status --json` reports no docs-registry gap for the decision records.
- [ ] 2.2 Update `openspec/specs/delivery-governance/spec.md` and
      `openspec/specs/governance-closeout/spec.md` through this Change's deltas. Done when
      `openspec validate` passes for the Change and the rehearsed archive.

## 3. Current documentation and checks

- [ ] 3.1 Update `README.md`, `docs/reference/publication.md`, `docs/reference/admission.md`,
      `docs/reference/README.md`, `docs/start/adopter-governance.md`, `docs/evidence/README.md`,
      `docs/architecture/controlled-web-ingestion-topology.md` and `CHANGELOG.md` to describe
      GitHub as the sole hosted plane. Done when `uv run --locked python
tools/ci/check_documentation.py` passes and no current document names GitLab as a live
      plane.
- [ ] 3.2 Run `mise run check` on the lane head. Done when it exits 0.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Propose on GitHub, wait for its checks, land, close out, publish `dev` and `main` on GitHub,
  retire the GitHub proposal, preserve the lane evidence and retire the lane.
