# Design

## Context

See proposal.md - Why. `mise lock` keeps a build that is already locked for the declared
version, so the rows move only when they are resolved afresh.

## Goals / Non-Goals

- Goal: the lock names build 20261201 on the three platforms it already declares, and nothing else
  in it moves.
- Non-goal: other tools in the lock, the platform list, or the GitLab job images.

## Decisions

- **Drop the Python rows and run `mise lock python`, rather than editing URLs by hand.** Mise
  writes the URL, checksum and provenance together; a hand edit could pair a URL with the wrong
  checksum. A plain `mise lock python` keeps the locked build and moves nothing.
- **Build 20261201, not 20261208.** The newer build carries only 3.14.11 and was published on
  2026-12-09.

## Risks / Trade-offs

- [The regenerated rows name another build] → read the three URLs after the lock and compare each
  checksum with the release's published digest before the commit.

## Migration Plan

Land through the lane; dev is published, main follows only through its pull and merge requests.
Rollback is a revert of the lock rows.
