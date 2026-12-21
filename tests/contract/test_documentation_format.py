import importlib.util
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "check_documentation", ROOT / "tools" / "ci" / "check_documentation.py"
)
assert SPEC and SPEC.loader
CHECK_DOCUMENTATION = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_DOCUMENTATION)
# ETHOS leaves a path carrying linguist-vendored as received, so these roots are the records
# whose captured bytes and names no formatter may rewrite. The archive is ETHOS's own.
VENDORED_ROOTS = ("evidence/", "docs/evidence/chronicle/", "docs/history/", "docs/plans/")


def unvendored(paths):
    """Return the paths whose Git attributes do not set linguist-vendored."""
    fields = subprocess.run(
        ["git", "check-attr", "-z", "--stdin", "linguist-vendored"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        input=b"".join(path.encode() + b"\0" for path in paths),
    ).stdout.split(b"\0")
    return [
        fields[index].decode()
        for index in range(0, len(fields) - 1, 3)
        if fields[index + 2] != b"set"
    ]


class DocumentationFormatTests(unittest.TestCase):
    def test_record_roots_keep_their_bytes_as_received(self):
        for root in VENDORED_ROOTS:
            listed = subprocess.run(
                ["git", "ls-files", "-z", "--", root], cwd=ROOT, check=True, capture_output=True
            ).stdout.decode()
            records = [path for path in listed.split("\0") if path]
            self.assertTrue(records, root)
            self.assertEqual(unvendored(records), [], root)

    def test_tracked_text_layout_passes_repository_policy(self):
        failures = [
            failure
            for path in CHECK_DOCUMENTATION.tracked_text_paths()
            for failure in CHECK_DOCUMENTATION.text_layout_failures(path)
        ]
        self.assertEqual(failures, [])

    def test_blank_line_policy_rejects_decorative_and_excessive_gaps(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.txt"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text("first\n\n\n\nsecond\n", encoding="utf-8")
        failures = CHECK_DOCUMENTATION.text_layout_failures(scratch)
        self.assertIn(
            "three or more consecutive blank lines: build/runtime/work/format-policy-fixture.txt:2",
            failures,
        )

    def test_non_python_text_policy_rejects_double_blank_lines(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.md"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text("first\n\n\nsecond\n", encoding="utf-8")
        failures = CHECK_DOCUMENTATION.text_layout_failures(scratch)
        self.assertIn(
            "multiple consecutive blank lines outside Python: "
            "build/runtime/work/format-policy-fixture.md:2",
            failures,
        )

    def test_python_policy_permits_pep8_module_spacing(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.py"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text(
            "def first():\n    return 1\n\n\ndef second():\n    return 2\n",
            encoding="utf-8",
        )
        self.assertEqual(CHECK_DOCUMENTATION.text_layout_failures(scratch), [])

    def test_python_policy_rejects_single_blank_line_between_module_definitions(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.py"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text(
            "def first():\n    return 1\n\ndef second():\n    return 2\n",
            encoding="utf-8",
        )
        failures = CHECK_DOCUMENTATION.text_layout_failures(scratch)
        self.assertIn(
            "Python module-level definitions require two blank lines: "
            "build/runtime/work/format-policy-fixture.py:4",
            failures,
        )

    def test_python_policy_permits_a_standalone_main_guard_between_definitions(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.py"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text(
            "class First:\n    pass\n\n\n"
            'if __name__ == "__main__":\n    unittest.main()\n\n'
            "class Second:\n    pass\n",
            encoding="utf-8",
        )
        self.assertEqual(CHECK_DOCUMENTATION.text_layout_failures(scratch), [])

    def test_main_refuses_when_tracked_paths_cannot_be_listed(self):
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout
        from unittest import mock

        stdout = io.StringIO()
        error = subprocess.CalledProcessError(128, ["git", "ls-files"])
        with (
            mock.patch.object(CHECK_DOCUMENTATION, "tracked_text_paths", side_effect=error),
            redirect_stderr(io.StringIO()),
            redirect_stdout(stdout),
        ):
            self.assertEqual(CHECK_DOCUMENTATION.main(), 1)
        document = json.loads(stdout.getvalue())
        self.assertEqual(list(document), ["schema_version", "ok", "problem"])
        self.assertIn("could not be inspected", document["problem"]["evidence"])

    def test_json_policy_rejects_decorative_blank_lines(self):
        scratch = ROOT / "build" / "runtime" / "work" / "format-policy-fixture.json"
        scratch.parent.mkdir(parents=True, exist_ok=True)
        self.addCleanup(scratch.unlink, missing_ok=True)
        scratch.write_text('{\n\n  "key": "value"\n}\n', encoding="utf-8")
        failures = CHECK_DOCUMENTATION.text_layout_failures(scratch)
        self.assertIn(
            "decorative blank line in machine-readable file: "
            "build/runtime/work/format-policy-fixture.json:2",
            failures,
        )


if __name__ == "__main__":
    unittest.main()
