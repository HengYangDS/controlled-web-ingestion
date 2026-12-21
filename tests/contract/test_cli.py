import unittest


class CliContractTests(unittest.TestCase):
    def test_ingest_parser_requires_explicit_operational_arguments(self):
        from web_ingestion.cli import build_parser

        parser = build_parser()
        with self.assertRaises(SystemExit):
            parser.parse_args(["ingest", "--url", "https://example.com/"])

        args = parser.parse_args(
            [
                "ingest",
                "--url",
                "https://example.com/",
                "--purpose",
                "fixture",
                "--mode",
                "static",
                "--max-pages",
                "1",
                "--timeout-seconds",
                "30",
                "--stage-root",
                "/tmp/stage",
            ]
        )
        self.assertEqual(args.mode, "static")
        self.assertEqual(args.max_pages, 1)

    def test_validate_workloads_requires_an_explicit_evidence_path(self):
        from web_ingestion.cli import build_parser

        parser = build_parser()
        with self.assertRaises(SystemExit):
            parser.parse_args(["validate-workloads"])
        args = parser.parse_args(["validate-workloads", "--evidence", "/tmp/evidence.json"])
        self.assertEqual(str(args.evidence), "/tmp/evidence.json")


BROWSER_ARGS = [
    "ingest",
    "--url",
    "https://example.com/",
    "--purpose",
    "fixture",
    "--mode",
    "browser",
    "--max-pages",
    "1",
    "--timeout-seconds",
    "30",
    "--stage-root",
    "/tmp/stage",
]


