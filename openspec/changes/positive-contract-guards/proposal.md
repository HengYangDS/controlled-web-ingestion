## Why

The owner set the positive-contract rule on 19 December 2026: a contract asserts the complete
accepted set by equality, an assertion that an old name, file, configuration or behavior is absent
is a reverse patch and is forbidden, and when something is retired the contract names the set that
remains. A refusal or security boundary is written as a positive contract of its own over the inputs
it must refuse, with the reason it is a boundary.

Three contract tests in this repository still assert absence instead of naming the accepted set.
The ETHOS `positive-contract` scan read 8 lines in 3 files at `1bfc7335b` on 19 December 2026:
`tests/contract/test_ci_runtime_bootstrap.py` lines 20, 33, 66, 102 and 104 (a runner command form,
the environment variable name, a host path prefix and two shell commands the projections must not
carry), `tests/contract/test_ethos_boundary.py` lines 77 and 78 (two product-import forms the
runtime must not contain) and `tests/contract/test_source_topology.py` line 34 (a shell command the
GitLab projection must not carry). Two neighbouring command absence lines that the new equalities
subsume, `test_ci_runtime_bootstrap.py` line 103 and `test_source_topology.py` line 33
(`assertNotIn("unittest discover", projection)`), go with them.

## What Changes

- `tests/contract/test_ci_runtime_bootstrap.py`: the runner-command assertion parses
  `tools/ci/run_tests.py` with `ast` and requires its `commands` list to equal the one accepted
  command built with the resolved runtime interpreter; both Forge projections are read with the
  strict YAML-subset reader in `tests/contract/_ci_projection.py` and each job's structure, exact
  environment variable map and step key sets equal the accepted declaration; the GitHub `run:`
  command list equals the complete accepted list; the `tools/ci` file list equals the five owner
  tools. The host path, shell command and environment-name absence checks are deleted where the
  equalities now cover them.
- `tests/contract/test_ethos_boundary.py`: the runtime import boundary becomes one equality between
  the AST-collected absolute import set of `src/web_ingestion/**/*.py` and the accepted allowlist of
  modules (the standard library and the two runtime dependencies the package imports, `certifi`
  and `trafilatura`); an ETHOS product import is outside that allowlist.
- `tests/contract/test_source_topology.py`: the GitLab projection is read with the same strict
  reader and its `script:` entries in both jobs equal the exact declared owner and gitleaks command
  lists; its command absence assertions fold into that equality, and the redundant text-matching
  test over both planes is removed because the equalities subsume it.
- `tests/contract/_ci_projection.py` (new): a small reader for the YAML subset that the renderer
  emits, raising on any construct outside it so a layout or syntax change fails instead of being
  silently skipped.
- No source, schema, gate, pipeline model or specification changes: the tests only state the
  contracts positively.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. Only contract tests change; the accepted behavior, policy, schemas, evidence and gates stay
the same, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`tests/contract/test_ci_runtime_bootstrap.py`, `tests/contract/test_ethos_boundary.py` and
`tests/contract/test_source_topology.py`, and this Change's files. Out of scope: `src/`, `tools/`,
the pipeline model and both projections, the specifications, and the other repositories.
