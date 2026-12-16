# Tasks

## 1. Pin

- [x] 1.1 Add `locked_verify_provenance = true` under `[settings]` and replace the
      `[tools."http:ethos"]` table and its platform sub-table in `.config/mise/config.toml` with
      `"github:HengYangDS/ethos" = "0.2.0-beta.14"` under a comment that names the release. Done when
      no `http:ethos` text remains in the configuration and the three digests the table held equal
      the release's published `SHA256SUMS` rows.
      No `http:ethos` text remains; the three digests (`e8f7d48d…`, `1519aa55…`, `50da6520…`) equal
      the rows the table held and the release's `SHA256SUMS` (read 16 December 18:56 +08:00).
- [x] 1.2 Regenerate the lock with `mise lock`. Done when each ETHOS entry names that platform's
      archive and carries `provenance = "github-attestations"`, every other entry keeps its version
      and checksum, and `mise lock --check` exits 0.
      The full lock wrote the three platforms, each with `provenance = "github-attestations"`, and
      pruned `http:ethos`; it also added `checksum_source = "mise-versions"` to gitleaks' three rows
      with their digests unchanged, and `mise lock --check` then exits 0.
- [x] 1.3 Install the locked supply and read the console. Done when `mise install --locked` passes,
      the installed console prints `0.2.0-beta.14`, and whether the install needed a token is
      recorded.
      `mise install --locked` passes; the console prints `ethos 0.2.0-beta.14 (0.2.0b14;
      d379cb3d8be3; OpenSpec 2.3.0)`; with no `GH_TOKEN` or `GITHUB_TOKEN` in the environment, the
      lock's provenance step downloaded and verified all three archives.

## 2. Record and check

- [x] 2.1 Record under `Changed` in the Changelog's `Unreleased` section that the selection is the
      bare GitHub pin with `locked_verify_provenance`, the table form that adoption now reports as a
      conflict, and what the install verified. Done when the repository's documentation check passes.
      The entry replaced the one that still named the `http:ethos` table; the documentation check
      validated 28 canonical documents and `ethos lane format --check` passed.
- [x] 2.2 Run the repository's check on the lane head as the child of one host ticket. Done when
      `mise run check` exits 0.
      `mise run check` exited 0 at 2026-12-16 19:00:26 (+08:00), after waiting for the host's
      admission from 18:47: 89 tests OK, schemas validated, 28 canonical documents, source topology
      validated, `project.py --check`, lane format passed, gitleaks found no leaks. Log at
      `/tmp/wib-check-1216.log`.

## Workflow follow-up

- Archive this Change and prove the archived head once.
- Publish the proposal for review, land, publish `dev` and `main`, read the hosted job back; then
  retire the lane.
- Tell the 工具供应链 session that this repository has moved, so the host's `http-ethos`
  installation can be removed once the last adopter has moved.
