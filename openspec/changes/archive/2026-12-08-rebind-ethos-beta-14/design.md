# Design

## Context

See [proposal.md](proposal.md). The move follows ETHOS's successor-first adopter cutover: bind the
release in the lane, prove, publish for review, land, and publish the accepted head. The runtime
selection lives in the Git common directory, so binding in the lane moves the whole repository
family at once; the predecessor stays as the rollback until the landing is accepted.

## Goals / Non-Goals

**Goals:**

- Run every gate and lifecycle command of the benchmark, locally and in the hosted jobs, on
  0.2.0-beta.14, and so run OpenSpec 2.3.0.
- Keep the 0.2.0-beta.12 runtime as the rollback until the landing is accepted.

**Non-Goals:**

- Changing any source, test, gate, CI workflow or declared command of the benchmark.
- Moving other supply; the weekly fleet wave carries supply moves.
- Releasing the benchmark or creating a tag.

## Decisions

- Install the release through native Mise from its own declaration and bind it with the console's
  `hook install`. The repository declares no ETHOS tool and keeps none, as with every earlier bind.
  Alternative considered: declaring the ETHOS tool in `.config/mise/config.toml`, as some governed
  repositories do; rejected here because it would add a second place that names the runtime.
- Before binding, the installed runtime's files must equal its manifest's inventory; `hook install`
  refuses otherwise with `hook_runtime_payload_mismatch`. The lane checks the manifest's source
  commit against the release tag's commit.
- Launch every local proof under the lane's own `mise exec`, so a declared command gate finds the
  tools the repository declares.
- Record nothing in the Changelog: its entries are the benchmark's releases and supply, and no ETHOS
  bind of this repository has added one.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.12 fails under 0.2.0-beta.14] → The lane runs every gate
  before the proof. A failure is repaired at its owner, or the family binds the retained
  0.2.0-beta.12 runtime again.
- [OpenSpec 2.3.0 validates the repository's specifications more strictly than 2.0.0] → The
  `openspec` gate runs on the lane's head before the proof; a finding is repaired in this Change if
  it is the repository's, or reported to ETHOS if it is the product's.

## Migration Plan

Install the release, bind the runtime, run the gates and prove the archived head; then propose,
read both forges' review runs, land and publish `dev` and `main`. To roll back, bind the retained
runtime from a Work Lane with the current console's
`hook install --runtime <0.2.0-beta.12 runtime> --reason <text>`.
