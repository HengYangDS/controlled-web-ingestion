---
subject: controlled-web-ingestion:decision:dual-hosted-delivery
role: decision
state: canonical
decision_id: DR-0003
decision_status: superseded
date: 2026-10-14
relations:
  current_owner:
    - ../../.ethos/release.toml
    - ../../.config/ci/verification.toml
  superseded_by: DR-0005
---

# DR-0003: Operate GitHub and GitLab as independent delivery planes

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

## Context

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

Controlled Web Ingestion is published through two forges, GitHub and GitLab,
and each forge has its own review, branch protection and hosted CI.

## Decision

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

GitHub and GitLab are each complete, first-class repositories for Controlled
Web Ingestion. Each carries source, policy, schemas, documentation, evidence,
the controlled GitHub Actions or GitLab CI projection, and its own protected
publication path. GitHub is not a source snapshot, a passive mirror, or a
fallback for GitLab; GitLab retains the same standing.

Both platforms execute the same repository-owned verification commands. Their
hosted observations remain independent: a successful GitHub Actions run does
not prove GitLab CI, and a successful GitLab pipeline does not prove GitHub
Actions. The explicit Firecrawl runtime validation remains a separate local
acceptance gate and is not converted into generic hosted CI on either platform.

Delivery follows one path:

1. An owned Work Lane.
2. A reviewed candidate.
3. A GitHub pull request with GitHub Actions.
4. A GitLab merge request with GitLab CI.
5. Protected `main` on each platform.

The local ETHOS train is the authoring and integration control. It does not
privilege either hosted forge. Before an implementation release, the candidate
head must be identical on both remotes; each platform's protected `main` must
advance only through its own reviewed change path and current hosted evidence.

Since `main` mirrors `dev` (DR-0002), that path is a pull request on GitHub and a
merge request on GitLab, each from `dev` to `main`. When one platform's request
has passed its hosted checks on the exact head, that platform's `main` is
published as a fast-forward to the identical signed commit, and the forge
records the request as merged. Neither platform's result publishes the other's
`main`.

## Alternatives Rejected

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

- **GitHub as snapshot/mirror:** rejected because it hides CI/CD and protection
  drift behind a shallow copy.
- **One forge as the sole CI authority:** rejected because it leaves the other
  stated delivery plane unverified.
- **Cross-platform auto-push or auto-merge:** rejected because an unavailable
  or compromised forge must not cause the other forge to publish without its
  own review and protected-branch controls.

## Consequences and Boundary

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

- `.github/workflows/verify.yml` and `.gitlab-ci.yml` are thin, independent
  host projections over the same owner scripts under `tools/ci/`, generated
  from the one verification model that ETHOS ships, instantiated by
  `.config/ci/pipeline.cue` from the parameters in `.config/ci/verification.toml`.
- GitHub action references are pinned to reviewed commit identifiers and run
  with least-privilege `contents: read` permissions.
- Each publication receipt names platform, repository identity, source head,
  candidate head, workflow or pipeline identifier, required jobs, outcome,
  timestamp, branch-protection observation, and limitations.
- A platform outage is an external block for that platform. It is not a reason
  to weaken gates, create a personal permanent runner, or substitute historical
  proof.
- GitLab CI runs only on the project-locked runner pair `ci-linux-arm64-container` and
  `ci-linux-arm64-container-protected` on the dedicated CI Linux ARM64 host. Ref protection
  selects the runner, and every job runs in a digest-pinned image from the runners' allowlist,
  without privileged mode or the host Docker socket. This pair is the declared GitLab runner
  contract while the organization offers no instance or group runner, and such a runner replaces
  it. A runner in a person's login session, such as a shell executor on a workstation account, is
  a personal runner and is not eligible.

## Evidence and Revisit

> Superseded by [DR-0005](dr-0005-github-sole-hosted-delivery.md) on 2026-12-23. This record no longer governs.

Revisit only when one platform's branch-protection model, hosted runner
contract, repository ownership, or security boundary changes. A convenience
request to reduce independent verification is insufficient.
