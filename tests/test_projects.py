"""Rendered projects at work, each from a fresh clone, as CI and another person get it.

A new project passes its own checks, and each check fails on what it is there for.
"""

import json
import os
import re
import shlex
import shutil
import tarfile
import tomllib
from pathlib import Path
from tempfile import gettempdir
from time import perf_counter
from zipfile import ZipFile
lazy from collections.abc import Callable

import pytest
from filelock import FileLock
from project import EXAMPLES, commit, copy_template, fill, render, run, start, tool
from violations import DESIGN, NEED, VIOLATIONS, Violation

TOOLS = Path(gettempdir()) / "template-tools.lock"
MIXED = EXAMPLES["monorepo"] | {"languages": ["py", "ts"], "publish": ["pypi", "npm", "ghcr"]}
"""A monorepo without Rust, which is slow to build."""


def just(project: Path, *recipe: str) -> str:
    """Run a recipe as CI does; return its output."""
    return run(project, "env", "CI=1", "mise", "exec", "--", "just", *recipe)[1]


def ready(project: Path) -> Path:
    """Do what the README asks for a new project, which writes its lock files, and commit it."""
    with FileLock(TOOLS):  # rustup, which mise uses, cannot install twice at once.
        run(project, "mise", "install")
    tool(project, "just", "setup")
    tool(project, "just", "fix")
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
    """An example by its name, set up once for all test processes."""

    def get(name: str) -> Path:
        run_folder = tmp_path_factory.getbasetemp()  # Of one process, if there are several.
        run_folder = run_folder.parent if "PYTEST_XDIST_WORKER" in os.environ else run_folder
        shared = run_folder / f"shared-{name}"
        root, done = shared / name, shared / "done"
        with FileLock(f"{shared}.lock"):
            if not done.exists():
                shutil.rmtree(shared, ignore_errors=True)  # What a failed setup left.
                template = copy_template(shared / "template")
                answers = MIXED if name == "mixed" else EXAMPLES[name]
                start(template, root, **answers)
                fill(template, root, answers.get("languages", []))
                ready(root)
                done.touch()
        return root

    return get


def passes(project: Path, into: Path) -> None:
    """Run what CI runs, which says nothing but the images it built, and leaves nothing behind."""
    copy = clone(project, into)
    for recipe in ("setup", "fix", "ci", "audit"):
        lines = just(copy, recipe).splitlines()
        assert [line for line in lines if ":dev is sha256:" not in line] == []
    just(copy, "mutate")  # It names the planted mistakes that the tests missed.
    assert run(copy, "git", "status", "--porcelain")[1] == ""


@pytest.mark.parametrize("name", EXAMPLES)
def test_req_new_project_passes__req_feedback_short__with_all_it_can_have(
    example: Callable[[str], Path], tmp_path: Path, name: str
) -> None:
    passes(example(name), tmp_path)


@pytest.mark.parametrize("language", EXAMPLES["monorepo"]["languages"])
def test_req_new_project_passes__req_feedback_short__as_an_empty_monorepo(
    template: Path, tmp_path: Path, language: str
) -> None:
    root = start(template, tmp_path / "empty", kind="monorepo", languages=[language])
    (root / "docs/qms/need-a.md").write_text(NEED)  # Agreed on before there is a test.
    passes(ready(root), tmp_path)


def test_spec_commands__verbose_prints_everything(
    example: Callable[[str], Path], tmp_path: Path
) -> None:
    copy = clone(example("py-pkg"), tmp_path)
    assert " passed in " in tool(copy, "env", "JUST_VERBOSE=1", "just", "test")[1]
    assert "Passed" in tool(copy, "env", "JUST_VERBOSE=1", "just", "check")[1]


def test_req_feedback_short__but_shows_notes(
    example: Callable[[str], Path], tmp_path: Path
) -> None:
    copy = clone(example("py-pkg"), tmp_path)
    note = "NOTE" + ": a"  # In two parts, so that it is no note here.
    (copy / "a.md").write_text(f"# A\n\n{note}\n")
    assert tool(copy, "just", "check")[1] == f"a.md:3:{note}\n"


