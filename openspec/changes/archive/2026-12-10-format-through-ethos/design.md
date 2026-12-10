# Design

## Context

See proposal.md — Why. ETHOS's shipped format ownership assigns each path one
formatter: Prettier for Markdown, JSON and YAML, Taplo for TOML, Ruff for Python,
OpenSpec for `openspec/config.yaml`, `openspec/specs/**` and each active Change, and the
package manager for lock files. It runs the Prettier, Taplo, Ruff and Node that it ships,
and reads this repository's `prettier.toml`, `taplo.toml` and `ruff.toml` under
`.config/checks/` as native increments; until this Change it read `prettierignore` beside
them, and the third bullet below says what that file did. Its `markdown-lint` gate lints
the Markdown under `openspec/**` with its shipped configuration, which requires asterisk
emphasis there.

Measured here on 2026-12-10 at the lane head `e46d4e2`:

- `ethos lane format --check` passed on 104 files with no change, read-only, in 12.6 s.
  Its selection held every path this repository's Prettier step covered except
  `openspec/config.yaml`, three files under `openspec/specs/` and the two CI files, which
  ETHOS gives to OpenSpec and to the CUE projection; it also held the 43 Python and 11 TOML
  files that the repository's Ruff and Taplo steps format.
- It selected nothing under the archived Changes or the four roots that `.gitattributes`
  marks `linguist-vendored`, which ETHOS reads as received. At that head the archive tracks
  229 Markdown, 70 YAML and 5 TOML files, and those four roots 14 Markdown, 15 JSON and
  4 TOML.
- The ignore file excluded one path that ETHOS would otherwise format:
  `.config/mise/locks/npm-prettier/3.10.2/package.json`, which mise writes for Prettier.
- ETHOS's `source-format` gate ran in that head's full proof and passed in 12 s, beside the
  three repository format gates, which ran the same formatters over the same tree except
  the six files the first bullet names.
- ETHOS ships Prettier 3.10.2, Ruff 0.17.6 and Node 26.14.0, the versions this repository
  locks, and Taplo as `@taplo/cli` 0.7.0, where this repository locks `taplo` 0.10.0.

## Goals / Non-Goals

**Goals:**

- One owner decides the layout of this repository's text: ETHOS's format ownership,
  reached through `mise run check`, `mise run fix` and the proof's `source-format` gate.
- Nothing that only the replaced steps used stays behind.

**Non-Goals:**

- Hosted CI and the product's behaviour; the decisions below say why CI stays as it is.

## Decisions

**Retire the repository's formatter tools.** After the change nothing here runs `node`,
`npm:prettier`, `ruff` or `taplo`: ETHOS formats with its own, and its code gates take Node
from this repository's lock only for JavaScript, which this repository has none of. The
tools leave `.config/mise/config.toml`, and `mise lock` removes their entries from
`mise.lock`. The npm package lock under `.config/mise/locks/` goes with Prettier.

**Drop the ignore file once it excludes nothing.** ETHOS reads it, but with the package
lock gone the only path it kept out of ETHOS's selection no longer exists; the archive and
the vendored roots are already outside that selection. The options files stay, because
ETHOS reads them.

**Drop the three repository format gates.** `source-format` runs the same three formatters
over the same tree with the same options in the same proof; keeping both would leave two
owners of one check. The six files of the first bullet lose theirs either way: this
repository's Prettier step rewrote them, and ETHOS leaves the OpenSpec carriers to OpenSpec
and the pipeline files to the generator. ETHOS's `markdown-lint` still lints OpenSpec
Markdown for spacing and emphasis, and `project --check` still regenerates the pipeline
files, but no check judges the OpenSpec carriers' layout afterwards.

**Keep `.gitattributes` as the list of vendored roots.** The contract test did two things:
it compared the ignore file's record roots with the roots `.gitattributes` marks
`linguist-vendored`, and it asserted that every tracked file under those roots carries the
attribute. Removing the ignore file takes away the subject of the first only, so the test
keeps the second. `.gitattributes` names the vendored roots; the archive stays ETHOS's own,
and `.ethos/profile.toml` names `evidence/` as a record root.

**Refuse before writing in `mise run fix`.** The format step runs first, so a lane that is
not admitted gets its refusal before the pipeline files are regenerated; the admission
check needs the head, which no earlier step changes.

**Do not add the check to hosted CI.** CI runs four Python checks and gitleaks; it has
never run a formatter, so this Change removes no coverage there and adds none. Adding it
would need `http:ethos` (389,950,241 bytes on Linux x64, 277,708,114 on macOS arm64) in
a pipeline that does not otherwise install the tool, which is a separate decision.

## Risks / Trade-offs

- ETHOS's releases now set the formatter versions → a release that moves one may change
  the layout it asks for; the repository adopts ETHOS releases through a Change, whose
  check shows any drift.
- Active OpenSpec artifacts are no longer reformatted → this repository's Prettier step
  used to rewrite their asterisk emphasis to underscores, which ETHOS's `markdown-lint`
  refuses through the shipped `MD049: { style: asterisk }` for `openspec/**/*.md`;
  removing that step ends the disagreement. Their layout has no check, as the third
  decision says.
- `mise run fix` needs ETHOS write admission → it runs in an admitted lane and refuses
  elsewhere; the check needs none and runs in a plain clone.
