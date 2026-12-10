# Proposal

## Why

Four tracked documents have no reader. On 10 December 2026 eighteen agent sessions worked on copies
of this repository, six of them with every document present, and none opened these four. No current
file outside the archived Changes links to them or names their paths, and neither the repository's
checks, its two pipelines nor ETHOS 0.2.0-beta.14 read what they hold. What each one says is held
elsewhere or is read by nothing:

- `docs/_meta/taxonomy.toml` declares only `[extension_roots]`. ETHOS reads this file for its
  `states`, `roles` and `retained` sections, which it does not declare, and reads an absent file as
  an empty one.
- `docs/decisions/decision-dependency-map.md` holds one paragraph on how the four decisions depend
  on each other, and no link reaches it.
- `docs/decisions/decision-code-links.md` maps the repository's position to `src/web_ingestion/`,
  `system/` and `tools/benchmark/`, which DR-0004 states, and the ETHOS boundary to `.ethos/` and
  its gates, which `.ethos/profile.toml` declares.
- `evolution/ledger.toml` records the controlled-admission hypothesis. Its claim and challenge
  restate DR-0004 and `AGENTS.md`, its proof and review references point at records the evidence
  index lists, and its retirement conditions name either a new target, purpose, data class,
  topology, exposure or sink, which DR-0004's revisit condition and `AGENTS.md` already govern, or a
  reproducible failure of admission, redaction, promotion, provenance or teardown, which would be a
  defect repaired by its own Change.

## What Changes

- Move the dependency paragraph of `docs/decisions/decision-dependency-map.md` into
  `docs/decisions/decision-index.md` under its own heading, and remove the map.
- Remove `docs/_meta/taxonomy.toml`, `docs/decisions/decision-code-links.md` and
  `evolution/ledger.toml`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No decision, requirement, contract or behavior changes, so `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`docs/decisions/decision-index.md` and the four removed paths; the `docs/_meta/` and `evolution/`
directories leave the tree. The experiment's records stay with the session that ran it and are not
evidence in this repository; the reader search is reproducible from the tree. `tasks.md` is the sole
progress ledger.