@pytest.mark.parametrize(
    ("name", "manifest"),
    [
        ("py-pkg", "pyproject.toml"),
        ("py-api", "pyproject.toml"),
        ("ts-pkg", "package.json"),
        ("rs-pkg", "Cargo.toml"),
    ],
)
def test_spec_commands__req_feedback_short__a_release_says_only_what_is_next(
    example: Callable[[str], Path], tmp_path: Path, name: str, manifest: str
) -> None:
    copy = clone(example(name), tmp_path)
    run(copy, "git", "tag", "v0.1.0")
    run(copy, "git", "commit", "--quiet", "--no-verify", "--allow-empty", "--message", "feat: a")
    (said,) = tool(copy, "just", "release")[1].splitlines()
    assert "git tag -m v0.2.0 v0.2.0" in said
    assert re.search(r'version"?( =|:) "0\.2\.0"', (copy / manifest).read_text())
    assert "## [0.2.0]" in (copy / "CHANGELOG.md").read_text()


@pytest.mark.parametrize("name", EXAMPLES)
@pytest.mark.parametrize(("recipe", "seconds"), [("check", 5), ("test", 10)])
def test_req_feedback_quick__in_a_new_project(
    example: Callable[[str], Path], tmp_path: Path, name: str, recipe: str, seconds: int
) -> None:
    copy = clone(example(name), tmp_path)
    tool(copy, "just", recipe)  # Compiles, and fills the caches.

    def took() -> float:
        began = perf_counter()
        tool(copy, "just", recipe)
        return perf_counter() - began

    assert any(took() <= seconds for _ in range(10))  # The tests that run beside it slow it down.


def test_a_release_gives_every_project_its_version(
    template: Path, example: Callable[[str], Path], tmp_path: Path
) -> None:
    """A project that uses another needs it at that version, in what it publishes too."""
    root = clone(example("monorepo"), tmp_path)
    run(root, "git", "tag", "v0.1.0")
    render(template, root / "py/tool", kind="py-pkg", in_monorepo=True)
    render(template, root / "ts/web", kind="ts-pkg", in_monorepo=True)
    render(template, root / "rs/words", kind="rs-pkg", in_monorepo=True)
    tool(root, "cargo", "add", "--package", "engine", "words")
    tool(root, "uv", "add", "--package", "tool", "core", "engine")
    tool(root / "ts/web", "bun", "add", "client", "engine")
    commit(root, "feat!: use each other")
    assert "Next: " in just(root, "release")
    just(root, "setup")  # Fails on a lock file that is behind.
    just(root, "build", "py/tool", "rs/engine", "ts/web")
    assert not (root / "dist/ts/client-0.2.0.tgz").exists()
    with ZipFile(root / "dist/py/tool-0.2.0-py3-none-any.whl") as wheel:
        metadata = wheel.read("tool-0.2.0.dist-info/METADATA").decode()
    needs = re.findall("Requires-Dist: (.*)\n", metadata)
    assert needs == ["core==0.2.0", "engine==0.2.0"]
    (binding,) = (root / "dist/py").glob("engine-0.2.0-*.whl")
    with ZipFile(binding) as wheel:
        assert {"engine/__init__.pyi", "engine/py.typed"} <= set(wheel.namelist())
    use = 'import engine; print(engine.greet("Ada"))'
    python = ("uv", "run", "--isolated", "--no-project", "--with", str(binding), "python")
    assert "Hello, Ada." in tool(root, *python, "-c", use)[1]
    with tarfile.open(root / "dist/ts/engine-0.2.0.tgz") as package:
        assert {"package/node.js", "package/dist/index_bg.wasm"} <= set(package.getnames())
    use = 'import init, { greet } from "engine"; await init(); console.log(greet("Ada"));'
    node = ("mise", "exec", "node@lts", "--", "node", "--input-type=module", "--eval", use)
    assert "Hello, Ada." in run(root / "ts/web", *node)[1]
    with tarfile.open(root / "dist/ts/web-0.2.0.tgz") as package:
        manifest = package.extractfile("package/package.json")
        assert manifest is not None
        assert json.load(manifest)["dependencies"] == {"client": "0.2.0", "engine": "0.2.0"}


def planted(*, design: bool) -> pytest.MarkDecorator:
    """Run a test for each violation: those of good design, or the others."""
    cases = [
        pytest.param(name, violation, id=f"{name}: {violation.command}: {violation.says.strip()}")
        for name, violations in VIOLATIONS.items()
        for violation in violations
        if any(part in violation.says for part in DESIGN) == design
    ]
    return pytest.mark.parametrize(("name", "violation"), cases)


@planted(design=False)
def test_req_check_proven__spec_checks__it_catches(
    example: Callable[[str], Path], tmp_path: Path, name: str, violation: Violation
) -> None:
    catches(example, tmp_path, name, violation)


