"""A violation for each check a project gets.

Each is planted in a workspace of its own that has a package, `core`, and a service, `service`.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Violation:
    """What a check is there for."""

    command: str
    """The command that must fail on it."""
    says: str
    """What that command must say."""
    files: dict[str, str] = field(default_factory=dict)
    """The files that plant it, by path."""
    plant: tuple[str, ...] = ()
    """The commands that plant it, after the files."""


def hook(name: str, files: dict[str, str], *plant: str) -> Violation:
    """Build a violation that a hook catches."""
    return Violation(f"prek run --all-files {name}", f"hook id: {name}\n", files, plant)


def history(says: str, message: str, text: str = "a\n") -> Violation:
    """Build a commit that `just history` catches."""
    commit = f"git commit --quiet --no-verify --message '{message}'"
    return Violation("just history", says, {"a.txt": text}, ("git add --all", commit))


# Built here, so no scanner takes this file for a leak.
SECRET = f'token = "ghp_{"x7Kp2Lq9Rt4Vw8Zb3Nc6Md1Fg5Hj0SaYuEiO"}"\n'
CORE = "packages/core/src/core/a.py"
DOC = '"""A."""\n\n'
CONFLICT = "<<<<<<< before updating\na\n=======\nb\n>>>>>>> after updating\n"
BRANCHES = "".join(f"{'    ' * (depth + 1)}if value > {depth}:\n" for depth in range(6))
COMPLEX = f'''{DOC}
def a(value: int) -> int:
    """A."""
{BRANCHES}{"    " * 7}return 1
    return 0
'''

VIOLATIONS = [
    hook("check-toml", {"bad.toml": "a = \n"}),
    hook("check-yaml", {"bad.yaml": "a: [\n"}),
    hook("check-json", {"bad.json": "{\n"}),
    hook("check-merge-conflict", {"a.txt": CONFLICT}),
    hook("check-case-conflict", {"a.txt": "a\n", "A.txt": "a\n"}),
    hook("check-executables-have-shebangs", {"run": "echo\n"}, "chmod +x run"),
    hook("check-shebang-scripts-are-executable", {"run": "#!/bin/sh\necho\n"}),
    hook("check-added-large-files", {"large.txt": "large\n" * 100_000}),
    hook("betterleaks", {"a.txt": SECRET}),
    hook("rumdl", {"a.md": "# A\n### B\n"}),
    hook("typos", {"a.md": "# A\n\nTeh end.\n"}),
    hook("just-fmt", {}, r"""sh -c 'printf "a:\n  echo\n" >> justfile'"""),
    hook(
        "arbitre",
        {".github/workflows/a.yml": "on: push\njobs: {a: {runs-on: ubuntu-latest}}\n"},
    ),
    hook("uv-lock", {"packages/new/pyproject.toml": '[project]\nname = "new"\nversion = "1"\n'}),
    hook("ruff-check", {CORE: "import os\n"}),
    hook("ruff-format", {CORE: f"{DOC}A = {{  }}\n"}),
    hook("ty", {CORE: f'{DOC}A: int = "a"\n'}),
    hook("tach", {CORE: f"{DOC}import fastapi\n\nA = fastapi\n"}),
    hook("vulture", {CORE: f'{DOC}\ndef unused() -> None:\n    """A."""\n'}),
    hook("complexipy", {CORE: COMPLEX}),
    hook("hadolint", {"packages/core/Dockerfile": "FROM python:latest\nRUN cd /tmp\n"}),
    Violation("git commit --allow-empty --message 'a new thing'", "hook id: conventional-commit\n"),
    history("leaks found", "feat: a", SECRET),
    history("UnconventionalCommitsError", "a new thing"),
    history("UnmatchedCommitsError", "new: a type that cliff.toml does not have"),
    Violation(
        "just test",
        "1 failed",
        {"packages/core/tests/test_a.py": "def test_a() -> None:\n    assert 1 == 2\n"},
    ),
    Violation("just test", "Required test coverage of 95.0% not reached", {CORE: "a = 1\n" * 50}),
    Violation(
        "just test",
        "test_no_project_uses_a_service",
        plant=("uv add --quiet --package core service",),
    ),
    Violation(
        "just test",
        "CycleError",
        plant=("uv add --quiet --package core service", "uv add --quiet --package service core"),
    ),
    Violation(
        "just mutate",
        "below 80%",
        {
            "packages/core/tests/test_core.py": "import core\n\n\n"
            'def test_a() -> None:\n    core.greet("a", shout=False)\n'
        },
    ),
    Violation(
        "just build",
        "page does not exist",
        {"packages/core/docs/site/index.md": "# Core\n\n[a](missing.md)\n"},
    ),
    Violation("just audit", "jinja2", plant=("uv add --quiet --package service jinja2==3.1.2",)),
    Violation(
        "just build-docker",
        "it does not start",
        {
            "packages/service/src/service/app.py": "def main() -> None:\n"
            '    raise SystemExit("it does not start")\n'
        },
    ),
]
