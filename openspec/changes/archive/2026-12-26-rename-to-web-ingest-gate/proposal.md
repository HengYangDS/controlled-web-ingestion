# Proposal

## Why

The owner chose direction A on 2026-12-26: the repository is the admission gate and redacted-evidence
contract for web ingestion, not an acquisition or extraction tool; acquisition and extraction belong to
replaceable adapters. The owner then chose the name `web-ingest-gate` so that the name states that
narrower position. The GitHub repository and the local checkout are already named `web-ingest-gate`;
the repository's own declarations still carry the earlier name `controlled-web-ingestion` and prose
that calls the repository a broader ingress capability.

## What Changes

- The canonical project name becomes `web-ingest-gate` and the prose name _Web Ingest Gate_ everywhere
  current state declares it: `pyproject.toml`, `uv.lock` (root package name only),
  `.ethos/profile.toml` (`profile_id` and gate ids), documentation front-matter `subject` values,
  schema and policy titles, module docstrings, the research contract and the contract tests that pin
  the old values.
- Tests that pin the profile id and gate ids move with them.
- A new decision record, DR-0006, supersedes DR-0004: Web Ingest Gate is the admission gate and
  redacted-evidence contract for web ingestion. `README.md`, `AGENTS.md`, `docs/start/first-run.md`,
  the topology document, `docs/reference/research-contract.md` and `openspec/config.yaml` state that
  position. DR-0004 keeps its body and gains the superseded status and banner that DR-0003 carries.
- `system/policies/ingestion-policy.json` names the narrower scope in its `scope` string.
- The runtime-validation evidence schema id becomes `web-ingest-gate-runtime-validation-v2` for new
  evidence; evidence already recorded keeps its id.
- `CHANGELOG.md` records the rename and the position under `[Unreleased]`, and its repository links
  name `web-ingest-gate`.

Not changed: package import name `web_ingestion`, CLI name `web-ingest`, policy/routing schema ids
(`web-ingestion-*`), the Compose project name, request and admission behavior, and any historical
record (`docs/decisions/dr-0001..dr-0005`, `docs/history/`, `docs/plans/`, `evidence/`,
`openspec/changes/archive/`, including the topology document's file path, which those records link).

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement states the project name; `skip_specs: true` applies.

## Impact

`pyproject.toml`, `uv.lock`, `.ethos/profile.toml`, `README.md`, `AGENTS.md`, `CHANGELOG.md`,
`openspec/config.yaml`, `openspec/specs/delivery-governance/spec.md` (Purpose wording only),
`docs/`, `system/`, `src/` docstrings, `src/web_ingestion/validation.py`, and two contract tests.
Consumers that key on the old profile id or gate ids must read the new ones. Published history and
external contracts keep the old name where it is a historical record.
