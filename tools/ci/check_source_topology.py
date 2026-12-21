#!/usr/bin/env python3
"""Fail when runtime, system truth, tool or test ownership drift."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

_presentation = importlib.import_module("web_ingestion.presentation")
Problem = _presentation.Problem
Result = _presentation.Result
configure_logging = _presentation.configure_logging
emit = _presentation.emit
logger = _presentation.logger


def main() -> int:
    configure_logging()
    failures: list[str] = []
    for path in ROOT.glob("*.py"):
        failures.append(f"root implementation module is forbidden: {path.name}")
    for forbidden in (ROOT / "scripts", ROOT / "ops", ROOT / "policy.json"):
        if forbidden.exists():
            failures.append(f"legacy topology root remains: {forbidden.relative_to(ROOT)}")
    for required in (
        ROOT / "src" / "web_ingestion",
        ROOT / "system" / "policies",
        ROOT / "system" / "projections",
        ROOT / "system" / "supply-chain",
        ROOT / "system" / "schemas",
        ROOT / "tools" / "benchmark",
        ROOT / "tools" / "ci",
        ROOT / "tests" / "unit",
        ROOT / "tests" / "contract",
        ROOT / "tests" / "integration",
    ):
        if not required.is_dir():
            failures.append(f"required topology root missing: {required.relative_to(ROOT)}")
    for path in (ROOT / "src" / "web_ingestion").rglob("*.py"):
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, ValueError) as error:
            failures.append(f"cannot read runtime module {path.relative_to(ROOT)}: {error}")
            continue
        if "tools.benchmark" in content or "run_framework_comparison" in content:
            failures.append(f"runtime package imports benchmark lane: {path.relative_to(ROOT)}")
    if failures:
        for failure in failures:
            logger.error(failure, extra={"check": "check-source-topology"})
        emit(
            Result(
                command="check-source-topology",
                ok=False,
                problem=Problem(
                    title="Source topology check failed",
                    evidence=f"{len(failures)} problem(s): {failures[0]}",
                    impact="Runtime, system, tool or test ownership drifted from the topology.",
                    fix="Fix the reported problems and rerun check_source_topology.py.",
                ),
            )
        )
        return 1
    emit(Result(command="check-source-topology", ok=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
