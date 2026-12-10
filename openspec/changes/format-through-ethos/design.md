# Design

## Context

See proposal.md — Why. ETHOS's shipped format ownership assigns each path one
formatter: Prettier for Markdown, JSON and YAML, Taplo for TOML, OpenSpec for
`openspec/config.yaml`, `openspec/specs/**` and each active Change, and the package
manager for lock files. It reads this repository's
`.config/checks/prettier/prettier.toml` and `.config/checks/taplo/taplo.toml` as native
increments.

Measured here on 2026-12-10: `ethos lane format --check` passed on 104 files, read-only.
Its selection held every path this repository's Prettier step covered except
`openspec/config.yaml`, three files under `openspec/specs/` and the two CI files, which
ETHOS gives to OpenSpec and to the CUE projection; it also covered 43 Python files and
11 TOML files that Taplo and Ruff own here.

## Goals / Non-Goals

**Goals:**

- One owner decides the layout of this repository's Markdown, JSON and YAML: ETHOS's
  format ownership, reached through `mise run check` and `mise run fix`.

**Non-Goals:**

- Hosted CI, TOML and Python formatting, and the product's behaviour; the decisions
  below say why each stays as it is.

## Decisions

**Keep Taplo and Ruff.** ETHOS's ownership covers only Prettier's languages here; TOML
and Python keep their own formatters and their steps stay.

**Drop the ignore file with its only reader.** `.config/checks/prettier/prettierignore`
existed to exclude the OpenSpec archive from Prettier; ETHOS's ownership already leaves
that archive to its owner, so the file has no consumer afterwards. The Prettier options
file stays, because ETHOS reads it.

**Do not add the check to hosted CI.** CI runs four Python checks and gitleaks; it has
never run a formatter, so this Change removes no coverage there and adds none. Adding it
would need `http:ethos` (389,950,241 bytes on Linux x64, 277,708,114 on macOS arm64) in
a pipeline that does not otherwise install the tool, which is a separate decision.

## Risks / Trade-offs

- Active OpenSpec artifacts are no longer reformatted by Prettier → ETHOS's ownership
  requires asterisk emphasis there, which is what its lint accepts, so the two now agree.
- `mise run fix` needs ETHOS write admission → it runs in an admitted lane; the check
  needs none.
