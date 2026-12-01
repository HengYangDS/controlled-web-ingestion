# Tasks

## 1. Python lock

- [x] 1.1 Declare `[tool.uv] environments` for `sys_platform == 'darwin'` and `sys_platform == 'linux'` in `pyproject.toml` and relock with a plain `uv lock`; done when `uv.lock` lists both markers under `supported-markers`, holds no Windows wheel or Windows-only package, keeps every package name and version of the base lock that macOS or Linux installs, and `uv lock --check` passes. The lock keeps all 150 packages that macOS or Linux installs at their versions; it drops `httpx2-jsfetch 1.0`, which only Emscripten installs, and 480 of 2,564 wheels; no Windows wheel or marker remains; `uv lock --check` passes.

## 2. Changelog

- [x] 2.1 Cite Keep a Changelog 2.0.0 in `CHANGELOG.md` and record this Change under `[Unreleased]`; done when the reference names 2.0.0, earlier entries are unchanged and the formatting check passes. The reference and one `[Unreleased]` entry changed; the formatting check passes.

## 3. Verification

- [x] 3.1 Run every `mise run check` command on the lane; done when all pass. All pass, the 89 tests included.

## Workflow follow-up

- Resulting-HEAD proof, integration, official archive and exact lane retirement are native ETHOS and OpenSpec records.
- Hosted acceptance follows publication: the published `dev` push starts the GitHub workflow by itself, and it and the GitLab pipeline pass.
