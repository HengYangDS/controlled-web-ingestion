# Tasks

## 1. Identity declarations

- [ ] 1.1 Rename the canonical project name to `web-ingest-gate` in `pyproject.toml`, `uv.lock`,
      `.ethos/profile.toml` (`profile_id` and every gate id), and the contract tests that pin them.
      Done when the old canonical name matches only historical records, evidence and neutral
      `web-ingestion` identifiers.
- [ ] 1.2 Move current-state documentation and schema titles to the new name: `subject` values,
      `README.md`, `AGENTS.md`, `docs/` prose, `system/schemas/ingestion-policy.schema.json`,
      module docstrings and `src/web_ingestion/validation.py`'s `EVIDENCE_SCHEMA`. Done when the
      documentation check passes and the tests that read these values pass.

## 2. Position record

- [ ] 2.1 Add `docs/decisions/dr-0006-web-ingest-gate-position.md` and mark DR-0004 superseded in
      `docs/decisions/README.md`. Done when the decisions index links the new record and both
      documents pass the documentation check.
- [ ] 2.2 State the narrowed position in `README.md`, `AGENTS.md`, `docs/start/first-run.md`,
      `docs/architecture/controlled-web-ingestion-topology.md`, `docs/reference/research-contract.md`
      and `openspec/config.yaml`. Done when each calls the repository the admission gate and
      redacted-evidence contract for web ingestion.

## 3. Record and checks

- [ ] 3.1 Record the change in `CHANGELOG.md` under `[Unreleased]` and update its repository links.
      Done when the documentation check passes.
- [ ] 3.2 Run each command of the `check` task on the lane head. Done when every one exits 0.
