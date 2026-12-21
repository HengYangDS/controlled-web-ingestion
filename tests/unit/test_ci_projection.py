import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("ci_projection", ROOT / "tools" / "ci" / "project.py")
project = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(project)
REAL_RENDER = project.render
REAL_CUE_EXECUTABLE = project.cue_executable


class CiProjectionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for relative in project.PROJECTIONS.values():
            (self.root / relative).parent.mkdir(parents=True, exist_ok=True)
        patches = (
            mock.patch.object(project, "ROOT", self.root),
            mock.patch.object(project, "cue_executable", return_value="cue"),
            mock.patch.object(
                project, "render", side_effect=lambda _cue, name: f"{name}\n".encode()
            ),
        )
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def test_write_renders_every_projection_from_the_model(self):
        written = io.StringIO()
        with redirect_stdout(written):
            self.assertEqual(project.main(["--write"]), 0)
        for name, relative in project.PROJECTIONS.items():
            self.assertEqual((self.root / relative).read_bytes(), f"{name}\n".encode())
        checked = io.StringIO()
        with redirect_stdout(checked):
            self.assertEqual(project.main(["--check"]), 0)
        self.assertEqual(
            json.loads(written.getvalue()),
            {"schema_version": 1, "ok": True, "mode": "write"},
        )
        self.assertEqual(
            json.loads(checked.getvalue()),
            {"schema_version": 1, "ok": True, "mode": "check"},
        )

    def test_check_names_each_projection_that_differs_from_the_model(self):
        with redirect_stdout(io.StringIO()):
            project.main(["--write"])
        (self.root / ".gitlab-ci.yml").write_text("edited by hand\n", encoding="utf-8")
        stderr = io.StringIO()
        stdout = io.StringIO()
        with redirect_stderr(stderr), redirect_stdout(stdout):
            self.assertEqual(project.main(["--check"]), 1)
        self.assertIn(".gitlab-ci.yml differs from .config/ci/pipeline.cue", stderr.getvalue())
        self.assertNotIn("verify.yml", stderr.getvalue())
        document = json.loads(stdout.getvalue())
        self.assertIs(document["ok"], False)
        self.assertIn(".gitlab-ci.yml", document["problem"]["evidence"])

    def test_a_failing_cue_export_is_rendered_as_a_refusal(self):
        import subprocess

        error = subprocess.CalledProcessError(1, ["cue", "export"], stderr=b"conflict\n")
        stdout = io.StringIO()
        with (
            mock.patch.object(project, "render", REAL_RENDER),
            mock.patch.object(project.subprocess, "run", side_effect=error),
            redirect_stdout(stdout),
        ):
            self.assertEqual(project.main(["--check"]), 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("conflict", document["problem"]["evidence"])
        self.assertIn("not confirmed", document["problem"]["impact"])

    def test_an_unreadable_mise_config_is_rendered_as_a_refusal(self):
        config = self.root / ".config" / "mise" / "config.toml"
        config.parent.mkdir(parents=True, exist_ok=True)
        for text in ("[tools\ncue = ", "[tools]\nnode = '22'\n"):
            with self.subTest(text=text):
                config.write_text(text, encoding="utf-8")
                stdout = io.StringIO()
                with (
                    mock.patch.object(project, "cue_executable", REAL_CUE_EXECUTABLE),
                    redirect_stdout(stdout),
                ):
                    self.assertEqual(project.main(["--check"]), 1)
                document = json.loads(stdout.getvalue())
                self.assertEqual(list(document), ["schema_version", "ok", "problem"])
                self.assertIn("locked cue version", document["problem"]["evidence"])


if __name__ == "__main__":
    unittest.main()
