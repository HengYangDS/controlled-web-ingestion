# Design

## Context

`pyproject.toml` declares no supported environments, so uv solves the lock for every platform. The
repository's jobs run on macOS and Linux, and a release is installed there.

## Goals / Non-Goals

**Goals:**

- The lock resolves for macOS and Linux only, with every package version unchanged.
- The changelog cites the latest stable Keep a Changelog.

**Non-Goals:**

- Moving any package version, the Python floor or any tool pin. The repository's supply stays frozen
  apart from this narrowing.
- Rewriting earlier changelog entries.

## Decisions

### The environments are ETHOS's own

ETHOS declares `sys_platform == 'darwin'` and `sys_platform == 'linux'`. This repository takes the
same two markers, so that the fleet has one form until ETHOS declares the supported platforms as
part of its base. A plain `uv lock` keeps every locked version when the ranges still admit it, and
only drops the wheels and packages that the two systems never install.

### Only the reference to Keep a Changelog changes

Keep a Changelog 2.0.0 keeps the six change types, dates, `Unreleased` and `[YANKED]`, so the
existing entries already conform. Its guidance is to adopt a newer format version without
rewriting history.

## Risks / Trade-offs

- [A package's version moves while relocking] → The lock's package names and versions are compared
  before and after; any difference stops the Change.
