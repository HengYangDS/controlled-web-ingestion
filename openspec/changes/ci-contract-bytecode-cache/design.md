## Context

See [proposal.md](proposal.md). The contract test asserts the complete accepted set of files in
`tools/ci`; the equality over `iterdir()` also counted the `__pycache__` directory that the Python
interpreter writes when another step imports a tool module first.

## Goals / Non-Goals

**Goals:**

- Assert the complete set of regular files in `tools/ci` by equality.
- Ignore interpreter bytecode cache directories, which are not source.

**Non-Goals:**

- Changing the accepted tools or the CI projections.
- Changing how the repository formats or runs its checks.

## Decisions

1. **Filter to regular files.** The test keeps its single equality and compares
   `sorted(path.name for path in (root / "tools" / "ci").iterdir() if path.is_file())` with the five
   accepted owner tools. A stray file still fails the contract; a cache directory does not.

## Risks / Trade-offs

- **A non-file entry in `tools/ci` is no longer reported by this contract.** The contract names the
  directory's regular files; interpreter cache directories such as `__pycache__` are runtime
  artifacts, not source. A stray regular file still fails the equality.