@planted(design=True)
def test_req_design_checked__spec_checks__it_catches(
    example: Callable[[str], Path], tmp_path: Path, name: str, violation: Violation
) -> None:
    catches(example, tmp_path, name, violation)


def catches(
    example: Callable[[str], Path], tmp_path: Path, name: str, violation: Violation
) -> None:
    """Plant a violation in a copy of an example, and see its command fail on it."""
    copy = clone(example(name), tmp_path)
    for path, text in violation.files.items():
        (copy / path).parent.mkdir(parents=True, exist_ok=True)
        (copy / path).write_text(text)
    for command in violation.plant:
        tool(copy, *shlex.split(command))
    run(copy, "git", "add", "--all")  # The checks read what git tracks.
    status, output = tool(copy, *shlex.split(violation.command), check=False)
    assert violation.says in re.sub(r"\x1b\[[0-9;]*m", "", output)
    assert status != 0


def test_the_first_commit_and_a_branch_pass_the_hooks(template: Path, tmp_path: Path) -> None:
    project = render(template, tmp_path / "demo", kind="ts-pkg")
    run(project, "git", "init", "--quiet", "--initial-branch=main")
    with FileLock(TOOLS):
        run(project, "mise", "install")
    tool(project, "just", "setup")
    tool(project, "just", "fix")
    run(project, "git", "add", "--all")
    bare = "env", "PATH=/usr/bin:/bin"  # As an editor does, without the tools.
    run(project, *bare, "git", "commit", "--message", "feat: start")
    run(project, "git", "switch", "--create", "more")
    run(project, *bare, "git", "commit", "--allow-empty", "--message", "feat: more")


def test_spec_commands__a_path_narrows(example: Callable[[str], Path], tmp_path: Path) -> None:
    copy = clone(example("py-pkg"), tmp_path)
    ugly = "# A\n### B\n"
    (copy / "a b.md").write_text(ugly)  # Not staged, and with a space.
    (copy / "c.md").write_text(ugly)
    tool(copy, "just", "check", "README.md", "src")
    assert tool(copy, "just", "check", check=False)[0] != 0
    assert tool(copy, "just", "check", "missing.md", check=False)[0] != 0
    tool(copy, "just", "fix", "a b.md")
    assert (copy / "a b.md").read_text() != ugly
    assert (copy / "c.md").read_text() == ugly
    narrowed = tool(copy, "env", "JUST_VERBOSE=1", "just", "test", "tests/test_py_pkg.py")[1]
    assert " passed in " in narrowed
    assert "coverage" not in narrowed


def test_the_skills_stay_as_upstream_wrote_them(
    example: Callable[[str], Path], tmp_path: Path
) -> None:
    copy = clone(example("mixed"), tmp_path)
    skill = {
        "SKILL.md": "# A\n### B\n```python\na = 'teh'\n```\n",
        "a.py": "a = 'teh'\n",
        "a.ts": "var a = 'teh'\n",
    }
    folder = copy / ".agents/skills/a"
    folder.mkdir(parents=True)
    for name, text in skill.items():
        (folder / name).write_text(text)
    run(copy, "git", "add", "--all")  # The checks read what git tracks.
    tool(copy, "just", "fix")
    tool(copy, "just", "check")
    tool(copy, "uv", "run", "ruff", "format")  # By hand, on everything.
    tool(copy, "bun", "fmt")
    assert {name: (folder / name).read_text() for name in skill} == skill


def test_a_worktree_works_like_a_clone(example: Callable[[str], Path], tmp_path: Path) -> None:
    copy = clone(example("ts-pkg"), tmp_path)
    run(copy, "git", "worktree", "add", "--quiet", ".claude/worktrees/tree")
    tree = copy / ".claude/worktrees/tree"
    just(tree, "setup")
    just(tree, "check")
    (tree / "src/unused.ts").write_text("export const a = 1;\n")
    just(copy, "check")  # Does not see what is in the worktree.


def test_req_check_proven__every_hook_has_a_violation(example: Callable[[str], Path]) -> None:
    config = tomllib.loads((example("monorepo") / "prek.toml").read_text())
    hooks = {
        hook["id"]
        for repo in config["repos"]
        for hook in repo["hooks"]
        if hook.get("stages") != ["manual"]
    }
    says = {violation.says for violations in VIOLATIONS.values() for violation in violations}
    assert {hook for hook in hooks if f"hook id: {hook}\n" not in says} == set()
