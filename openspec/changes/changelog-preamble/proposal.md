## Why

On 2 December 2026 the owner decided that every governed changelog's preamble names Keep a
Changelog and Semantic Versioning by name with unversioned links, in one sentence ETHOS declares
once, and that no entry records a switch of format version. ETHOS 0.2.0-beta.14 holds that sentence
in its paradigm and reports a `changelog-preamble` gap; this repository's preamble still names 2.0.0
in its links, and its `Unreleased` section records a format switch, so the report names the gap on
every head.

## What Changes

- The Changelog's preamble keeps its own opening sentence ("All notable changes to Controlled Web
  Ingestion are recorded here.") and replaces the versioned sentence with the one ETHOS declares:
  `The format follows [Keep a Changelog](https://keepachangelog.com/), and versions follow
[Semantic Versioning](https://semver.org/).` The format version a repository follows is a fact the
  paradigm owns, and a preamble no longer repeats it.
- The `Unreleased` entry that records the switch to Keep a Changelog 2.0.0 leaves the file: the
  owner's decision is that no entry records a change of format version.
- No released entry is rewritten. The rule judges the preamble alone, and `[0.1.0]` stays as
  written.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The changelog's structure, its entries and the benchmark's behaviour stay as they are; only
the preamble's wording and one unreleased entry change, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` alone. No source, test, gate or CI file changes. The Change lands on `dev`.
`tasks.md` is the sole progress ledger.

Out of scope: the format version the repository follows (the paradigm owns it), the released
entries, and every other governed repository's preamble.
