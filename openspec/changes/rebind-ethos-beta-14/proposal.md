# Proposal

## Why

The repository runs ETHOS 0.2.0-beta.12, which embeds OpenSpec 2.0.0. The owner asked that every
governed repository run OpenSpec at its latest stable release; this repository declares no OpenSpec
of its own, so it takes the version that the ETHOS release it binds embeds. 0.2.0-beta.14, the
latest ETHOS release, embeds OpenSpec 2.3.0, the latest stable release on npm, which has been out
longer than the fleet's 24-hour release age.

## What Changes

- Bind the repository family to the 0.2.0-beta.14 runtime, installed with native Mise from the
  release's own declaration, through its console's `hook install`, keeping 0.2.0-beta.12 as the
  rollback. The repository declares no ETHOS tool in its Mise configuration and keeps none.
- Name 0.2.0-beta.14 in the README's status.

What 0.2.0-beta.13 and 0.2.0-beta.14 change that bears on this repository (a selection; the
releases' changelog entries are the full lists):

- The `openspec` gate runs OpenSpec 2.3.0. A Change whose MODIFIED requirement grows past 500
  characters fails OpenSpec's own validation from 2.2.0 on; this Change modifies no requirement.
- **BREAKING** in ETHOS: ETHOS supports macOS and Linux only, and the ETHOS distribution needs
  Python 3.14. The repository's CI already runs on macOS and Linux only, and the runtime carries its
  own interpreter, so the repository keeps the Python 3.14.10 it pins.
- **BREAKING** in ETHOS: `ethos land --release` derives its tag from `VERSION`. A closeout, which
  aligns `main` with `dev` under the repository's `accepted_ff` mirror, creates no tag; a later
  release of this repository names its version in `VERSION` and in `CHANGELOG.md` first.
- The CI model that adopters render from moved `jdx/mise-action` to v5.3.0. This repository renders
  its pipelines from its own `.config/ci/pipeline.cue`, and the lane's projection check reports them
  conforming under 0.2.0-beta.14, so no workflow file changes.

Not breaking for the repository: the ingestion contracts, the command line, the evidence schemas,
the gates and the CI workflows do not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The bind changes the governance runtime, not the ingestion contracts, so `skip_specs: true`
applies.

## Impact

The repository-common runtime selection under the Git common directory and `README.md`. Out of
scope: any supply move, which the weekly fleet wave carries, and any release of the repository.
