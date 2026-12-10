# Design

## Context

The documentation check requires six canonical directories under `docs/`, complete front matter on
their pages and local links that resolve; `docs/_meta/` and `evolution/` lie outside it. ETHOS's
documentation registry reads `docs/_meta/taxonomy.toml` only for its state and role vocabularies
and its retained originals. The proposal names the four documents and what replaces each.

## Goals / Non-Goals

**Goals:**

- Every remaining page under `docs/decisions/` is reached from the decision index.
- No tracked declaration remains that nothing reads.

**Non-Goals:**

- Removing documents that a person, a record or a check reaches. The documentation indexes, the
  decision template, the implementation plan, the evidence chronicle and the architecture page stay,
  although the experiment opened none of them.
- Changing any decision, requirement, contract, test or tool.
- Editing archived Changes that name the removed paths; they record history.

## Decisions

### A document goes only when nothing reads it

The experiment shows which documents agents open; it cannot show which ones people, records or
tools use. So a document is removed only when it also has no link or path reference in a current
file and no check, pipeline or ETHOS code reads it. Twenty-five other documents that the experiment
never opened stay, because one of these reaches each of them.

### The dependency paragraph joins the index

It is the one passage of the four with no other home, and the index is the page that lists the four
decisions it relates.

## Risks / Trade-offs

- [A person opens a removed file by hand] → Git history keeps each file; the commit names every
  removed path.
- [A later ETHOS release reads `extension_roots`] → The Change that binds that release adds the
  declaration it needs.
- Rollback is a revert of the implementation commit.
