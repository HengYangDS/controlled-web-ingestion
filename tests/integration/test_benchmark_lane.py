import hashlib
import os
import unittest
from datetime import UTC, datetime
from unittest.mock import patch

from tools.benchmark.run_framework_comparison import REQUIRED_FIELDS, validate_record


def valid_record():
    return {
        "candidate": "synthetic",
        "case": "static",
        "requested_url": "https://example.com/",
        "final_url": "https://example.com/",
        "started_at": datetime.now(UTC).isoformat(),
        "ended_at": datetime.now(UTC).isoformat(),
        "status": "success",
        "content_sha256": hashlib.sha256(b"fixture").hexdigest(),
        "title": "Example Domain",
        "source_url": "https://example.com/",
        "discovered_count": 0,
        "error": None,
        "resources": {"elapsed_ms": 1},
        "artifacts": [],
    }


class RecordContractTests(unittest.TestCase):
    def test_required_fields_are_exposed(self):
        self.assertEqual(
            REQUIRED_FIELDS,
            {
                "candidate",
                "case",
                "requested_url",
                "final_url",
                "started_at",
                "ended_at",
                "status",
                "content_sha256",
                "title",
                "source_url",
                "discovered_count",
                "error",
                "resources",
                "artifacts",
            },
        )

    def test_accepts_body_redacted_complete_record(self):
        self.assertEqual(validate_record(valid_record()), [])

    def test_rejects_raw_body_and_bad_digest(self):
        record = valid_record()
        record["body"] = "must never be persisted"
        record["content_sha256"] = "not-a-digest"
        errors = validate_record(record)
        self.assertTrue(any("forbidden field body" in error for error in errors))
        self.assertTrue(any("content_sha256" in error for error in errors))

    def test_rejects_missing_field(self):
        record = valid_record()
        del record["resources"]
        self.assertIn("missing required field resources", validate_record(record))


if __name__ == "__main__":
    unittest.main()


class NormalizationTests(unittest.TestCase):
    def test_normalizes_content_without_persisting_it(self):
        from tools.benchmark.run_framework_comparison import normalized_record

        record = normalized_record(
            candidate="fixture",
            case="static",
            requested_url="https://example.com/",
            final_url="https://example.com/",
            content="secret page body must not be written",
            title="Example Domain",
            discovered_count=1,
            started_at="2026-07-13T00:00:00+00:00",
            ended_at="2026-07-13T00:00:01+00:00",
            resources={"elapsed_ms": 1000},
        )

        self.assertEqual(
            record["content_sha256"],
            hashlib.sha256(b"secret page body must not be written").hexdigest(),
        )
        self.assertNotIn("content", record)
        self.assertNotIn("body", record)
        self.assertEqual(validate_record(record), [])

    def test_normalizes_unsupported_case_to_empty_digest(self):
        from tools.benchmark.run_framework_comparison import normalized_record

        record = normalized_record(
            candidate="fixture",
            case="crawl",
            requested_url="https://example.com/",
            final_url="https://example.com/",
            content=None,
            title=None,
            discovered_count=0,
            started_at="2026-07-13T00:00:00+00:00",
            ended_at="2026-07-13T00:00:00+00:00",
            resources={"elapsed_ms": 0},
            status="unsupported",
            error="recursive crawl is outside this reader baseline",
        )

        self.assertEqual(record["content_sha256"], hashlib.sha256(b"").hexdigest())
        self.assertEqual(record["status"], "unsupported")
        self.assertEqual(validate_record(record), [])


class CrawlBudgetTests(unittest.TestCase):
    def test_schedules_only_same_origin_unique_links_within_page_budget(self):
        from tools.benchmark.run_framework_comparison import bounded_same_origin_links

        links = bounded_same_origin_links(
            base_url="https://quotes.toscrape.com/",
            hrefs=[
                "/page/2/",
                "/page/2/#fragment",
                "https://example.com/",
                "/page/3/",
                "/page/4/",
            ],
            already_requested={"https://quotes.toscrape.com/"},
            remaining=2,
        )

        self.assertEqual(
            links,
            [
                "https://quotes.toscrape.com/page/2/",
                "https://quotes.toscrape.com/page/3/",
            ],
        )


class CrawleeConfigurationTests(unittest.TestCase):
    def test_uses_explicit_single_request_concurrency_settings(self):
        from tools.benchmark.run_framework_comparison import (
            crawlee_concurrency_settings,
        )

        settings = crawlee_concurrency_settings()
        self.assertEqual(settings.min_concurrency, 1)
        self.assertEqual(settings.max_concurrency, 1)
        self.assertEqual(settings.desired_concurrency, 1)


class RuntimeBoundTests(unittest.TestCase):
    def test_times_out_a_slow_async_operation(self):
        import asyncio

        from tools.benchmark.run_framework_comparison import run_with_timeout

        async def slow() -> str:
            await asyncio.sleep(0.05)
            return "late"

        with self.assertRaises(asyncio.TimeoutError):
            asyncio.run(run_with_timeout(slow(), timeout_seconds=0.001))


