# Tasks

## 1. Documentation paradigm

- [ ] 1.1 Write `state: canonical` in every canonical document that names `active`, and remove the
      `canonical_for` relation from every document (empty relations become `relations: {}`). Done
      when the paradigm report names no `document-state-departed` or `document-relation-departed`
      gap.
- [ ] 1.2 Remove `docs/decisions/decision-index.md` and `docs/decisions/templates/`, add
      `date: 2026-10-14` to DR-0001 to DR-0004, and give `docs/decisions/README.md` a table listing
      every record and the dependency note. Done when the paradigm report names no
      `decision-record-form` gap and the documentation check passes.
- [ ] 1.3 Remove the unreferenced `system/schemas/kernel/.gitkeep` placeholder. Done when the
      schema validation and source topology checks pass.

## 2. Tests

- [ ] 2.1 Restate the staging and promotion tests to compare the persisted record keys with the
      complete accepted set. Done when the unit tests pass and the paradigm report names no
      `positive-contract` gap.
- [ ] 2.2 Remove `tests/unit/test_ci_projection.py` with `tools/ci/project.py`. Done when the
      suite passes and no test imports the removed module.

## 3. CI verification model

- [ ] 3.1 Add `.config/ci/verification.toml`, reduce `.config/ci/pipeline.cue` to the model
      instantiation, bind `common` and `inputs` in `.config/checks/ci-projection/policy.toml`, and
      declare the runner executables in `.config/ci/runners.toml`. Done when
      `ethos lane project --check` passes after regeneration.
- [ ] 3.2 Regenerate `.github/workflows/verify.yml` and `.gitlab-ci.yml` through
      `ethos lane project` preview and apply. Done when `ethos lane project --check` reports
      conforming.
- [ ] 3.3 Remove `tools/ci/project.py`, point the `controlled-web-ingestion-ci-projection` gate and
      `mise run check` at `ethos lane project --check`, and drop the projection write from
      `mise run fix`. Done when the proof gate list names no removed script.
- [ ] 3.4 Rewrite the CI contract tests to assert the generated pipeline structure. Done when the
      contract tests pass and `mise run check` passes.
- [ ] 3.5 Update the architecture reference, `CONTRIBUTING.md` and `CHANGELOG.md` for the new
      owner. Done when the documentation check passes.

## Workflow follow-up

- Archive the Change, run the full proof at the archived head under one host ticket, land,
  publish `dev` and `main` to both forges and retire the lane.
