## Context

The repository declares its tools by version in `.config/mise/config.toml` with
`locked = true`, and its ETHOS profile names each path a Change may touch. ETHOS was
the one tool it runs but never names, and its declaration path was not among those
paths.

## Goals / Non-Goals

**Goals:**

- `mise exec -- ethos` runs 0.2.0-beta.14 in this repository without an absolute
  installation path.
- A later Change can declare or move that tool without first widening the profile in
  a separate Change.

**Non-Goals:**

- Moving the runtime selection, changing the product, or touching a released version.
- Widening `material_paths` beyond the two files this Change needs.

## Decisions

**Widen the profile first, in the same Change.** The profile's list is the one owner
of which paths a Change may touch; adding the declaration path to it is what makes
the declaration itself admissible. Both edits stay in one Change because either
alone leaves the repository unable to declare the tool that runs its gates.

**`http:ethos` at `0.2.0-beta.14`.** The Git common-dir already selects that
release; the `http:` key reads the release tarballs over HTTPS with the declared
checksums and needs no GitHub API token. It is the key most of the governed
repositories use.

**Lock only this tool.** `mise lock http:ethos` writes one entry and leaves the
Python lock and every other tool untouched, which keeps this Change apart from the
supply work that `[Unreleased]` already records.

## Risks / Trade-offs

- The profile change means the next Change may edit the Mise configuration without a
  further profile edit; that is intended, and the file remains the single owner of
  the tool supply.
- If a declared digest disagreed with the release, `mise install --locked` refuses
  instead of running a substituted archive; the repository check exercises that path.
