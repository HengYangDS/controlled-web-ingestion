## Context

wib declares `requires-python = ">=3.12"` without an upper bound, a boundary its `AGENTS.md` tells
agents to preserve. Its Mise tool is already Python 3.14.10, installed four days ago with the
supply wave, so the declared floor and the interpreter disagree: a consumer reading the metadata
would believe 3.12 works, while the repository installs and tests on 3.14. Two pipelines carry the
old floor: GitHub's `verify.yml` matrix names 3.12, 3.13 and 3.14, and GitLab defines a job per
version with its own pinned image.

## Goals / Non-Goals

- Goal: the declared floor, the installed interpreter and the pipelines name Python 3.14 alone.
- Non-goal: changing the no-upper-bound rule, and touching the July 2026 evidence that records
  the three-version matrix as history.
- Non-goal: moving any dependency version the floor does not require.

## Decisions

1. **`>=3.14`, no upper bound.** The repository's own boundary keeps the shape; only the number
   moves, and `AGENTS.md`'s line follows it in the same commit.
2. **The GitHub matrix reads 3.14 alone.** A matrix job below the floor would fail at install; the
   floor is what the matrix exists to prove.
3. **The two GitLab jobs go.** Their images are pinned per Python version, so the jobs and their
   digests leave together; the 3.14 job keeps its digest.
4. **`uv.lock` re-resolves to the new floor.** Its header moves to `>=3.14`; wheel rows for
   excluded interpreters are pruned by `uv`, and the diff is read to say nothing else moved.
5. **The check runs on the locked environment.** `mise run check` runs `uv run --locked`, so the
   tests exercise Python 3.14 once the lock is re-resolved.

## Risks / Trade-offs

- **A consumer on 3.12 or 3.13** can no longer install wib; the release notes say so, and the
  previous tag keeps working for anyone who needs it.
- **The GitLab job removal** happens in the CUE declaration that renders both forges' pipelines;
  `tools/ci/project.py --check` and `ETHOS lane project --check` fail on any drift, so a mismatch
  shows before the proof.
- **The July evidence** stays byte-identical; it records what was true then.

## Migration Plan

The lane lands to `dev` and publishes to both forges; the next release carries the floor. Rolling
back is reverting this Change before a release; after a release, a consumer that needs 3.12 pins
the previous tag.
