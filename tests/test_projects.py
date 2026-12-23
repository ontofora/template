"""Rendered projects at work, each from a fresh clone, as CI and another person get it.

A new project passes its own checks, and each check fails on what it is there for.
"""

import re
import shlex
import tomllib
lazy from pathlib import Path

import pytest
from filelock import FileLock
from project import EXAMPLES, add, commit, copy_template, run, start, tool
from violations import VIOLATIONS, Violation


def just(project: Path, recipe: str) -> None:
    """Run a recipe as CI does."""
    run(project, "env", "CI=1", "MISE_LOCKED=1", "mise", "exec", "--", "just", recipe)


def ready(project: Path) -> Path:
    """Install what a new project needs, which writes its lock files, and commit those."""
    run(project, "mise", "install")
    tool(project, "just", "setup")
    commit(project, "chore: lock")
    return project


def clone(project: Path, into: Path) -> Path:
    """Clone a project, and set it up."""
    run(into, "git", "clone", "--quiet", str(project), "project")
    copy = into / "project"
    just(copy, "setup")
    return copy


@pytest.fixture(scope="session")
def workspace(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A workspace with a package and a service, which the test processes share."""
    shared = tmp_path_factory.getbasetemp().parent / "shared"
    with FileLock(f"{shared}.lock"):
        root, done = shared / "demo-ws", shared / "done"
        if not done.exists():
            template = copy_template(shared / "template")
            start(template, root, *EXAMPLES[root.name])
            add(template, root, "py-pkg", "core")
            add(template, root, "py-api", "service")
            ready(root)
            done.touch()
    return root


def passes(project: Path, into: Path) -> None:
    """Run what CI runs, which leaves nothing behind."""
    copy = clone(project, into)
    for recipe in ("ci", "mutate", "audit"):
        just(copy, recipe)
    assert run(copy, "git", "status", "--porcelain")[1] == ""


@pytest.mark.parametrize(
    ("name", "layers"),
    [
        ("demo-pkg", EXAMPLES["demo-pkg"]),
        ("demo-api", EXAMPLES["demo-api"]),
        ("demo-empty", ("ws-uv",)),
    ],
)
def test_a_project_passes_its_own_checks(
    template: Path, tmp_path: Path, name: str, layers: tuple[str, ...]
) -> None:
    passes(ready(start(template, tmp_path / name, *layers)), tmp_path)


def test_a_workspace_with_projects_passes_its_own_checks(workspace: Path, tmp_path: Path) -> None:
    passes(workspace, tmp_path)


@pytest.mark.parametrize("violation", VIOLATIONS, ids=lambda each: each.says.strip())
def test_a_check_catches(violation: Violation, workspace: Path, tmp_path: Path) -> None:
    copy = clone(workspace, tmp_path)
    for path, text in violation.files.items():
        (copy / path).parent.mkdir(parents=True, exist_ok=True)
        (copy / path).write_text(text)
    for command in violation.plant:
        tool(copy, *shlex.split(command))
    run(copy, "git", "add", "--all")  # The checks read what git tracks.
    status, output = tool(copy, *shlex.split(violation.command), check=False)
    assert violation.says in re.sub(r"\x1b\[[0-9;]*m", "", output)
    assert status != 0


def test_every_hook_has_a_violation(workspace: Path) -> None:
    config = tomllib.loads((workspace / "prek.toml").read_text())
    hooks = {
        hook["id"]
        for repo in config["repos"]
        for hook in repo["hooks"]
        if "manual" not in hook.get("stages", [])
    }
    says = {violation.says for violation in VIOLATIONS}
    assert {hook for hook in hooks if f"hook id: {hook}\n" not in says} == set()
