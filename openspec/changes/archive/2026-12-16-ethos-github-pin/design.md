## Context

See [proposal.md](proposal.md). The selection is a tracked file, so the pin reaches each checkout that
picks up the landing. The console in use does not move: ETHOS's family hook names a runtime under
ETHOS's installations folder, and a GitHub-pinned release installs to a different folder of Mise's
store than the `http:ethos` table did.

## Goals / Non-Goals

**Goals:**

- Select 0.2.0-beta.14 through the one pin the release publishes, with `locked_verify_provenance`
  on, so that no adoption step reads the selection as a conflict.
- Keep every other lock entry as it is: same versions, checksums and platform rows.
- Learn what the GitHub backend writes for each of this repository's three declared platforms and
  record it.

**Non-Goals:**

- Moving the version; beta.14 stays.
- A release, and any change to the ingestion capability, its sources, tests or gates.
- Removing the host's `http-ethos` installation, which waits for every adopter.

## Decisions

1. **The bare pin replaces the table.** The distribution spec requires one entry,
   `"github:HengYangDS/ethos" = "<version>"` under `[tools]`, with `locked_verify_provenance = true`
   under `[settings]` and no other option for that tool; `ethos adopt` and `ethos lane repair-paradigm
   --pin` write exactly that and read the table as an `adoption_conflict`. The archives are the same
   bytes: the table's three rows already name the release's own assets, so a full `mise lock` reads
   each platform's asset and its digest equals the row the table held.
2. **The edit is made by hand, not through `ethos lane repair-paradigm --pin`.** The repair plans the
   same lines but ships with its own patch; dmgr's run of it carried a 129 KB patch with front-matter
   state changes. This Change is three declaration lines and the lock, each checked against ETHOS's
   published form.
3. **The lock is regenerated whole.** `mise lock` re-resolves every tool, so the Change accepts its
   result only where every entry but ETHOS's keeps its version and checksum; where another entry
   moves, the entry is restored or the lock is redone with `mise lock --paths` naming only the pin,
   because one `--paths` flag is needed per path.
4. **The three declared platforms are the release's.** `linux-arm64`, `linux-x64` and `macos-arm64`;
   this repository declares no musl row, so the migration narrows nothing for other machines.
5. **The provenance record is not an attestation check by itself.** ETHOS's provenance page records
   that Mise has no option naming a GitHub attestation's signer workflow or source ref, so a lock's
   `provenance = "github-attestations"` records that Mise checked the archive against the attestation;
   it proves neither the signer nor the ref. The Change says what the install checked and no more.

## Risks / Trade-offs

- **A full lock moves another tool.** Accepted only where every other entry keeps its version and
  checksum; otherwise the lock's diff is read entry by entry and the Change stops for the owner.
- **The install path moves in Mise's store.** The GitHub pin installs below a different folder than
  the table did; ETHOS's family hook names its own installations folder, so the bound runtime does
  not move, and a worktree that still carries the old declaration keeps the old folder.
- **Provenance is recorded, not proven.** The lock's field records that Mise checked the archive
  against the release's attestation; it names no signer or source ref, and an install with no token
  at all is unproved here until this Change's own install is read.
