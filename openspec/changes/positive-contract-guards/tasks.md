# Tasks

## 1. Rewrite the contract tests

- [x] 1.1 In `tests/contract/test_ci_runtime_bootstrap.py`, replace the runner-command absence
      assertion with an AST equality over the `commands` list in `main`, compare each projection's
      structure, exact environment map and the GitHub `run:` list by equality, and delete the
      absence checks that equality now covers. Done when the test passes and a planted extra
      environment name or run command fails it.
- [x] 1.2 In `tests/contract/test_ethos_boundary.py`, replace the two runtime import absence
      assertions with one equality between the AST-collected absolute import set of
      `src/web_ingestion/**/*.py` and the declared allowlist. Done when the test passes and a planted
      import of another module fails it.
- [x] 1.3 In `tests/contract/test_source_topology.py`, replace the GitLab projection's command
      absence assertions with one equality of its `script:` entries to the exact owner command list.
      Done when the test passes and a planted script entry fails it.
- [x] 1.4 Answer the independent review: read both projections with the strict reader
      `tests/contract/_ci_projection.py`, compare exact environment value maps and step key sets,
      assert the runner command list by AST, and correct the proposal inventory and the allowlist
      wording. Done when a planted environment value change, extra runner command, script entry
      after a blank line, added `before_script` key or flow-style GitHub step each fails the tests.

## 2. Record and check

- [x] 2.1 Validate the Change with the official OpenSpec command and run the repository's check on
      the lane head under one host ticket. Done when `openspec validate positive-contract-guards
      --strict` passes and `mise run check` exits 0.

## Workflow follow-up

- Run one independent review of the code change before archive.
- Archive this Change, prove the archived head, publish the proposal, land, publish `dev` and `main`,
  read the hosted jobs back, then retire the lane.
