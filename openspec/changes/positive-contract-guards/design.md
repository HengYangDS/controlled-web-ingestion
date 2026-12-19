## Context

See [proposal.md](proposal.md). All three files are unittest contract tests run by
`tools/ci/run_tests.py` inside the `controlled-web-ingestion-tests` gate. Both projections
(`.gitlab-ci.yml` and `.github/workflows/verify.yml`) are rendered from `.config/ci/pipeline.cue` by
`tools/ci/project.py`, and `mise run check` runs `tools/ci/project.py --check`.

## Goals / Non-Goals

**Goals:**

- Replace each of the eight absence assertions with an equality over the complete accepted set.
- Keep every existing positive assertion that the new equalities do not duplicate.
- Make a new item in an accepted set fail the contract until it is declared in the test.

**Non-Goals:**

- Changing sources, tools, gates, the pipeline model or specifications.
- Adding guards for retired names that the language runtime already refuses.

## Decisions

1. **The runner command list is one exact list.** The bootstrap test parses `run_tests.py` with
   `ast`, finds the `commands` assignment in `main` and compares every element of every command
   (unparsed expression source) with the one accepted command
   `[runtime_python, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"]`. A second
   command, or a matching literal in a comment, no longer passes. `args.python` stays only as the
   argparse default passed to `_runtime_python`, which the same test already requires to be
   resolved through `sys.executable`.
2. **Projections are parsed, then compared as exact maps.** Both `.gitlab-ci.yml` and
   `.github/workflows/verify.yml` are read with `tests/contract/_ci_projection.py`, a strict
   reader for the YAML subset the renderer emits; it raises on any construct outside the subset
   (flow collections, quoted-key oddities, unexpected indentation, trailing comments), so a layout
   or syntax change fails the test instead of being skipped. Each projection's top-level keys, job
   keys, step key sets and exact environment name-to-value maps equal the accepted declaration; a
   new variable, a changed value or a new key fails until declared. The reader is standard library
   only, so the tests add no dependency.
3. **Command entries equal the accepted list.** GitLab `script:` entries (both the shared
   `.python-contracts` job and `security`) and GitHub `run:` values are compared, in order, with
   the exact accepted lists from the parsed documents. The GitLab lists live in
   `test_source_topology.py`, whose subject is the projection over the owner scripts; the GitHub
   list lives in `test_ci_runtime_bootstrap.py`. Absence assertions on commands the list already
   covers are deleted rather than duplicated, and the redundant text-matching test over both
   planes is removed.
4. **The runtime import boundary is an allowlist.** The test parses every `src/web_ingestion/**/*.py`
   with `ast` and collects the absolute top-level import names from `import` and `from ... import`
   statements; relative imports stay inside the package. The collected set equals the exact allowlist:
   `__future__`, 23 standard-library modules and the two runtime dependencies the package imports,
   `certifi` and `trafilatura`. The boundary's reason (the runtime is independent of the ETHOS
   product and of undeclared dependencies) is stated in the test name and a comment.

## Risks / Trade-offs

- **A legitimate new import fails the allowlist until declared.** This is the contract: the change
  that adds an import updates the declared set in the same Change.
- **The projection reader supports only the emitted YAML subset.** A renderer change that emits
  another construct fails the test with a parse error; the reader is extended in the same Change
  that changes the renderer. `tools/ci/project.py --check` still pins both projections to
  `.config/ci/pipeline.cue`.
