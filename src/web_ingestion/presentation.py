"""Render command results and configure structured diagnostics for the screen surface."""

from __future__ import annotations

import json
import logging
import os
import sys
import unicodedata
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Any
    from typing import TextIO

SCHEMA_VERSION = 1
LOGGER_NAME = "web_ingestion"
logger = logging.getLogger(LOGGER_NAME)
_RECORD_ATTRIBUTES = frozenset(logging.LogRecord("", 0, "", 0, "", (), None).__dict__) | {
    "message",
    "asctime",
}


@dataclass(frozen=True)
class Problem:
    """One refusal as a person reads it: what happened, its evidence, its impact and its fix."""

    title: str
    evidence: str
    impact: str
    fix: str


@dataclass(frozen=True)
class Result:
    """One command's result, rendered as a human frame or a machine document."""

    command: str
    ok: bool
    fields: tuple[tuple[str, Any], ...] = ()
    problem: Problem | None = None
    next_command: str | None = None


def render_document(result: Result) -> str:
    """Render the machine document: schema_version, outcome, fields, then a refusal's problem."""
    document: dict[str, Any] = {"schema_version": SCHEMA_VERSION, "ok": result.ok}
    document.update(result.fields)
    if result.problem is not None:
        document["problem"] = {
            "title": result.problem.title,
            "evidence": result.problem.evidence,
            "impact": result.problem.impact,
            "fix": result.problem.fix,
        }
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def _cell_width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(char) in {"F", "W"} else 1 for char in text)


def _wrap(text: str, width: int) -> list[str]:
    """Wrap text to the display width, counting East Asian wide characters as two cells."""
    width = max(width, 1)
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if _cell_width(candidate) <= width:
            current = candidate
            continue
        if current:
            lines.append(current)
            current = ""
        while _cell_width(word) > width:
            cut = 0
            cells = 0
            for index, char in enumerate(word):
                cells += _cell_width(char)
                if cells > width:
                    break
                cut = index + 1
            # A wide character wider than the room still advances, so the loop terminates; the line
            # can exceed the requested width only when the width is below the indent plus that character.
            cut = max(cut, 1)
            lines.append(word[:cut])
            word = word[cut:]
        current = word
    if current or not lines:
        lines.append(current)
    return lines


def _row(label: str, value: str, label_width: int, width: int | None) -> list[str]:
    prefix = f"  {label}{' ' * (label_width - _cell_width(label))}  "
    if width is None:
        return [(prefix + value).rstrip()]
    room = max(width - _cell_width(prefix), 1)
    parts = _wrap(value, room)
    indent = " " * _cell_width(prefix)
    return [line.rstrip() for line in (prefix + parts[0], *(indent + part for part in parts[1:]))]


def render_frame(result: Result, *, width: int | None = None) -> str:
    """Render the human frame: the command and state, labelled fields, reasons, then next or fix."""
    lines = [f"{result.command}: {'ok' if result.ok else 'refused'}"]
    rows: list[tuple[str, str]] = [
        (label, "" if value is None else str(value)) for label, value in result.fields
    ]
    if result.problem is not None:
        rows.extend(
            (
                ("title", result.problem.title),
                ("evidence", result.problem.evidence),
                ("impact", result.problem.impact),
                ("fix", result.problem.fix),
            )
        )
    if result.next_command is not None:
        rows.append(("next", result.next_command))
    if rows:
        label_width = max(_cell_width(label) for label, _ in rows)
        for label, value in rows:
            lines.extend(_row(label, value, label_width, width))
    return "\n".join(lines) + "\n"


def _display_width(stream: TextIO) -> int:
    try:
        return os.get_terminal_size(stream.fileno()).columns
    except AttributeError, OSError, ValueError:
        pass
    columns = os.environ.get("COLUMNS", "")
    if columns.isascii() and columns.isdigit() and int(columns) > 0:
        return int(columns)
    return 80


def emit(result: Result, *, json_output: bool = False, stream: TextIO | None = None) -> None:
    """Write one result to standard output: the document for a program, the frame for a terminal."""
    target = sys.stdout if stream is None else stream
    if json_output or not target.isatty():
        target.write(render_document(result))
    else:
        target.write(render_frame(result, width=_display_width(target)))
    target.flush()


class _StderrHandler(logging.StreamHandler):
    """Resolve standard error at emit time so a redirected stream is honoured."""

    def emit(self, record: logging.LogRecord) -> None:
        self.stream = sys.stderr
        super().emit(record)


def _attributes(record: logging.LogRecord) -> dict[str, Any]:
    return {key: value for key, value in record.__dict__.items() if key not in _RECORD_ATTRIBUTES}


# The contract names the levels error, warn, info and debug; Python spells warn WARNING.
_LEVEL_NAMES = {"WARNING": "warn", "CRITICAL": "error"}


def _level_name(record: logging.LogRecord) -> str:
    return _LEVEL_NAMES.get(record.levelname, record.levelname.lower())


class _HumanFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        attributes = " ".join(f"{key}={value}" for key, value in _attributes(record).items())
        suffix = f" {attributes}" if attributes else ""
        return f"{_level_name(record)}: {record.getMessage()}{suffix}"


class _JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        document = {
            "level": _level_name(record),
            "message": record.getMessage(),
            **_attributes(record),
        }
        return json.dumps(document, ensure_ascii=False, sort_keys=True, default=str)


def _human_logs() -> bool:
    choice = os.environ.get("LOG_FORMAT")
    if choice == "human":
        return True
    if choice == "json":
        return False
    return sys.stderr.isatty()


def configure_logging(*, debug: bool = False) -> logging.Logger:
    """Configure the structured logger: human on a terminal, one JSON object per line otherwise."""
    handler = next((item for item in logger.handlers if isinstance(item, _StderrHandler)), None)
    if handler is None:
        handler = _StderrHandler()
        logger.addHandler(handler)
    handler.setFormatter(_HumanFormatter() if _human_logs() else _JsonFormatter())
    logger.setLevel(logging.DEBUG if debug else logging.INFO)
    logger.propagate = False
    return logger
