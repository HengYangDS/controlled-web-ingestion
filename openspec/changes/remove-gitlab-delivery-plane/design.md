# Design

## Context

See [proposal.md](proposal.md). ETHOS compiles publication peers from `.ethos/release.toml`, and
`ethos lane project` compiles the declared projections from `.config/ci/pipeline.cue`, the
parameters in `.config/ci/verification.toml` and the policy in
`.config/checks/ci-projection/policy.toml`. The verification model ETHOS ships makes the `gitlab`
section optional (`if policy.gitlab != _|_`), so a parameters file that declares only GitHub
compiles a GitHub workflow alone. DR-0003 and the `delivery-governance` specification still
require two independent hosted planes, and current documentation repeats that model.

## Goals / Non-Goals

**Goals:**

- Declare GitHub as the one publication peer and one hosted CI projection.
- Remove the GitLab pipeline, its parameters, runner entry and projection-policy entry in one
  batch.
- Record the ruling as DR-0005 under the Docs Registry contract and bring the delivery-governance
  specification and current documentation to the one-plane model.
- Keep `.github/workflows/verify.yml` byte-identical and every product behavior unchanged.

**Non-Goals:**

- Re-creating a GitLab project or restoring a `gitlab` remote.
- Changing the GitHub workflow, its gates or the verification commands.
- Rewriting historical evidence, chronicles, archived OpenSpec changes or history documents.

## Decisions

1. **GitHub is the sole publication peer.** `.ethos/release.toml` keeps one
   `[[publication.peers]]` entry for GitHub; `ethos status` validates the declaration and
   `ethos publish` defaults to the declared peers. `.ethos/profile.toml` lists
   `.ethos/release.toml` among its OpenSpec material paths, so the Change admits that edit.
2. **Remove the GitLab CI surface together.** `.gitlab-ci.yml` is a compiled projection, so the
   GitLab entry leaves `.config/checks/ci-projection/policy.toml`, the `[gitlab]` parameters and
   `supply.checks.gitlab` leave `.config/ci/verification.toml`, the GitLab runner leaves
   `.config/ci/runners.toml`, and the file is deleted; `ethos lane project --check` then compiles
   and compares only the GitHub workflow.
3. **DR-0005 supersedes DR-0003 and updates DR-0001 and DR-0002 in part.** The docs registry
   requires a changed ruling to be a new record: DR-0005 restates the kept GitHub plane, DR-0003
   becomes `superseded` with `superseded_by` and its banner, and the sentences in DR-0001 and
   DR-0002 that name GitLab gain `updated_by` and the "(Replaced by DR-0005.)" mark.
4. **The specifications change by delta.** In `delivery-governance`, `Hosted delivery planes
remain independent and complete`, `Protected publication requires current platform evidence`
   and `Local carrier closure preserves outstanding hosted obligations` are restated for one
   GitHub plane, and `GitLab CI runs only on the declared project runner pair` is removed. In
   `governance-closeout`, `Closeout records evidence classes independently` and `ETHOS publication
names existing hosted repositories` name the GitHub endpoint and the GitHub peer.
5. **Contract tests assert the complete declared plane set.** The CI bootstrap test checks that the
   publication peers, parameters, runners, supply checks and projection policy declare GitHub
   alone; the GitLab pipeline assertions and the `.gitlab-ci.yml` reads are removed.

## Risks / Trade-offs

- [ETHOS refuses a single publication peer or a single projection] → `ethos status --json` and
  `ethos lane project --check` run in the lane; the shipped verification model makes `gitlab`
  optional and the projection compiler compiles the declared relations.
- [Removing the GitLab parameters changes the compiled GitHub workflow] → `ethos lane project
--check` compares the compiled `.github/workflows/verify.yml` byte for byte, and the diff must
  show no change to it.
- [A decision record mark or supersession is refused by the docs registry] → `ethos status --json`
  reports docs-registry gaps; the front matter and banners follow the docs registry form.
- [A current document keeps naming GitLab as a live plane] → a repository-wide search after the
  edit leaves the word only in historical evidence, chronicles, dated plans, archived changes and
  history.

## Migration Plan

Edit the publication declaration, CI parameters, runners, projection policy and pipeline comment;
delete `.gitlab-ci.yml`; update the tests, decision records, specification, documentation and
changelog; run `mise run check` and the full proof; land, publish `dev` and `main` on GitHub, and
retire the lane. To roll back, restore the removed peer, parameters, runner, policy entry and file
from the prior commit; publication to GitLab would additionally need a re-created project and
remote.
