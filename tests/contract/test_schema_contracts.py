import copy
import unittest


class SchemaContractTests(unittest.TestCase):
    def stage_receipt(self):
        return {
            "candidate": "trafilatura",
            "request_id": "a" * 24,
            "purpose": "test schema validation",
            "route": "trafilatura",
            "requested_url": "https://example.com/",
            "final_url": "https://example.com/",
            "source_url": "https://example.com/",
            "content_sha256": "a" * 64,
            "status": "success",
            "content_type": "text/html",
            "fetched_at": "2026-07-14T00:00:00+00:00",
            "parser_version": "trafilatura@m2",
            "robots_decision": "allowed",
            "policy_decision": "admitted",
            "redirect_chain": ["https://example.com/"],
            "dedupe_decision": "unique",
            "budget": {"max_pages": 1, "timeout_seconds": 30},
            "quality": {"characters": 12, "title_present": False, "discovered_count": 1},
            "promotion_state": "staged",
            "staged_at": "2026-07-14T00:00:00+00:00",
        }

    def test_stage_schema_accepts_a_redacted_receipt(self):
        from web_ingestion.schema import validate_named

        self.assertEqual(validate_named(self.stage_receipt(), "stage-receipt"), [])

    def test_stage_schema_recursively_rejects_body_like_fields(self):
        from web_ingestion.schema import validate_named

        invalid = copy.deepcopy(self.stage_receipt())
        invalid["quality"]["markdown"] = "must never persist"
        errors = validate_named(invalid, "stage-receipt")
        self.assertTrue(any("forbidden recursive key" in error for error in errors), errors)

    def test_bridge_schema_requires_a_null_default_sink(self):
        from web_ingestion.schema import validate_named

        valid = {
            "bridge_state": "prepared",
            "prepared_at": "2026-07-14T00:00:00+00:00",
            "promotion_receipt": "receipt.json",
            "content_sha256": "a" * 64,
            "source_url": "https://example.com/",
            "purpose": "test schema validation",
            "sink": None,
        }
        self.assertEqual(validate_named(valid, "bridge-manifest"), [])
        valid["sink"] = "direct-rag"
        self.assertTrue(validate_named(valid, "bridge-manifest"))

    def test_validate_schemas_renders_a_schema_load_failure_as_a_refusal(self):
        import importlib.util
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout
        from pathlib import Path
        from unittest import mock

        root = Path(__file__).resolve().parents[2]
        spec = importlib.util.spec_from_file_location(
            "validate_schemas", root / "tools" / "ci" / "validate_schemas.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        stdout = io.StringIO()
        with (
            mock.patch.object(module, "load_named_schema", side_effect=ValueError("bad schema")),
            redirect_stderr(io.StringIO()),
            redirect_stdout(stdout),
        ):
            self.assertEqual(module.main(), 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("cannot validate against", document["problem"]["evidence"])


if __name__ == "__main__":
    unittest.main()
