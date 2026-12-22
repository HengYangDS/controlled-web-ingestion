---
subject: controlled-web-ingestion:decision:delivery-train-boundary
role: decision
state: canonical
decision_id: DR-0002
decision_status: accepted
date: 2026-10-14
relations:
  current_owner:
    - ../../.ethos/release.toml
    - ../../.config/ci/verification.toml
  updated_by: DR-0005
---

# DR-0002: Separate the published root from the ETHOS authoring train

## Context

The prior profile mapped both release and accepted roles to `main`, while also
declaring the retired topology work branch as candidate. The roles then became
indistinguishable to ETHOS: a clean protected root could not mint a lane, and
recreating the retired branch as a candidate would misrepresent its history.

## Decision

`main` remains the protected published release root. ETHOS uses three distinct
local delivery roles, in this order: `dev`, then `candidate/dev`, then one
`work/*` branch for each bounded change.

The ETHOS repository paradigm fixes these names. On 2026-10-15 accepted closeout
renamed the former `accepted/controlled-web-ingestion` and
`candidate/controlled-web-ingestion` refs to them.

The candidate branch is the sole review source. It may advance only through an
owned, proven Work Lane. On publication, the same reviewed candidate head is
presented through both independent forges; each platform's `main` advances only
through its own protected review and hosted CI path. (Replaced by [DR-0005](dr-0005-github-sole-hosted-delivery.md).)

Since 4 November 2026 `main` also mirrors `dev`: `.ethos/release.toml` declares
the release mirror `accepted_ff`, so accepted closeout advances both refs to the
same proven head (Change `mirror-main-to-dev`). The roles stay distinct: `dev` is
the accepted branch and `main` the release branch, and only their heads coincide
after each publication. Each platform's `main` still advances only through its
own review: a pull request on GitHub and a merge request on GitLab, each from
`dev` to `main`, whose hosted checks pass on the exact head before that
platform's fast-forward is published. (Replaced by [DR-0005](dr-0005-github-sole-hosted-delivery.md).)

## Alternatives Rejected

- **Mapping the release and accepted roles to `main`:** rejected because the
  roles became indistinguishable and a clean protected root could not mint a
  lane.
- **Recreating the retired topology branch as the candidate:** rejected because
  it would misrepresent that branch's history.

## Consequences and Boundary

Separating delivery roles restores a fail-closed lifecycle without adding a
runtime environment or a standing service.

- The bootstrap commit establishes only the branch-role contract; it does not
  broaden any acquisition policy or Firecrawl authorization.
- Bootstrap creates the accepted and candidate refs from the merged release
  head after this decision is published. Subsequent work starts in an ETHOS
  Work Lane and carries its local lease.
- GitHub Actions and GitLab CI both remain required before their respective
  protected `main` publications. A platform or runner outage is recorded as an
  external blocker, never bypassed by direct pushes or a personal ad-hoc CI
  service. (Replaced by [DR-0005](dr-0005-github-sole-hosted-delivery.md).)

## Evidence and Revisit

Revisit only if either forge's protected-branch model or ETHOS lane semantics
change. (Replaced by [DR-0005](dr-0005-github-sole-hosted-delivery.md).) A desire for a shorter branch graph is not sufficient reason to merge
release and accepted roles again. ETHOS's release mirror is the lane-semantics
change behind the 4 November 2026 revision; it keeps the two roles separate.
