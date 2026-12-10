# Proposal

## Why

ETHOS's repository paradigm declares the paragraph that every governed repository's `AGENTS.md`
opens with: use the installed ETHOS product, follow `ethos status`, let OpenSpec own Change intent,
and obtain a passing `ethos lane prewrite` decision before changing tracked files. This
repository's entry omits it, so the paradigm report names an `agents-entry` gap, and an agent that
starts here is never pointed at the repository's current governance state.

## What Changes

- Add the declared paragraph to the opening of `AGENTS.md`, after the sentence that names the
  repository and before its sections; the title and every section stay as they are.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement or behavior changes, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`AGENTS.md` only. `tasks.md` is the sole progress ledger.