class BrowserRouteTests(unittest.TestCase):
    def test_browser_request_is_staged_through_the_disposable_runtime(self):
        import io
        import json
        from contextlib import redirect_stdout
        from pathlib import Path
        from unittest.mock import patch

        from web_ingestion.cli import main
        from web_ingestion.contracts import IngestionOutcome

        outcome = IngestionOutcome("request", "firecrawl", Path("/tmp/stage/staging/r.json"), "")
        with (
            patch("web_ingestion.cli.IngestionController.preflight") as preflight,
            patch("web_ingestion.cli.stage_with_firecrawl", return_value=outcome) as runtime,
            redirect_stdout(io.StringIO()) as printed,
        ):
            self.assertEqual(main(BROWSER_ARGS), 0)

        preflight.assert_called_once()
        request, stage_root = runtime.call_args.args
        self.assertEqual((request.mode, stage_root), ("browser", Path("/tmp/stage")))
        document = json.loads(printed.getvalue())
        self.assertEqual(list(document)[:2], ["schema_version", "ok"])
        self.assertEqual(document["route"], "firecrawl")
        self.assertIs(document["ok"], True)

    def test_browser_request_is_admitted_before_the_runtime_can_start(self):
        import io
        import json
        from contextlib import redirect_stdout
        from unittest.mock import patch

        from web_ingestion import IngestionError
        from web_ingestion.cli import main

        private = [*BROWSER_ARGS]
        private[2] = "http://127.0.0.1/"
        printed = io.StringIO()
        with (
            patch(
                "web_ingestion.cli.IngestionController.preflight",
                side_effect=IngestionError("blocked_ip:127.0.0.1"),
            ),
            patch("web_ingestion.cli.stage_with_firecrawl") as runtime,
            redirect_stdout(printed),
        ):
            self.assertEqual(main(private), 1)
        runtime.assert_not_called()
        document = json.loads(printed.getvalue())
        self.assertIs(document["ok"], False)
        self.assertIn("blocked_ip", document["problem"]["evidence"])

    def test_runtime_and_schema_failures_are_rendered_as_refusals(self):
        import io
        import json
        from contextlib import redirect_stdout
        from unittest.mock import patch

        from web_ingestion.cli import main
        from web_ingestion.runtime import RuntimeFailure
        from web_ingestion.schema import SchemaValidationError

        for error in (
            RuntimeFailure("docker_image_inspect_failed: daemon not running"),
            SchemaValidationError("promotion-receipt validation failed"),
            TimeoutError("timed out"),
        ):
            with self.subTest(error=type(error).__name__):
                printed = io.StringIO()
                with (
                    patch("web_ingestion.cli.validate_authorized_workloads", side_effect=error),
                    redirect_stdout(printed),
                ):
                    self.assertEqual(main(["validate-workloads", "--evidence", "/tmp/e.json"]), 1)
                document = json.loads(printed.getvalue())
                self.assertEqual(list(document), ["schema_version", "ok", "problem"])
                self.assertIn(str(error), document["problem"]["evidence"])

    def test_json_flag_writes_the_document_on_a_terminal(self):
        import io
        import json
        from contextlib import redirect_stdout
        from pathlib import Path
        from unittest.mock import patch

        from web_ingestion.cli import main

        class Terminal(io.StringIO):
            def isatty(self) -> bool:
                return True

        printed = Terminal()
        with (
            patch(
                "web_ingestion.cli.validate_authorized_workloads", return_value=Path("/tmp/e.json")
            ),
            redirect_stdout(printed),
        ):
            self.assertEqual(main(["validate-workloads", "--evidence", "/tmp/e.json", "--json"]), 0)
        self.assertEqual(
            json.loads(printed.getvalue()),
            {"schema_version": 1, "ok": True, "evidence": "/tmp/e.json"},
        )

    def test_frame_quotes_a_next_command_whose_path_holds_a_space(self):
        import io
        from contextlib import redirect_stdout
        from pathlib import Path
        from unittest.mock import patch

        from web_ingestion.cli import main
        from web_ingestion.contracts import IngestionOutcome

        class Terminal(io.StringIO):
            def isatty(self) -> bool:
                return True

        outcome = IngestionOutcome("request", "static", Path("/tmp/my stage/staging/r.json"), "")
        printed = Terminal()
        with (
            patch("web_ingestion.cli.IngestionController") as controller,
            patch.dict("os.environ", {"COLUMNS": "200"}),
            redirect_stdout(printed),
        ):
            controller.return_value.ingest.return_value = outcome
            self.assertEqual(main([*STATIC_ARGS, "--stage-root", "/tmp/my stage"]), 0)
        self.assertIn(
            "next           web-ingest promote --stage-root '/tmp/my stage' "
            "--receipt '/tmp/my stage/staging/r.json' --confirm",
            printed.getvalue(),
        )

    def test_an_invalid_url_port_is_rendered_as_a_refusal(self):
        import io
        import json
        from contextlib import redirect_stdout

        from web_ingestion.cli import main

        args = [*STATIC_ARGS, "--stage-root", "/tmp/stage"]
        args[2] = "https://example.com:abc/"
        printed = io.StringIO()
        with redirect_stdout(printed):
            self.assertEqual(main(args), 1)
        document = json.loads(printed.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("Port", document["problem"]["evidence"])

    def test_a_malformed_firecrawl_payload_is_rendered_as_a_refusal(self):
        import io
        import json
        from contextlib import redirect_stdout
        from unittest.mock import patch

        from web_ingestion.cli import main

        error = json.JSONDecodeError("Expecting value", "<payload>", 0)
        printed = io.StringIO()
        with (
            patch("web_ingestion.cli.IngestionController.preflight"),
            patch("web_ingestion.cli.stage_with_firecrawl", side_effect=error),
            redirect_stdout(printed),
        ):
            self.assertEqual(main(BROWSER_ARGS), 1)
        document = json.loads(printed.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("Expecting value", document["problem"]["evidence"])

    def test_a_runtime_command_timeout_is_rendered_as_a_refusal(self):
        import io
        import json
        import subprocess
        from contextlib import redirect_stdout
        from unittest.mock import patch

        from web_ingestion.cli import REFUSAL_IMPACT, main

        error = subprocess.TimeoutExpired(["docker", "compose", "up"], 240)
        printed = io.StringIO()
        with (
            patch("web_ingestion.cli.IngestionController.preflight"),
            patch("web_ingestion.cli.stage_with_firecrawl", side_effect=error),
            redirect_stdout(printed),
        ):
            self.assertEqual(main(BROWSER_ARGS), 1)
        document = json.loads(printed.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("timed out", document["problem"]["evidence"])
        self.assertEqual(document["problem"]["impact"], REFUSAL_IMPACT["ingest"])


STATIC_ARGS = [
    "ingest",
    "--url",
    "https://example.com/",
    "--purpose",
    "fixture",
    "--mode",
    "static",
    "--max-pages",
    "1",
    "--timeout-seconds",
    "30",
]


if __name__ == "__main__":
    unittest.main()
