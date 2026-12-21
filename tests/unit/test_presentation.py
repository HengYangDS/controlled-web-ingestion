import io
import json
import logging
import os
import unicodedata
import unittest
from contextlib import redirect_stderr
from unittest import mock

from web_ingestion.presentation import (
    Problem,
    Result,
    _StderrHandler,
    configure_logging,
    emit,
    logger,
    render_document,
    render_frame,
)


class _Terminal(io.StringIO):
    def isatty(self) -> bool:
        return True


class _SizedTerminal(_Terminal):
    def fileno(self) -> int:
        return 1


def _width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(char) in {"F", "W"} else 1 for char in text)


class DocumentTests(unittest.TestCase):
    def test_document_opens_with_schema_version_and_ok_before_other_fields(self):
        result = Result(
            "ingest",
            True,
            fields=(("stage_receipt", "/tmp/stage/staging/r.json"), ("route", "static")),
        )
        text = render_document(result)
        self.assertTrue(text.endswith("\n"))
        self.assertIn('\n  "ok": true,\n', text)
        self.assertIn('\n  "route": "static"', text)
        document = json.loads(text)
        self.assertEqual(list(document), ["schema_version", "ok", "stage_receipt", "route"])
        self.assertEqual(document["schema_version"], 1)
        self.assertFalse(text.endswith("\n\n"))

    def test_refusal_document_carries_a_problem_of_four_fields(self):
        problem = Problem(
            "ingest refused",
            "blocked_ip:127.0.0.1",
            "No staging receipt was written.",
            "Correct the condition and run web-ingest ingest again.",
        )
        document = json.loads(render_document(Result("ingest", False, problem=problem)))
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIs(document["ok"], False)
        self.assertEqual(list(document["problem"]), ["title", "evidence", "impact", "fix"])


class FrameTests(unittest.TestCase):
    def test_frame_names_the_command_and_state_first_and_aligns_labelled_fields(self):
        result = Result(
            "ingest",
            True,
            fields=(("stage_receipt", "/tmp/stage/staging/r.json"), ("route", "static")),
            next_command="web-ingest promote --stage-root /tmp/stage",
        )
        lines = render_frame(result).splitlines()
        self.assertEqual(lines[0], "ingest: ok")
        self.assertEqual(lines[1], "  stage_receipt  /tmp/stage/staging/r.json")
        self.assertEqual(lines[2], "  route          static")
        self.assertEqual(lines[3], "  next           web-ingest promote --stage-root /tmp/stage")

    def test_refusal_frame_states_title_evidence_impact_and_fix(self):
        problem = Problem("ingest refused", "blocked_ip", "No receipt written.", "Fix it.")
        frame = render_frame(Result("ingest", False, problem=problem))
        lines = frame.splitlines()
        self.assertEqual(lines[0], "ingest: refused")
        self.assertEqual(
            [line.split()[0] for line in lines[1:]],
            ["title", "evidence", "impact", "fix"],
        )
        self.assertNotIn("\x1b", frame)

    def test_frame_wraps_to_the_given_display_width_counting_wide_characters(self):
        result = Result("note", True, fields=(("text", "ab 数据 cd"),))
        lines = render_frame(result, width=14).splitlines()
        self.assertTrue(all(_width(line) <= 14 for line in lines), lines)
        self.assertGreater(len(lines), 2)
        self.assertTrue(lines[1].startswith("  text  "))

    def test_frame_keeps_a_wide_character_wider_than_the_room_left(self):
        # Width 9 is below the eight-cell indent plus the two-cell character, so it cannot fit.
        result = Result("note", True, fields=(("text", "数据"),))
        lines = render_frame(result, width=9).splitlines()
        self.assertEqual(lines[1], "  text  数")
        self.assertEqual(lines[2], "        据")
        self.assertEqual(len(render_frame(result, width=0).splitlines()), 3)

    def test_frame_leaves_no_trailing_space_on_an_empty_field(self):
        frame = render_frame(Result("note", True, fields=(("text", ""),)))
        self.assertEqual(frame.splitlines()[1], "  text")

    def test_frame_renders_a_missing_value_as_an_empty_field(self):
        result = Result("benchmark", True, fields=(("status", "success"), ("error", None)))
        self.assertEqual(render_frame(result).splitlines()[2], "  error")
        self.assertIsNone(json.loads(render_document(result))["error"])

    def test_frame_width_prefers_the_terminal_size_over_columns(self):
        result = Result("note", True, fields=(("text", "x" * 100),))
        terminal = _SizedTerminal()
        with (
            mock.patch("os.get_terminal_size", return_value=os.terminal_size((40, 24))),
            mock.patch.dict(os.environ, {"COLUMNS": "200"}),
        ):
            emit(result, stream=terminal)
        lines = terminal.getvalue().splitlines()
        self.assertTrue(all(_width(line) <= 40 for line in lines), lines)
        self.assertEqual(len(lines), 5)

    def test_frame_width_uses_a_positive_columns_then_eighty(self):
        result = Result("note", True, fields=(("text", "x" * 100),))
        for columns, width, line_count in (
            ("30", 30, 6),
            ("", 80, 3),
            ("abc", 80, 3),
            ("0", 80, 3),
            ("\u00b2", 80, 3),
            ("\u2460", 80, 3),
        ):
            with self.subTest(columns=columns):
                terminal = _Terminal()
                with mock.patch.dict(os.environ, {"COLUMNS": columns}):
                    emit(result, stream=terminal)
                lines = terminal.getvalue().splitlines()
                self.assertTrue(all(_width(line) <= width for line in lines), lines)
                self.assertEqual(len(lines), line_count)

    def test_document_and_frame_end_with_exactly_one_newline(self):
        result = Result("ingest", True, fields=(("route", "static"),))
        for text in (render_document(result), render_frame(result)):
            self.assertTrue(text.endswith("\n"))
            self.assertFalse(text.endswith("\n\n"))

    def test_emit_writes_the_document_off_a_terminal_and_the_frame_on_one(self):
        result = Result("ingest", True, fields=(("route", "static"),))
        piped = io.StringIO()
        emit(result, stream=piped)
        self.assertEqual(json.loads(piped.getvalue())["route"], "static")
        terminal = _Terminal()
        emit(result, stream=terminal)
        self.assertEqual(terminal.getvalue().splitlines()[0], "ingest: ok")
        forced = _Terminal()
        emit(result, json_output=True, stream=forced)
        self.assertEqual(json.loads(forced.getvalue())["schema_version"], 1)


