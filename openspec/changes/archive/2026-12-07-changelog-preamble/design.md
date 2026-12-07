# Design

## Context

ETHOS declares one changelog preamble sentence in its repository paradigm and reports
`changelog-preamble` when a governed changelog's opening does not carry it, or links a versioned
Keep a Changelog or Semantic Versioning page. The obligation reports and does not block: the
accepted requirement in `repository-paradigm` keeps a changelog report-only, so rewording one is the
repository's own act. See `proposal.md` for why, and "A changelog preamble links no versioned format
page" for the obligation.

## Goals / Non-Goals

**Goals:**

- The preamble carries the sentence ETHOS declares, so the report names no `changelog-preamble` gap.
- The preamble keeps this repository's own opening sentence, which the requirement allows.
- No unreleased entry records a switch of format version, and every released entry keeps its bytes.

**Non-Goals:**

- Changing the format version the repository follows. The paradigm owns it.
- Changing the entry grammar or any source, test or CI file.
- Touching any other governed repository's preamble.

## Decisions

### 1. Replace the versioned sentence and keep the local one

The preamble holds two sentences: "All notable changes to Controlled Web Ingestion are recorded
here.", then the convention sentence. The requirement keeps local sentences around the declared one,
so only the second changes its words.

### 2. Remove the unreleased entry that records the format switch

`Unreleased` holds "This changelog follows Keep a Changelog 2.0.0, which keeps the format of 1.1.0."
The owner decided that no entry records a switch of format version. The entry is unreleased, so
removing it rewrites no history.

Alternative considered: leave the entry and change only the preamble. Rejected because the entry
states the version the preamble must no longer state, and the decision covers entries as well as the
preamble.

### 3. Take the version out of both links

The preamble links `https://keepachangelog.com/` and `https://semver.org/`. The check refuses
either versioned site, so dropping one version and keeping the other would still report the gap.

### 4. Leave released entries as written

`[0.1.0]` is released history and stays as written, as the requirement states.

## Risks / Trade-offs

- A wrong word in the sentence keeps the gap → the paradigm repair names the sentence ETHOS
  declares, so the next edit copies it from there.
- A reader loses the exact format version from the file → the links lead to the pages that state it.

## Migration Plan

One commit on the lane's branch changes `CHANGELOG.md`. No step reads the version from the preamble
at build time, so no rollback beyond `git revert` is needed.

## Open Questions

None.
