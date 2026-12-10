# Design

## Context

See proposal.md — Why. ETHOS's shipped format ownership assigns each path one
formatter: Prettier for Markdown, JSON and YAML, Taplo for TOML, Ruff for Python,
OpenSpec for `openspec/config.yaml`, `openspec/specs/**` and each active Change, and the
package manager for lock files. It runs the Prettier, Taplo, Ruff and Node that it ships,
and reads this repository's `prettier.toml`, its Prettier ignore file, `taplo.toml` and
`ruff.toml` under `.config/checks/` as native increments.

Measured here on 2026-12-10 at the lane head `e46d4e2`:

- `ethos lane format --check` passed on 104 files with no change, read-only, in 12.6 s.
  Its selection held every path this repository's Prettier step covered except
  `openspec/config.yaml`, three files under `openspec/specs/` and the two CI files, which
  ETHOS gives to OpenSpec and to the CUE projection; it also held the 43 Python and 11 TOML
  files that the repository's Ruff and Taplo steps format.
- It selected nothing under the archived Changes or the four roots that `.gitattributes`
  marks `linguist-vendored`, which ETHOS reads as received; those roots track 243 Markdown,
  70 YAML, 15 JSON and 9 TOML files.
- The ignore file excluded one path that ETHOS would otherwise format:
  `.config/mise/locks/npm-prettier/3.10.2/package.json`, which mise writes for Prettier.
- ETHOS's `source-format` gate ran in that head's full proof and passed in 12 s, beside the
  three repository format gates that check the same files.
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
the record roots are already outside that selection. The options files stay, because ETHOS
reads them.

**Drop the three repository format gates.** `source-format` checks the same files with the
same options in the same proof; keeping both would leave two owners of one check.

**Let `.gitattributes` alone name the record roots.** The contract test compared the
ignore file's record roots with the roots that `.gitattributes` marks. With the ignore file
gone, `.gitattributes` is the one list ETHOS reads, so the test has nothing to compare and
is removed; `docs/reference/conventions.md` points to that list instead of repeating it.

**Do not add the check to hosted CI.** CI runs four Python checks and gitleaks; it has
never run a formatter, so this Change removes no coverage there and adds none. Adding it
would need `http:ethos` (389,950,241 bytes on Linux x64, 277,708,114 on macOS arm64) in
a pipeline that does not otherwise install the tool, which is a separate decision.

## Risks / Trade-offs

- ETHOS's releases now set the formatter versions → a release that moves one may change
  the layout it asks for; the repository adopts ETHOS releases through a Change, whose
  check shows any drift.
- Active OpenSpec artifacts are no longer reformatted by Prettier → ETHOS's ownership
  requires asterisk emphasis there, which is what its lint accepts, so the two now agree.
- `mise run fix` needs ETHOS write admission → it runs in an admitted lane; the check
  needs none.
