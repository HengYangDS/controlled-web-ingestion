## 1. Pin and shared rule

- [x] 1.1 Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.2.0 to
      0.3.0-beta.1 and regenerate `.config/mise/mise.lock` with native `mise lock`; done when the
      lock holds 0.3.0-beta.1 with the checksum equal to the release's `SHA256SUMS` and
      `mise lock --check --json` reports no problem. (2026-12-26: `mise lock` wrote
      `lockfile_version = 3` and pruned the 0.2.0 entry; the checksums are `729af4f6…`,
      `a8ae0f5e…` and `9ac841d7…`, equal to the release's `SHA256SUMS`;
      `mise lock --check --json` reports no problem on 12 targets; `mise install --locked`
      reports 6 of 6 tools installed.)
- [x] 1.2 Update `uv.lock` to the latest stable releases admitted by the 24-hour age; done when
      `uv lock --check` passes and `mise lock --check --json` keeps passing. (2026-12-26:
      `uv lock --upgrade` updated crawl4ai v0.9.6 -> v0.9.7, rpds-py v2026.9.1 -> v2026.12.2 and
      tokenizers v1.0.0 -> v1.0.1; `uv lock --check` passes.)
- [x] 1.3 Apply `ethos lane repair-paradigm --apply` so `openspec/config.yaml` carries the new
      shared design rule on derived measures and protected outcomes; done when the paradigm
      report has no required gap and `openspec/config.yaml` carries the rule in its design rules.
      (2026-12-26: the apply reported `repaired` for
      `repository_paradigm_openspec_rules:openspec/config.yaml:rules.design`.)
- [x] 1.4 Rebind the repository runtime to 0.3.0-beta.1 with `ethos hook install` and record the
      rollback digest; done when `ethos status --json` reports 0.3.0-beta.1 with no required gap.
      (2026-12-26: `ethos hook install --runtime <0.3.0-beta.1 runtime> --reason …` selected
      digest `afc4dcbf…` (source commit `c007b088`) and wrote the successor receipt
      `.git/ethos/receipts/runtime-selection/0.2.0.json`; `ethos --version` reads 0.3.0-beta.1.)
- [x] 1.5 Record the move under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes. (2026-12-26: `Unreleased` has a `Changed` entry
      for the pin, the shared rule and the lock update.)

## 2. Verification

- [x] 2.1 Check the repository on 0.3.0-beta.1; done when `mise run check` passes and
      `ethos prove --readiness --execute` passes. (2026-12-26 on commit `d5cf715`:
      `mise run check` passed: 119 tests OK, the schema, documentation and topology checks ok,
      lane project conforming, lane format passed and gitleaks found no leaks; readiness passed
      with no gap.)

Workflow follow-up, not tasks: archive, one full proof of the archive head, landing on `dev`,
publication to the forge, and the Lane's retirement.
