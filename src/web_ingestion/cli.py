"""The single explicit command-line entry point for Controlled Web Ingestion."""

from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
from pathlib import Path

from .bridge import BridgeError, RagBridge
from .contracts import IngestionError, IngestionRequest
from .controller import IngestionController
from .policy import PromotionError
from .presentation import Problem, Result, emit
from .runtime import RuntimeFailure, stage_with_firecrawl
from .schema import SchemaValidationError
from .staging import StageStore
from .validation import ValidationFailure, validate_authorized_workloads

REFUSAL_IMPACT = {
    "ingest": "The ingest did not report a staging receipt ready to promote.",
    "promote": "The staging receipt was not promoted.",
    "prepare-rag": "No bridge manifest was written.",
    "validate-workloads": "No validation evidence was recorded.",
}

REFUSAL_FIX = {
    "ingest": "Correct the reported condition, check any receipt already under the stage root, "
    "then run web-ingest ingest again.",
}

# Domain failures, schema validation, adapter runtime errors, malformed input or payloads and
# transport, subprocess or file-system errors are refusals; anything else still propagates as a
# defect.  ValueError covers an invalid URL port and a JSON decoding failure in an adapter
# payload; subprocess.SubprocessError covers a runtime command that times out or cannot start.
REFUSAL_ERRORS = (
    IngestionError,
    PromotionError,
    BridgeError,
    ValidationFailure,
    RuntimeFailure,
    SchemaValidationError,
    ValueError,
    OSError,
    RuntimeError,
    subprocess.SubprocessError,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    output = argparse.ArgumentParser(add_help=False)
    output.add_argument(
        "--json", action="store_true", help="write the machine document even on a terminal"
    )
    subcommands = parser.add_subparsers(dest="command", required=True)
    ingest = subcommands.add_parser(
        "ingest", parents=[output], help="admit, collect, and stage one request"
    )
    ingest.add_argument("--url", required=True)
    ingest.add_argument("--purpose", required=True)
    ingest.add_argument("--mode", required=True, choices=("static", "browser", "crawl"))
    ingest.add_argument("--max-pages", type=int, required=True)
    ingest.add_argument("--timeout-seconds", type=float, required=True)
    ingest.add_argument("--stage-root", required=True, type=Path)
    promote = subcommands.add_parser(
        "promote", parents=[output], help="explicitly promote one staging receipt"
    )
    promote.add_argument("--stage-root", required=True, type=Path)
    promote.add_argument("--receipt", required=True, type=Path)
    promote.add_argument("--confirm", action="store_true")
    bridge = subcommands.add_parser(
        "prepare-rag", parents=[output], help="prepare a body-redacted bridge manifest only"
    )
    bridge.add_argument("--bridge-root", required=True, type=Path)
    bridge.add_argument("--receipt", required=True, type=Path)
    bridge.add_argument("--confirm", action="store_true")
    validate = subcommands.add_parser(
        "validate-workloads",
        parents=[output],
        help="run the reviewed workload set and write one body-redacted evidence record",
    )
    validate.add_argument("--evidence", required=True, type=Path)
    return parser


def request_from_args(args: argparse.Namespace) -> IngestionRequest:
    return IngestionRequest(
        url=args.url,
        purpose=args.purpose,
        mode=args.mode,
        max_pages=args.max_pages,
        timeout_seconds=args.timeout_seconds,
    )


def _refusal(command: str, error: Exception) -> Result:
    return Result(
        command=command,
        ok=False,
        problem=Problem(
            title=f"{command} refused",
            evidence=str(error),
            impact=REFUSAL_IMPACT[command],
            fix=REFUSAL_FIX.get(
                command, f"Correct the reported condition and run web-ingest {command} again."
            ),
        ),
    )


def _execute(args: argparse.Namespace) -> Result:
    if args.command == "ingest":
        request = request_from_args(args)
        if request.mode == "static":
            outcome = IngestionController().ingest(request, stage_root=args.stage_root)
        else:
            # Admission runs before the disposable topology is allocated.
            IngestionController().preflight(request)
            outcome = stage_with_firecrawl(request, args.stage_root)
        return Result(
            command="ingest",
            ok=True,
            fields=(("stage_receipt", str(outcome.stage_receipt)), ("route", outcome.route)),
            next_command=shlex.join(
                [
                    "web-ingest",
                    "promote",
                    "--stage-root",
                    str(args.stage_root),
                    "--receipt",
                    str(outcome.stage_receipt),
                    "--confirm",
                ]
            ),
        )
    if args.command == "promote":
        receipt = StageStore(args.stage_root).promote(
            args.receipt, explicit_confirmation=args.confirm
        )
        return Result(
            command="promote",
            ok=True,
            fields=(("promotion_receipt", str(receipt)),),
        )
    if args.command == "prepare-rag":
        manifest = RagBridge(args.bridge_root).prepare(
            args.receipt, explicit_confirmation=args.confirm
        )
        return Result(
            command="prepare-rag",
            ok=True,
            fields=(("bridge_manifest", str(manifest)),),
        )
    if args.command == "validate-workloads":
        return Result(
            command="validate-workloads",
            ok=True,
            fields=(("evidence", str(validate_authorized_workloads(args.evidence))),),
        )
    raise AssertionError(f"unknown command {args.command}")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    try:
        result = _execute(args)
    except REFUSAL_ERRORS as error:
        result = _refusal(args.command, error)
    emit(result, json_output=args.json)
    return 0 if result.ok else 1
