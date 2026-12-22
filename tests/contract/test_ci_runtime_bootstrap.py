import ast
import re
import tomllib
import unittest
from pathlib import Path

from ._ci_projection import parse_projection

PROOF_COMMAND = (
    "mise exec --locked -- ethos prove --host --execute --full --json > "
    "build/evidence/ci/verification.json"
)
PINNED_ACTION = re.compile(r"[\w.-]+/[\w.-]+@[0-9a-f]{40}")
PINNED_IMAGE = re.compile(r"ghcr\.io/[\w.-]+/[\w.-]+:[\w.-]+@sha256:[0-9a-f]{64}")


def _verification_parameters(root):
    """Return the parameters that ETHOS compiles into the Forge pipelines."""
    text = (root / ".config" / "ci" / "verification.toml").read_text(encoding="utf-8")
    return tomllib.loads(text)


class CiRuntimeBootstrapTests(unittest.TestCase):
    def test_owner_checks_and_profile_gates_are_declared(self):
        root = Path(__file__).resolve().parents[2]
        self.assertEqual(
            sorted(path.name for path in (root / "tools" / "ci").iterdir() if path.is_file()),
            [
                "check_documentation.py",
                "check_source_topology.py",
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
        gates = {gate["id"]: gate for gate in profile["proof"]["gates"]}
        self.assertEqual(
            {
                gate_id: gate["command"]
                for gate_id, gate in gates.items()
                if gate.get("command", [])[:5] == ["uv", "run", "--locked", "--offline", "python"]
            },
            {
                "controlled-web-ingestion-tests": [
                    "uv",
                    "run",
                    "--locked",
                    "--offline",
                    "python",
                    "tools/ci/run_tests.py",
                ],
                "controlled-web-ingestion-static": [
                    "uv",
                    "run",
                    "--locked",
                    "--offline",
                    "python",
                    "tools/ci/check_source_topology.py",
                ],
                "controlled-web-ingestion-schemas": [
                    "uv",
                    "run",
                    "--locked",
                    "--offline",
                    "python",
                    "tools/ci/validate_schemas.py",
                ],
                "controlled-web-ingestion-docs": [
                    "uv",
                    "run",
                    "--locked",
                    "--offline",
                    "python",
                    "tools/ci/check_documentation.py",
                ],
            },
        )
        self.assertEqual(
            gates["controlled-web-ingestion-ci-projection"]["command"],
            ["ethos", "lane", "project", "--check", "--root", "."],
        )

    def test_github_is_the_sole_declared_delivery_plane(self):
        root = Path(__file__).resolve().parents[2]
        parameters = _verification_parameters(root)
        policy = tomllib.loads(
            (root / ".config" / "checks" / "ci-projection" / "policy.toml").read_text(
                encoding="utf-8"
            )
        )
        runners = tomllib.loads(
            (root / ".config" / "ci" / "runners.toml").read_text(encoding="utf-8")
        )
        self.assertEqual(
            set(parameters),
            {
                "name",
                "accepted_branch",
                "release_branch",
                "timeout_minutes",
                "supply",
                "github",
            },
        )
        self.assertEqual(set(parameters["supply"]["checks"]), {"github"})
        self.assertEqual(
            [projection["provider"] for projection in policy["projection"]], ["github"]
        )
        self.assertEqual([runner["forge"] for runner in runners["runner"]], ["github"])
        release = tomllib.loads((root / ".ethos" / "release.toml").read_text(encoding="utf-8"))
        self.assertEqual([peer["id"] for peer in release["publication"]["peers"]], ["github"])
        self.assertFalse((root / ".gitlab-ci.yml").exists())

    def test_github_workflow_is_the_verification_model_for_the_github_runner(self):
        root = Path(__file__).resolve().parents[2]
        parameters = _verification_parameters(root)
        workflow = parse_projection(
            (root / ".github" / "workflows" / "verify.yml").read_text(encoding="utf-8")
        )

        self.assertEqual(set(workflow), {"name", "on", "permissions", "jobs"})
        self.assertEqual(workflow["name"], parameters["name"])
        self.assertEqual(
            workflow["on"],
            {
                "push": {
                    "branches": [
                        parameters["accepted_branch"],
                        parameters["release_branch"],
                        "proposal/**",
                    ],
                    "tags": ["v*"],
                },
                "pull_request": {
                    "branches": [parameters["accepted_branch"], parameters["release_branch"]]
                },
                "workflow_dispatch": {},
            },
        )
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(set(workflow["jobs"]), {"verify"})
        verify = workflow["jobs"]["verify"]
        self.assertEqual(set(verify), {"runs-on", "timeout-minutes", "strategy", "steps"})
        self.assertEqual(verify["runs-on"], "${{ matrix.os }}")
        self.assertEqual(verify["timeout-minutes"], parameters["timeout_minutes"])
        self.assertEqual(
            verify["strategy"],
            {"fail-fast": False, "matrix": {"os": parameters["github"]["runners"]}},
        )
        steps = verify["steps"]
        self.assertEqual(
            [set(step) for step in steps],
            [
                {"uses", "with"},
                {"uses", "with"},
                {"name", "run"},
                {"name", "run"},
                {"name", "shell", "run"},
                {"name", "run", "shell"},
                {"uses", "if", "with"},
            ],
        )
        uses = [step["uses"] for step in steps if "uses" in step]
        self.assertEqual(len(uses), 3)
        self.assertTrue(all(PINNED_ACTION.fullmatch(action) for action in uses))
        self.assertEqual(
            steps[0]["with"],
            {
                "fetch-depth": 0,
                "ref": "${{ github.event.pull_request.head.sha || github.sha }}",
            },
        )
        self.assertEqual(
            steps[1]["with"],
            {
                "version": parameters["supply"]["mise_version"],
                "install": False,
                "cache": False,
            },
        )
        self.assertEqual(
            [step["run"] for step in steps if "run" in step],
            [
                "mise install --locked --jobs=1",
                *parameters["supply"]["checks"]["github"],
                "mkdir -p build/evidence/ci",
                PROOF_COMMAND,
            ],
        )
        self.assertEqual(
            steps[-1]["if"],
            "${{ !cancelled() && hashFiles('build/evidence/ci/verification.json') != '' }}",
        )
        self.assertEqual(
            steps[-1]["with"],
            {
                "name": "verification-${{ matrix.os }}",
                "path": "build/evidence/ci/verification.json",
                "if-no-files-found": "error",
                "retention-days": 14,
            },
        )


if __name__ == "__main__":
    unittest.main()
