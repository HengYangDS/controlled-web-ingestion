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
GitLab projection must not carry).

## What Changes

- `tests/contract/test_ci_runtime_bootstrap.py`: the runner-command assertion names the exact
  command `run_tests.py` builds with the resolved runtime interpreter; each Forge projection's
  environment-variable name set and the GitHub run command list equal the complete accepted set; the
  host path and shell command absence checks are deleted where the command equality now covers them.
- `tests/contract/test_ethos_boundary.py`: the runtime import boundary becomes one equality between
  the AST-collected absolute import set of `src/web_ingestion/**/*.py` and the accepted allowlist of
  modules (the standard library and the two declared packages); an ETHOS product import is outside
  that allowlist.
- `tests/contract/test_source_topology.py`: the GitLab projection's `script:` entries equal the
  exact declared owner and gitleaks command list; its command absence assertions fold into that
  equality.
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
