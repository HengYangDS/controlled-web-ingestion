#!/usr/bin/env python3
"""Validate reviewed system declarations and all committed redacted evidence."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

_schema = importlib.import_module("web_ingestion.schema")
load_named_schema = _schema.load_named_schema
validate_document = _schema.validate_document
_presentation = importlib.import_module("web_ingestion.presentation")
Problem = _presentation.Problem
Result = _presentation.Result
configure_logging = _presentation.configure_logging
emit = _presentation.emit
logger = _presentation.logger

DECLARATIONS = {
    ROOT / "system" / "policies" / "ingestion-policy.json": "ingestion-policy",
    ROOT / "system" / "policies" / "authorized-workloads.json": "authorized-workloads",
    ROOT / "system" / "projections" / "routing.json": "routing",
}


def main() -> int:
    configure_logging()
    failures: list[str] = []
    for path, schema_name in DECLARATIONS.items():
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
            schema = load_named_schema(schema_name)
        except (OSError, ValueError) as error:
            failures.append(
                f"{path.relative_to(ROOT)}: cannot validate against {schema_name}: {error}"
            )
            continue
        failures.extend(
            f"{path.relative_to(ROOT)}: {error}" for error in validate_document(document, schema)
        )
    for path in sorted((ROOT / "evidence").rglob("*.json")):
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
            schema = load_named_schema("evidence")
        except (OSError, ValueError) as error:
            failures.append(f"{path.relative_to(ROOT)}: cannot validate against evidence: {error}")
            continue
        failures.extend(
            f"{path.relative_to(ROOT)}: {error}" for error in validate_document(document, schema)
        )
    if failures:
        for failure in failures:
            logger.error(failure, extra={"check": "validate-schemas"})
        emit(
            Result(
                command="validate-schemas",
                ok=False,
                problem=Problem(
                    title="Schema validation failed",
                    evidence=f"{len(failures)} problem(s): {failures[0]}",
                    impact="Declarations or evidence do not meet their schemas.",
                    fix="Fix the reported problems and rerun validate_schemas.py.",
                ),
            )
        )
        return 1
    emit(
        Result(
            command="validate-schemas",
            ok=True,
            fields=(
                ("status", "validated"),
                ("declarations", len(DECLARATIONS)),
                ("evidence", len(list((ROOT / "evidence").rglob("*.json")))),
            ),
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
