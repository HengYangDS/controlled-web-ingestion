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

1. **The runner command is one exact string.** The bootstrap test reads `run_tests.py` as text, so
   the accepted command is asserted by `assertIn` of the exact literal
   `[runtime_python, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-v"]`. `args.python`
   stays only as the argparse default passed to `_runtime_python`, which the same test already
   requires to be resolved through `sys.executable`.
2. **Environment names are compared as sets over a whole projection.** Every uppercase key at any
   indentation in the projection text is an environment variable name (YAML keys elsewhere are
   lowercase) and the set equals the exact accepted names: nine in the GitLab pipeline and five in
   the GitHub workflow. A new variable enters only by updating the declared set.
3. **Command entries equal the accepted list.** GitLab `script:` entries and GitHub `run:` values
   are extracted from the projection text and compared, in order, with the exact accepted list. The
   GitLab list lives in `test_source_topology.py`, whose subject is the projection over the owner
   scripts; the GitHub list lives in `test_ci_runtime_bootstrap.py`. Absence assertions on commands
   the list already covers are deleted rather than duplicated.
4. **The runtime import boundary is an allowlist.** The test parses every `src/web_ingestion/**/*.py`
   with `ast` and collects the absolute top-level import names from `import` and `from ... import`
   statements; relative imports stay inside the package. The collected set equals the exact allowlist:
   `__future__`, 23 standard-library modules and the two declared distributions `certifi` and
   `trafilatura`. The boundary's reason (the runtime is independent of the ETHOS product and of any
   undeclared dependency) is stated in the test name and a comment.

## Risks / Trade-offs

- **A legitimate new import fails the allowlist until declared.** This is the contract: the change
  that adds an import updates the declared set in the same Change.
- **A regex on projection text depends on layout.** `tools/ci/project.py --check` already pins both
  projections to `.config/ci/pipeline.cue`, so a layout change is caught by that gate as well as by
  these tests.