class LoggingTests(unittest.TestCase):
    def setUp(self):
        self.level = logger.level
        self.propagate = logger.propagate
        self.handlers = list(logger.handlers)

    def tearDown(self):
        for handler in list(logger.handlers):
            if handler not in self.handlers:
                logger.removeHandler(handler)
                handler.close()
        logger.setLevel(self.level)
        logger.propagate = self.propagate

    def test_logger_writes_one_json_object_per_line_off_a_terminal(self):
        stream = io.StringIO()
        with redirect_stderr(stream), mock.patch.dict(os.environ, {"LOG_FORMAT": "json"}):
            configure_logging()
            logger.error("failed", extra={"check": "demo"})
        self.assertEqual(
            json.loads(stream.getvalue()),
            {"check": "demo", "level": "error", "message": "failed"},
        )
        self.assertEqual(len(stream.getvalue().splitlines()), 1)

    def test_logger_writes_a_human_record_on_a_terminal(self):
        stream = _Terminal()
        with redirect_stderr(stream), mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LOG_FORMAT", None)
            configure_logging()
            logger.error("failed", extra={"check": "demo"})
        self.assertEqual(stream.getvalue(), "error: failed check=demo\n")

    def test_log_format_overrides_the_stream(self):
        stream = io.StringIO()
        with redirect_stderr(stream), mock.patch.dict(os.environ, {"LOG_FORMAT": "human"}):
            configure_logging()
            logger.info("note")
        self.assertEqual(stream.getvalue(), "info: note\n")

    def test_an_unknown_log_format_falls_back_to_the_stream(self):
        piped = io.StringIO()
        with redirect_stderr(piped), mock.patch.dict(os.environ, {"LOG_FORMAT": "xml"}):
            configure_logging()
            logger.info("note")
        self.assertEqual(json.loads(piped.getvalue())["message"], "note")
        terminal = _Terminal()
        with redirect_stderr(terminal), mock.patch.dict(os.environ, {"LOG_FORMAT": "xml"}):
            configure_logging()
            logger.info("note")
        self.assertEqual(terminal.getvalue(), "info: note\n")

    def test_configure_logging_adds_one_handler_and_filters_debug_by_default(self):
        stream = io.StringIO()
        with redirect_stderr(stream), mock.patch.dict(os.environ, {"LOG_FORMAT": "json"}):
            configure_logging()
            configure_logging()
            logger.debug("hidden")
            logger.info("shown")
        # pytest attaches its own capture handlers to non-propagating loggers.
        self.assertEqual(len([h for h in logger.handlers if isinstance(h, _StderrHandler)]), 1)
        self.assertEqual(
            [json.loads(line)["message"] for line in stream.getvalue().splitlines()], ["shown"]
        )

    def test_default_level_is_info_and_debug_is_enabled_by_the_caller(self):
        configure_logging()
        self.assertEqual(logger.level, logging.INFO)
        configure_logging(debug=True)
        self.assertEqual(logger.level, logging.DEBUG)

    def test_warning_records_use_the_contract_level_name(self):
        piped = io.StringIO()
        with redirect_stderr(piped), mock.patch.dict(os.environ, {"LOG_FORMAT": "json"}):
            configure_logging()
            logger.warning("careful")
        self.assertEqual(json.loads(piped.getvalue())["level"], "warn")
        terminal = _Terminal()
        with redirect_stderr(terminal), mock.patch.dict(os.environ, {"LOG_FORMAT": "human"}):
            configure_logging()
            logger.warning("careful")
        self.assertEqual(terminal.getvalue(), "warn: careful\n")

    def test_debug_records_are_emitted_when_the_caller_enables_debug(self):
        stream = io.StringIO()
        with redirect_stderr(stream), mock.patch.dict(os.environ, {"LOG_FORMAT": "json"}):
            configure_logging(debug=True)
            logger.debug("detail", extra={"step": 2})
        self.assertEqual(
            json.loads(stream.getvalue()),
            {"level": "debug", "message": "detail", "step": 2},
        )


if __name__ == "__main__":
    unittest.main()
