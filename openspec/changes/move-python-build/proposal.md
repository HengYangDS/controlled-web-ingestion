# Proposal

## Why

The Python that wib's Mise toolchain installs comes from python-build-standalone build 20261026.
Build 20261201 is the newest one that has been out for more than a week; filmkit, symphron,
rethinking-work and ddwg-essentials-film already run it, and ETHOS moves to it as well.

## What Changes

- The Mise lock's three Python rows (linux-arm64, linux-x64 and macos-arm64) move from build
  20261026 to build 20261201 of CPython 3.14.10, with the checksums the release publishes.
- The declared Python version stays `3.14.10` and `requires-python` stays `>=3.14`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No specification names an interpreter build, so `skip_specs: true` applies.

## Impact

- `.config/mise/mise.lock` and `CHANGELOG.md`. The GitLab jobs run in the uv image, whose Python
  is the image's own and does not change here.
- Build 20261208 (published 2026-12-09) carries only 3.14.11 and is not taken here.
