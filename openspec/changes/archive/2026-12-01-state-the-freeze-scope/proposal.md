# Proposal

## Why

The README's status says that the frozen repository takes ETHOS binds only and no supply Change.
`lock-for-macos-and-linux` is neither: it narrows the lock to macOS and Linux on the owner's
fleet-wide platform decision and keeps every package version of 14 November. The status has to
name that kind of Change, or it misstates the history it sits beside.

## What Changes

- The README's status says that the repository takes ETHOS binds and the owner's fleet-wide
  platform decisions, and no supply Change that moves a version.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The ingestion contracts are unchanged, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`README.md` only. `tasks.md` is the sole progress ledger.
