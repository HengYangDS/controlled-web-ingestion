# Design

## Context

ETHOS reads the opening of `AGENTS.md`, the text after its title up to its first section, and
reports a gap unless that opening contains the words of the paragraph its paradigm declares.

## Goals / Non-Goals

**Goals:**

- The entry's opening carries the declared paragraph word for word.

**Non-Goals:**

- Rewording the repository's own boundaries, verification commands or layout rules.
- Changing how ETHOS checks the entry.

## Decisions

### The paragraph follows the repository's own first sentence

The opening first says what this repository is and is not; the declared paragraph then says how an
agent finds the current governance state. The text is the paradigm's, wrapped at the file's
existing width.

## Risks / Trade-offs

- [The paradigm's paragraph changes in a later ETHOS release] → The Change that binds that release
  updates this opening, as the paradigm report will name it.
