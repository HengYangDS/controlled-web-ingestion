## Why

The archived Change `positive-contract-guards` replaced the `tools/ci` file listing with an
equality over `Path.iterdir()`. On both hosted CI planes the first Python step creates
`tools/ci/__pycache__` before the contract test runs, so the listing included the interpreter's
bytecode cache and the contract test failed on the proposal head
`d1631d0806f22d9fca26a6cae14cb00968879fa8` (GitHub Verify run 50486276907, GitLab pipeline 25260).
The directory's source contract is its regular files; bytecode cache directories are not source.

## What Changes

- `tests/contract/test_ci_runtime_bootstrap.py`: the `tools/ci` listing compares only the regular
  files (`path.is_file()`) with the five accepted owner tools, so an interpreter bytecode cache
  directory neither fails the contract nor hides a stray file.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. Only the contract test's directory listing changes; the accepted tools and behavior stay the
same, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`tests/contract/test_ci_runtime_bootstrap.py`. Out of scope: `src/`, `tools/`, the pipeline model,
both projections, the specifications, and the other repositories.
