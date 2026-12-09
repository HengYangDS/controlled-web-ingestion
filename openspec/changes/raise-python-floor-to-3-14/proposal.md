## Why

On 9 December 2026 the owner asked that every governed repository's Python floor rise to 3.14,
leaving dmgr alone, and said 「开动」 to the order I proposed. symphron moved the same day; wib
still declares `>=3.12` even though its Mise tool is already Python 3.14.10, so its declared floor
and the interpreter it installs disagree.

## What Changes

- Raise `requires-python` to `>=3.14`, keeping the repository's rule of no upper bound
  (`AGENTS.md`), and update that rule's line to the new floor.
- Reduce the GitHub `verify.yml` matrix to Python 3.14: the matrix proves the declared floor, and
  jobs below it would contradict it.
- Remove the GitLab `python 3.12` and `python 3.13` jobs, with their pinned images, from
  `.gitlab-ci.yml`; the 3.14 job stays.
- Re-resolve `uv.lock`, whose header records the floor.
- Record the move under `Unreleased` in `CHANGELOG.md`.
- **BREAKING**: a consumer on Python 3.12 or 3.13 can no longer install wib.

Out of scope: filmkit and the three film repositories, which wait on a decision about a dependency;
and dmgr, which the owner excluded.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The declared interpreter range is packaging metadata, not a behaviour requirement.

## Impact

`pyproject.toml`, `AGENTS.md`, `.github/workflows/verify.yml`, `.gitlab-ci.yml`, `uv.lock` and
`CHANGELOG.md`. The evidence files that record the July 2026 three-version matrix are history and
stay as they are.
