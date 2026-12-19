# Tasks

## 1. Fix the directory listing contract

- [ ] 1.1 In `tests/contract/test_ci_runtime_bootstrap.py`, filter the `tools/ci` listing to regular
      files and keep the equality with the five accepted owner tools. Done when the test fails with
      a stray file present, passes with `tools/ci/__pycache__` present, and `mise run check` exits 0.
- [ ] 1.2 Validate the Change with the official OpenSpec command and run the repository's check on
      the lane head under one host ticket. Done when `openspec validate ci-contract-bytecode-cache
      --strict` passes and `mise run check` exits 0.

## Workflow follow-up

- Run one independent review of the code change before archive.
- Archive this Change, prove the archived head, publish the proposal, land, publish `dev` and `main`,
  read the hosted jobs back, then retire the lane.
