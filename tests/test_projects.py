"""Rendered projects at work, each from a fresh clone, as CI and another person get it.

A new project passes its own checks, and each check fails on what it is there for.
"""

import json
import re
import shlex
import tarfile
import tomllib
from zipfile import ZipFile
lazy from collections.abc import Callable
lazy from pathlib import Path

import pytest
from filelock import FileLock
from project import EXAMPLES, commit, copy_template, fill, render, run, start, tool
from violations import VIOLATIONS, Violation


def just(project: Path, recipe: str) -> None:
    """Run a recipe as CI does."""
    run(project, "env", "CI=1", "mise", "exec", "--", "just", recipe)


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
def example(tmp_path_factory: pytest.TempPathFactory) -> Callable[[str], Path]:
    """An example by its name, set up once for all test processes; the monorepo has projects."""

    def get(name: str) -> Path:
        shared = tmp_path_factory.getbasetemp().parent / f"shared-{name}"
        root, done = shared / name, shared / "done"
        with FileLock(f"{shared}.lock"):
            if not done.exists():
                template = copy_template(shared / "template")
                start(template, root, *EXAMPLES[name])
                if name == "demo-ws":
                    fill(template, root)
                ready(root)
                done.touch()
        return root

    return get


def passes(project: Path, into: Path) -> None:
    """Run what CI runs, which leaves nothing behind."""
    copy = clone(project, into)
    for recipe in ("ci", "mutate", "audit"):
        just(copy, recipe)
    assert run(copy, "git", "status", "--porcelain")[1] == ""


@pytest.mark.parametrize("name", EXAMPLES)
def test_a_project_passes_its_own_checks(
    example: Callable[[str], Path], tmp_path: Path, name: str
) -> None:
    passes(example(name), tmp_path)


@pytest.mark.parametrize("language", ["py", "ts"])
def test_an_empty_monorepo_passes_its_own_checks(
    template: Path, tmp_path: Path, language: str
) -> None:
    root = start(template, tmp_path / "demo-empty", "monorepo", languages=(language,))
    passes(ready(root), tmp_path)


def test_a_release_gives_every_project_its_version(
    template: Path, example: Callable[[str], Path], tmp_path: Path
) -> None:
    """A project that uses another needs it at that version, in what it publishes too."""
    root = clone(example("demo-ws"), tmp_path)
    run(root, "git", "tag", "v0.1.0")
    render(template, root / "ts/web", "ts-pkg", in_monorepo=True)
    tool(root, "uv", "add", "--package", "tool", "core")
    tool(root / "ts/web", "bun", "add", "client")
    commit(root, "feat!: use each other")
    just(root, "release")
    just(root, "setup")  # Fails on a lock file that is behind.
    just(root, "build")
    with ZipFile(root / "dist/py/tool-0.2.0-py3-none-any.whl") as wheel:
        assert (
            "Requires-Dist: core==0.2.0\n" in wheel.read("tool-0.2.0.dist-info/METADATA").decode()
        )
    with tarfile.open(root / "dist/ts/web-0.2.0.tgz") as package:
        manifest = package.extractfile("package/package.json")
        assert manifest is not None
        assert json.load(manifest)["dependencies"] == {"client": "0.2.0"}


@pytest.mark.parametrize(
    "violation", VIOLATIONS, ids=lambda each: f"{each.command.split()[-1]}: {each.says.strip()}"
)
def test_a_check_catches(
    violation: Violation, example: Callable[[str], Path], tmp_path: Path
) -> None:
    copy = clone(example(violation.example), tmp_path)
    for path, text in violation.files.items():
        (copy / path).parent.mkdir(parents=True, exist_ok=True)
        (copy / path).write_text(text)
    for command in violation.plant:
        tool(copy, *shlex.split(command))
    run(copy, "git", "add", "--all")  # The checks read what git tracks.
    status, output = tool(copy, *shlex.split(violation.command), check=False)
    assert violation.says in re.sub(r"\x1b\[[0-9;]*m", "", output)
    assert status != 0


def test_a_path_narrows_check_and_fix(example: Callable[[str], Path], tmp_path: Path) -> None:
    copy = clone(example("demo-pkg"), tmp_path)
    ugly = "# A\n### B\n"
    (copy / "a b.md").write_text(ugly)  # Not staged, and with a space.
    (copy / "c.md").write_text(ugly)
    tool(copy, "just", "check", "README.md", "src")
    assert tool(copy, "just", "check", check=False)[0] != 0
    assert tool(copy, "just", "check", "missing.md", check=False)[0] != 0
    tool(copy, "just", "fix", "a b.md")
    assert (copy / "a b.md").read_text() != ugly
    assert (copy / "c.md").read_text() == ugly


def test_every_hook_has_a_violation(example: Callable[[str], Path]) -> None:
    config = tomllib.loads((example("demo-ws") / "prek.toml").read_text())
    hooks = {
        hook["id"]
        for repo in config["repos"]
        for hook in repo["hooks"]
        if hook.get("stages") != ["manual"]
    }
    says = {violation.says for violation in VIOLATIONS}
    assert {hook for hook in hooks if f"hook id: {hook}\n" not in says} == set()
