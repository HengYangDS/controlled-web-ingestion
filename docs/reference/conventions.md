---
subject: controlled-web-ingestion:repository-conventions
role: reference
state: active
relations:
  canonical_for: repository text layout and formatting boundaries
  enforced_by: tools/ci/check_documentation.py
---

# Repository Conventions

## Text layout

All tracked text is UTF-8, LF-terminated, has a final newline, and has no
trailing whitespace. `.editorconfig` is the editor-facing baseline; the
repository-owned documentation check is the enforceable acceptance gate.

## Blank lines

Blank lines express structure; they do not decorate it.

- **One blank line** separates adjacent semantic units within the same level:
  Markdown paragraphs, lists, tables, code fences, YAML mapping blocks, TOML
  tables, shell command blocks, and Python definitions within one module.
- **Two blank lines** separate Python module-level definitions, as required by
  PEP 8. A standalone `if __name__ == "__main__"` guard may sit between
  definition groups without changing that boundary. Canonical Markdown uses
  headings plus one blank line instead.
- **No empty separator** is used inside a compact machine-readable collection
  unless its format requires it. JSON and JSONL never use decorative blank
  lines. YAML and TOML use one blank line only to separate logical blocks.
- **Three or more consecutive blank lines** are never valid in tracked text.

The boundary is semantic, not cosmetic: a formatter may normalize whitespace,
but it must not rewrite evidence values, serialized JSON, shell heredocs, or
Markdown code examples.

## Source-language rules

Python follows PEP 8: two blank lines between module-level definitions, one
blank line between methods, and no blank line that splits a coherent statement
block. Shell keeps one blank line between logical command groups. Generated
outputs belong under their declared generated-artifact paths rather than being
formatted or manually curated in place.

## Configuration rules

TOML and YAML use one blank line between top-level tables, mappings, or jobs;
related keys stay contiguous. A comment belongs to the block it explains, with
no decorative blank line separating it from that block. CI projections remain
thin and place their owner-command sequence in one contiguous command block.

## Documentation rules

Canonical Markdown starts with complete front matter, then one blank line,
then the title. Use one blank line around headings, paragraphs, lists, tables,
and fenced code blocks. Do not insert empty paragraphs merely to create visual
space. The result must remain readable in raw text and stable under review.

## Formatters

ETHOS's format ownership gives each text carrier class one formatter and runs the
formatters that ETHOS ships, with this repository's options under `.config/checks/<tool>/`
as increments:

- Prettier formats Markdown, YAML and JSON at 100 columns with preserved
  prose wrapping and leaves embedded code examples untouched.
- Taplo formats TOML at 100 columns.
- Ruff formats Python at 100 columns for the `target-version` in
  `.config/checks/ruff/ruff.toml`, which follows the `requires-python` floor in
  `pyproject.toml`.

OpenSpec's configuration, its specifications and each active Change belong to OpenSpec,
and the two generated pipeline files to the CUE projection, so no formatter rewrites them.
ETHOS's Markdown lint still checks the spacing and emphasis of the OpenSpec Markdown, the
projection check still regenerates the pipeline files, and no check judges the OpenSpec
carriers' layout.

Immutable records keep their captured bytes and are not formatter inputs. ETHOS keeps
archived OpenSpec Changes itself and treats every path that `.gitattributes` marks
`linguist-vendored` as received, leaving its layout and names as captured; `.gitattributes`
is the one list of those vendored roots.

`mise run check` checks every formatted carrier without changing files, and
`mise run fix` applies the same formatters in an admitted ETHOS lane. The format step
of each is one command, run from the repository root:

```bash
ethos lane format --check
ethos lane format --apply --authorize --expect-head "$(git rev-parse HEAD)"
```

The proof's `source-format` gate runs the same check on the exact head it proves.
