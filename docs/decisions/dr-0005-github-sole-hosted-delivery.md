---
subject: controlled-web-ingestion:decision:github-sole-hosted-delivery
role: decision
state: canonical
decision_id: DR-0005
decision_status: accepted
date: 2026-12-23
relations:
  current_owner:
    - ../../.ethos/release.toml
    - ../../.config/ci/verification.toml
  supersedes: DR-0003
  updates:
    - DR-0001
    - DR-0002
---

# DR-0005: GitHub is the sole hosted delivery plane

## Context

DR-0003 made GitHub and GitLab independent, complete delivery planes, each with its own review,
protection, hosted CI and protected publication path. The repository owner then directed that the
Controlled Web Ingestion project be removed from GitLab and the project was permanently deleted.
The repository's GitLab peer, CI projection and runner declarations named a plane that no longer
exists, and every publication to it failed.

## Decision

GitHub is the repository's sole hosted delivery plane. It carries the source, policy, schemas,
documentation, evidence, the GitHub Actions projection and the protected publication path.
`.ethos/release.toml` declares GitHub as its one publication peer, and the repository ships no
GitLab pipeline, parameters, runner entry or projection.

Delivery follows one path: an owned Work Lane, a reviewed candidate, a GitHub pull request with
GitHub Actions, and protected `main` on GitHub. Since `main` mirrors `dev` (DR-0002), the path is
a pull request from `dev` to `main`; when it has passed its hosted checks on the exact head,
GitHub's `main` is published as a fast-forward to the identical signed commit and the pull request
is recorded as merged. GitHub Actions executes the same repository-owned verification commands as
before; the explicit Firecrawl runtime validation remains a separate local acceptance gate.

## Alternatives Rejected

- **GitHub and GitLab as two independent planes (DR-0003):** the ruling this record supersedes;
  GitLab no longer hosts the project, so the second plane has no repository, protection or runner
  to verify.
- **GitHub as snapshot/mirror of GitLab:** rejected for the reason DR-0003 gave: it hides CI/CD and
  protection drift behind a shallow copy.
- **One forge as the sole CI authority over an unverified second plane:** rejected because it
  leaves a stated delivery plane unverified.
- **Cross-platform auto-push or auto-merge:** rejected because an unavailable or compromised forge
  must not cause another forge to publish without its own review and protected-branch controls.

## Consequences and Boundary

- `.github/workflows/verify.yml` is the one hosted projection, a thin projection over the owner
  scripts under `tools/ci/`, generated from the verification model that ETHOS ships, instantiated
  by `.config/ci/pipeline.cue` from the parameters in `.config/ci/verification.toml`.
- GitHub action references are pinned to reviewed commit identifiers and run with least-privilege
  `contents: read` permissions.
- Each publication receipt names platform, repository identity, source head, candidate head,
  workflow identifier, required jobs, outcome, timestamp, branch-protection observation, and
  limitations.
- A GitHub outage is an external block for publication. It is not a reason to weaken gates, create
  a personal permanent runner, or substitute historical proof.
- Historical evidence, chronicled closeouts and archived OpenSpec changes that name GitLab stay as
  written; they record what was true when they were produced.

## Evidence and Revisit

Decided by the repository owner, who removed the GitLab project and its local remotes before the
Change `remove-gitlab-delivery-plane` brought the declarations, the specification and the
documentation to the one-plane model. Revisit only if the owner admits a second hosted delivery
plane again; that needs a new decision record and its own repository, protection, hosted CI and
publication evidence.
