import unittest
from pathlib import Path

from ._ci_projection import parse_projection


class SourceTopologyTests(unittest.TestCase):
    def test_runtime_and_tool_owners_have_no_flat_compatibility_surface(self):
        root = Path(__file__).resolve().parents[2]
        self.assertFalse(any(root.glob("*.py")))
        self.assertFalse((root / "scripts").exists())
        self.assertFalse((root / "ops").exists())
        runtime_sources = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (root / "src" / "web_ingestion").rglob("*.py")
        )
        self.assertNotIn("tools.benchmark", runtime_sources)
        self.assertNotIn("run_framework_comparison", runtime_sources)

    def test_check_refuses_when_a_runtime_module_cannot_be_read(self):
        import importlib.util
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout
        from unittest import mock

        root = Path(__file__).resolve().parents[2]
        spec = importlib.util.spec_from_file_location(
            "check_source_topology", root / "tools" / "ci" / "check_source_topology.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        stdout = io.StringIO()
        with (
            mock.patch.object(Path, "read_text", side_effect=PermissionError("denied")),
            redirect_stderr(io.StringIO()),
            redirect_stdout(stdout),
        ):
            self.assertEqual(module.main(), 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("cannot read runtime module", document["problem"]["evidence"])

    def test_ci_is_a_thin_projection_over_owner_scripts(self):
        root = Path(__file__).resolve().parents[2]
        for path in (
            root / "tools" / "ci" / "run_tests.py",
            root / "tools" / "ci" / "check_documentation.py",
            root / "tools" / "ci" / "check_source_topology.py",
        ):
            with self.subTest(path=path):
                self.assertTrue(path.is_file())
        gitlab = parse_projection((root / ".gitlab-ci.yml").read_text(encoding="utf-8"))
        self.assertEqual(
            gitlab[".python-contracts"]["script"],
            [
                'uv run --locked --python "python${PYTHON_VERSION}" python tools/ci/run_tests.py',
                'uv run --locked --python "python${PYTHON_VERSION}" python '
                "tools/ci/validate_schemas.py",
                'uv run --locked --python "python${PYTHON_VERSION}" python '
                "tools/ci/check_documentation.py",
                'uv run --locked --python "python${PYTHON_VERSION}" python '
                "tools/ci/check_source_topology.py",
            ],
        )
        self.assertEqual(
            gitlab["security"]["script"],
            [
                'git config --global --add safe.directory "$CI_PROJECT_DIR"',
                "gitleaks version",
                "gitleaks git --no-banner --redact=100 --exit-code 1 .",
            ],
        )


if __name__ == "__main__":
    unittest.main()
