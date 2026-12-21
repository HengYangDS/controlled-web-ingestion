#!/usr/bin/env python3
"""Render both Forge pipelines from the CUE model, or report the ones that drifted."""

from __future__ import annotations

import argparse
import importlib
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

_presentation = importlib.import_module("web_ingestion.presentation")
Problem = _presentation.Problem
Result = _presentation.Result
configure_logging = _presentation.configure_logging
emit = _presentation.emit
logger = _presentation.logger

MODEL = ".config/ci/pipeline.cue"
PROJECTIONS = {
    "github": Path(".github/workflows/verify.yml"),
    "gitlab": Path(".gitlab-ci.yml"),
}


class ProjectError(RuntimeError):
    """The CI projection cannot run with the locked toolchain."""


def cue_executable() -> str:
    """Return the CUE on PATH once it is the version that the mise configuration locks."""
    try:
        tools = tomllib.loads((ROOT / ".config/mise/config.toml").read_text(encoding="utf-8"))
        version = tools["tools"]["cue"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise ProjectError(f"cannot read the locked cue version: {error}") from error
    cue = shutil.which("cue")
    if cue is None:
        raise ProjectError("cue is not on PATH; run `mise run bootstrap`")
    observed = subprocess.run(
        (cue, "version"), check=True, capture_output=True, text=True, stdin=subprocess.DEVNULL
    ).stdout
    if not observed.startswith(f"cue version v{version}\n"):
        raise ProjectError(f"cue {version} is required; run the check through `mise run check`")
    return cue


def render(cue: str, expression: str) -> bytes:
    """Export one projection from the model alone, without any CUE module or registry."""
    command = (cue, "export", MODEL, "--expression", expression, "--out", "yaml")
    try:
        result = subprocess.run(
            command, cwd=ROOT, check=True, capture_output=True, stdin=subprocess.DEVNULL
        )
    except subprocess.CalledProcessError as error:
        detail = error.stderr.decode("utf-8", errors="replace").strip()
        raise ProjectError(f"cue export {expression} failed: {detail or error}") from error
    return result.stdout


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="fail when a projection differs")
    mode.add_argument("--write", action="store_true", help="write every projection")
    args = parser.parse_args(argv)
    configure_logging()
    try:
        cue = cue_executable()
        drifted = []
        for expression, relative in PROJECTIONS.items():
            expected = render(cue, expression)
            path = ROOT / relative
            if args.write:
                path.write_bytes(expected)
            elif not path.is_file() or path.read_bytes() != expected:
                drifted.append(relative.as_posix())
    except (ProjectError, subprocess.SubprocessError, OSError) as error:
        emit(
            Result(
                command="project",
                ok=False,
                problem=Problem(
                    title="Pipeline projection refused",
                    evidence=str(error),
                    impact="The hosted pipelines were not confirmed to match the declared CI "
                    "model.",
                    fix="Run the command through `mise run check` or `mise run fix`.",
                ),
            )
        )
        return 1
    for relative in drifted:
        logger.error(
            f"{relative} differs from {MODEL}; run `mise run fix`",
            extra={"projection": relative, "model": MODEL},
        )
    if drifted:
        emit(
            Result(
                command="project",
                ok=False,
                problem=Problem(
                    title="Pipeline projections drifted",
                    evidence=f"{len(drifted)} projection(s) differ from {MODEL}: "
                    + ", ".join(drifted),
                    impact="The hosted pipelines do not match the declared CI model.",
                    fix="Run `mise run fix` to regenerate them.",
                ),
            )
        )
        return 1
    emit(
        Result(
            command="project",
            ok=True,
            fields=(("mode", "write" if args.write else "check"),),
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