class FirecrawlAdapterTests(unittest.TestCase):
    def test_without_an_endpoint_runs_one_disposable_runtime(self):
        from contextlib import contextmanager

        from tools.benchmark.run_framework_comparison import run_firecrawl
        from web_ingestion.adapters.firecrawl import FirecrawlResult

        endpoints = []

        @contextmanager
        def runtime():
            yield "http://127.0.0.1:13002"

        class StubClient:
            def __init__(self, endpoint: str):
                endpoints.append(endpoint)

            def scrape(self, url: str):
                return FirecrawlResult("# fixture", "Fixture", url, 1)

        with (
            patch("web_ingestion.runtime.firecrawl_runtime", runtime),
            patch("web_ingestion.adapters.firecrawl.FirecrawlClient", StubClient),
            patch(
                "web_ingestion.policy.socket.getaddrinfo",
                return_value=[(None, None, None, None, ("93.184.216.34", 0))],
            ),
            patch.dict(os.environ, {}, clear=True),
        ):
            run_firecrawl({"name": "static", "url": "https://example.com/", "max_pages": 1})
        self.assertEqual(endpoints, ["http://127.0.0.1:13002"])

    def test_maps_crawl_case_to_the_client_page_budget(self):
        from tools.benchmark.run_framework_comparison import run_firecrawl
        from web_ingestion.adapters.firecrawl import FirecrawlResult

        class StubClient:
            def __init__(self, endpoint: str):
                self.endpoint = endpoint

            def crawl(self, url: str, *, max_pages: int):
                self.url = url
                self.max_pages = max_pages
                return FirecrawlResult("# fixture", "Fixture", url, max_pages)

        # Pin DNS only at the policy resolver boundary so this fixture is
        # deterministic; production keeps its fail-closed public-IP check.
        with (
            patch("web_ingestion.adapters.firecrawl.FirecrawlClient", StubClient),
            patch(
                "web_ingestion.policy.socket.getaddrinfo",
                return_value=[(None, None, None, None, ("93.184.216.34", 0))],
            ),
            patch.dict(os.environ, {"FIRECRAWL_ENDPOINT": "http://127.0.0.1:13002"}),
        ):
            content, title, final_url, count = run_firecrawl(
                {"name": "crawl", "url": "https://example.com/", "max_pages": 3}
            )

        self.assertEqual(content, "# fixture")
        self.assertEqual(title, "Fixture")
        self.assertEqual(final_url, "https://example.com/")
        self.assertEqual(count, 3)


class BenchmarkOutputTests(unittest.TestCase):
    def test_main_emits_one_document_and_records_a_candidate_error_as_evidence(self):
        import io
        import json
        import tempfile
        from contextlib import redirect_stdout
        from pathlib import Path

        from tools.benchmark import run_framework_comparison

        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        output = Path(directory.name) / "record.json"
        printed = io.StringIO()
        with (
            patch.object(
                run_framework_comparison,
                "load_case",
                return_value={"url": "https://example.com/", "max_pages": 1},
            ),
            patch.object(
                run_framework_comparison,
                "execute",
                return_value=(None, None, "https://example.com/", 0, "reader failed", "error"),
            ),
            redirect_stdout(printed),
        ):
            code = run_framework_comparison.main(
                [
                    "--candidate",
                    "jina-reader",
                    "--case",
                    "static",
                    "--output",
                    str(output),
                ]
            )
        self.assertEqual(code, 0)
        self.assertEqual(
            json.loads(printed.getvalue()),
            {
                "schema_version": 1,
                "ok": True,
                "candidate": "jina-reader",
                "case": "static",
                "status": "error",
                "discovered_count": 0,
                "error": "reader failed",
            },
        )
        self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["status"], "error")

    def test_main_refuses_when_the_case_cannot_be_loaded(self):
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout
        from pathlib import Path

        from tools.benchmark import run_framework_comparison

        stdout = io.StringIO()
        stderr = io.StringIO()
        with (
            patch.object(run_framework_comparison, "load_case", side_effect=OSError("no cases")),
            patch.dict(os.environ, {"LOG_FORMAT": "json"}),
            redirect_stderr(stderr),
            redirect_stdout(stdout),
        ):
            code = run_framework_comparison.main(
                ["--candidate", "jina-reader", "--case", "static", "--output", "/tmp/record.json"]
            )
        self.assertEqual(code, 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("no cases", document["problem"]["evidence"])
        self.assertEqual(
            json.loads(stderr.getvalue()),
            {
                "level": "error",
                "message": "cannot load benchmark case: no cases",
                "tool": "benchmark",
            },
        )

    def test_main_refuses_when_the_record_cannot_be_written(self):
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout

        from tools.benchmark import run_framework_comparison

        stdout = io.StringIO()
        with (
            patch.object(
                run_framework_comparison,
                "load_case",
                return_value={"url": "https://example.com/", "max_pages": 1},
            ),
            patch.object(
                run_framework_comparison,
                "execute",
                return_value=("body", "Title", "https://example.com/", 1, None, "success"),
            ),
            patch.object(
                run_framework_comparison, "write_record", side_effect=OSError("disk full")
            ),
            redirect_stderr(io.StringIO()),
            redirect_stdout(stdout),
        ):
            code = run_framework_comparison.main(
                ["--candidate", "jina-reader", "--case", "static", "--output", "/tmp/record.json"]
            )
        self.assertEqual(code, 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("disk full", document["problem"]["evidence"])
