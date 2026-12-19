import ast
import re
import tomllib
import unittest
from pathlib import Path

from ._ci_projection import parse_projection


def _locked_tools(root):
    """Return the tool versions that mise, the toolchain owner, declares."""
    config = (root / ".config" / "mise" / "config.toml").read_text(encoding="utf-8")
    return tomllib.loads(config)["tools"]


class CiRuntimeBootstrapTests(unittest.TestCase):
    def test_ci_runs_owner_commands_through_locked_uv(self):
        root = Path(__file__).resolve().parents[2]
        self.assertEqual(
            sorted(path.name for path in (root / "tools" / "ci").iterdir() if path.is_file()),
            [
                "check_documentation.py",
                "check_source_topology.py",
                "project.py",
                "run_tests.py",
                "validate_schemas.py",
            ],
        )
        runner = root / "tools" / "ci" / "run_tests.py"
        runner_text = runner.read_text(encoding="utf-8")
        self.assertIn("sys.executable", runner_text)
        main = next(
            node
            for node in ast.parse(runner_text).body
            if isinstance(node, ast.FunctionDef) and node.name == "main"
        )
        commands = next(
            node.value
            for node in ast.walk(main)
            if isinstance(node, ast.Assign)
            and any(
                isinstance(target, ast.Name) and target.id == "commands" for target in node.targets
            )
        )
        self.assertEqual(
            [[ast.unparse(element) for element in command.elts] for command in commands.elts],
            [
                [
                    "runtime_python",
                    "'-m'",
                    "'unittest'",
                    "'discover'",
                    "'-s'",
                    "str(ROOT / 'tests')",
                    "'-v'",
                ]
            ],
        )
        profile = tomllib.loads((root / ".ethos" / "profile.toml").read_text(encoding="utf-8"))
        python_gates = [
            gate
            for gate in profile["proof"]["gates"]
            if gate.get("command", [])[:5] == ["uv", "run", "--locked", "--offline", "python"]
        ]
        self.assertEqual(len(python_gates), 5)

        gitlab = parse_projection((root / ".gitlab-ci.yml").read_text(encoding="utf-8"))
        self.assertEqual(
            set(gitlab),
            {"workflow", "stages", "default", ".python-contracts", "python 3.14", "security"},
        )
        self.assertEqual(gitlab["stages"], ["verify"])
        self.assertEqual(gitlab["default"], {"tags": ["$WIB_CI_RUNNER_TAG"]})
        self.assertEqual(
            gitlab["workflow"],
            {
                "rules": [
                    {
                        "if": '$CI_PIPELINE_SOURCE != "push" && $CI_PIPELINE_SOURCE != "web"',
                        "when": "never",
                    },
                    {
                        "if": '$CI_COMMIT_REF_PROTECTED == "true"',
                        "variables": {"WIB_CI_RUNNER_TAG": "ci-linux-arm64-container-protected"},
                    },
                    {"variables": {"WIB_CI_RUNNER_TAG": "ci-linux-arm64-container"}},
                ]
            },
        )
        contracts = gitlab[".python-contracts"]
        self.assertEqual(set(contracts), {"stage", "variables", "script"})
        self.assertEqual(contracts["stage"], "verify")
        self.assertEqual(
            contracts["variables"],
            {
                "UV_PYTHON_DOWNLOADS": "never",
                "UV_CACHE_DIR": "/cache/uv",
                "UV_LINK_MODE": "copy",
                "UV_HTTP_RETRIES": "10",
                "UV_HTTP_TIMEOUT": "120",
                "UV_CONCURRENT_DOWNLOADS": "8",
            },
        )
        python_job = gitlab["python 3.14"]
        self.assertEqual(set(python_job), {"extends", "image", "variables"})
        self.assertEqual(python_job["extends"], ".python-contracts")
        self.assertEqual(python_job["variables"], {"PYTHON_VERSION": "3.14"})
        security = gitlab["security"]
        self.assertEqual(set(security), {"stage", "image", "variables", "script"})
        self.assertEqual(security["stage"], "verify")
        self.assertEqual(security["variables"], {"GIT_DEPTH": "0"})
        self.assertEqual(security["image"]["entrypoint"], [""])
        images = [python_job["image"], security["image"]["name"]]
        declaration = (root / ".config" / "ci" / "pipeline.cue").read_text(encoding="utf-8")
        versions = re.findall(
            r'"(\d+\.\d+)"', declaration.split("_pythonVersions:")[1].split("]")[0]
        )
        # One uv image per declared Python version, plus the one security image.
        self.assertEqual(len(images), len(versions) + 1)
        pinned = re.compile(r"ghcr\.io/\S+@sha256:[0-9a-f]{64}")
        self.assertTrue(all(pinned.fullmatch(image) for image in images))
        tools = _locked_tools(root)
        uv_images = [image for image in images if image.startswith("ghcr.io/astral-sh/uv:")]
        self.assertEqual(len(uv_images), len(versions))
        self.assertTrue(
            all(
                image.startswith(f"ghcr.io/astral-sh/uv:{tools['uv']}-python")
                and any(f"-python{version}-" in image for version in versions)
                for image in uv_images
            )
        )
        gitleaks = tools["github:gitleaks/gitleaks"]
        self.assertTrue(
            security["image"]["name"].startswith(f"ghcr.io/gitleaks/gitleaks:v{gitleaks}@sha256:")
        )

    def test_github_actions_is_an_independent_pinned_ci_plane(self):
        root = Path(__file__).resolve().parents[2]
        workflow = root / ".github" / "workflows" / "verify.yml"
        projection = parse_projection(workflow.read_text(encoding="utf-8"))
        self.assertEqual(set(projection), {"name", "on", "permissions", "concurrency", "jobs"})
        self.assertEqual(projection["name"], "Verify")
        # Every ref that ETHOS publishes starts a run: the accepted branch, the release branch and
        # each proposal; the candidate role stays local.
        self.assertEqual(
            projection["on"],
            {
                "push": {"branches": ["dev", "main", "proposal/**"]},
                "pull_request": {"branches": ["dev", "main"]},
                "workflow_dispatch": {},
            },
        )
        self.assertEqual(projection["permissions"], {"contents": "read"})
        self.assertEqual(
            projection["concurrency"],
            {
                "group": "verify-${{ github.workflow }}-${{ github.ref }}",
                "cancel-in-progress": False,
            },
        )
        jobs = projection["jobs"]
        self.assertEqual(set(jobs), {"python-contracts", "security"})
        python_contracts = jobs["python-contracts"]
        self.assertEqual(set(python_contracts), {"name", "runs-on", "strategy", "steps"})
        self.assertEqual(python_contracts["runs-on"], "ubuntu-24.04")
        self.assertEqual(
            python_contracts["strategy"],
            {"fail-fast": False, "matrix": {"python-version": ["3.14"]}},
        )
        security = jobs["security"]
        self.assertEqual(set(security), {"name", "runs-on", "steps"})
        self.assertEqual(security["runs-on"], "ubuntu-24.04")
        python_steps = python_contracts["steps"]
        security_steps = security["steps"]
        self.assertEqual(
            [set(step) for step in python_steps],
            [
                {"name", "uses"},
                {"name", "uses", "with"},
                {"name", "uses", "with"},
                *({"name", "env", "run"} for _ in range(5)),
            ],
        )
        self.assertEqual(
            [set(step) for step in security_steps],
            [
                {"name", "uses", "with"},
                {"name", "uses", "env"},
                {"name", "run"},
                {"name", "run"},
            ],
        )
        uses = [step["uses"] for step in python_steps + security_steps if "uses" in step]
        self.assertEqual(len(uses), 5)
        pinned = re.compile(r"[\w.-]+/[\w.-]+@[0-9a-f]{40}")
        self.assertTrue(all(pinned.fullmatch(action) for action in uses))
        tools = _locked_tools(root)
        self.assertEqual(
            python_steps[1]["with"], {"python-version": "${{ matrix.python-version }}"}
        )
        self.assertEqual(python_steps[2]["with"], {"enable-cache": True, "version": tools["uv"]})
        self.assertEqual(security_steps[0]["with"], {"fetch-depth": 0})
        gitleaks = tools["github:gitleaks/gitleaks"]
        self.assertEqual(
            security_steps[1]["env"],
            {"GITHUB_TOKEN": "${{ secrets.GITHUB_TOKEN }}", "GITLEAKS_VERSION": gitleaks},
        )
        self.assertEqual(
            [step["env"] for step in python_steps if "env" in step],
            [
                {
                    "UV_NO_MANAGED_PYTHON": "1",
                    "UV_CACHE_DIR": "${{ github.workspace }}/build/runtime/tool-cache/uv",
                    "PIP_DISABLE_PIP_VERSION_CHECK": "1",
                }
            ]
            * 5,
        )
        self.assertEqual(
            [step["run"] for step in python_steps + security_steps if "run" in step],
            [
                "uv run --locked --python python python --version",
                "uv run --locked --python python python tools/ci/run_tests.py",
                "uv run --locked --python python python tools/ci/validate_schemas.py",
                "uv run --locked --python python python tools/ci/check_documentation.py",
                "uv run --locked --python python python tools/ci/check_source_topology.py",
                "gitleaks version",
                "gitleaks git --no-banner --redact=100 --exit-code 1 .",
            ],
        )


if __name__ == "__main__":
    unittest.main()
