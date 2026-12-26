# Design

## Context

See [proposal.md](proposal.md). The owner selected direction A from the expert committee of
2026-12-26 and named the project `web-ingest-gate`. The GitHub repository and the local checkout
already carry that name. Inside the repository the old name appears in three kinds of place: current
declarations, historical records, and neutral identifiers that only say "web ingestion".

## Goals / Non-Goals

**Goals:**

- One current canonical name, `web-ingest-gate`, and one prose name, _Web Ingest Gate_, wherever the
  repository declares its own identity.
- Current-state prose that states the narrowed position: the admission gate and redacted-evidence
  contract for web ingestion; acquisition and extraction belong to replaceable adapters.
- A decision record, DR-0006, that supersedes the identity record DR-0004.

**Non-Goals:**

- Making behavior match the narrowed contract. The committee found gaps (crawled pages are not each
  admitted, the allowlist is not read on `ingest`, policy declarations are not read at runtime, the
  runtime carries benchmark libraries). Those are a later Change; this one changes no behavior.
- Renaming the import package `web_ingestion`, the CLI `web-ingest`, the `web-ingestion-*` schema
  ids, or the Compose project name.
- Editing historical records or rewriting published history.

## Decisions

1. **Historical links stay intact.** DR-0004, `docs/plans/2026-07-14-...`, `docs/history/` and
   archived Changes link `docs/architecture/controlled-web-ingestion-topology.md`. The file keeps its
   path; only its title, subject and opening position paragraph change to the new name and position.
2. **DR-0004 is superseded, not rewritten.** DR-0006 records the new position and name; DR-0004's
   body stays as written, and its status fields and superseded banner change as DR-0003's did when
   DR-0005 superseded it. The decisions index marks DR-0004 `Superseded by DR-0006`.
3. **Subjective front-matter subjects move to `web-ingest-gate:*`.** `research:knowledge-systems:` is
   the Research domain prefix; its leaf becomes `web-ingest-gate`.
4. **Evidence schema id moves for new records only.** `EVIDENCE_SCHEMA` names the schema of evidence
   written now; existing evidence files are historical and keep their recorded id.
5. **Profile and gate ids move in one step.** `.ethos/profile.toml` is the single owner of the
   `profile_id` and gate ids; the two contract tests that pin them read the same values.

## Risks / Trade-offs

- [ETHOS records that key on `profile_id` or gate ids] → the profile is read from the current tree;
  past accepted records keep the id their tree declared, and the proof on this Change exercises the
  new ids end to end.
- [A consumer that filters evidence by the old schema id] → none is known; the id names the current
  schema, and the changelog states the change.

## Migration Plan

Edit current-state files in one commit, read the name in the tree, run the repository checks, then
publish `dev` and `main` through the ETHOS lane. To roll back, revert the commit; nothing external
stores the new name except future evidence and ETHOS records made after publication.
