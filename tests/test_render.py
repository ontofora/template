"""What a render and an update write, without running the project."""

import json
import re
lazy from pathlib import Path

import copier
import pytest
from project import EXAMPLES, commit, fill, release, render, run, start


def files(folder: Path) -> dict[str, str]:
    """Every file in a folder but git's, by its path."""
    return {
        str(path.relative_to(folder)): path.read_text()
        for path in folder.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(folder).parts
    }


@pytest.mark.parametrize("name", EXAMPLES)
def test_a_project_does_not_name_where_it_came_from(
    template: Path, tmp_path: Path, name: str
) -> None:
    rendered = files(render(template, tmp_path / "demo", **EXAMPLES[name]))
    del rendered[".copier-answers.yml"]  # Copier's own record does.
    named = {path: text.lower().replace("pypi:ontofora-qms", "") for path, text in rendered.items()}
    assert [path for path, text in named.items() if "ontofora" in text] == []


@pytest.mark.parametrize("name", EXAMPLES)
def test_req_same_commands__spec_commands__in_every_kind(
    template: Path, tmp_path: Path, name: str
) -> None:
    project = render(template, tmp_path / "demo", **EXAMPLES[name])
    recipes = json.loads(run(project, "just", "--dump", "--dump-format=json")[1])["recipes"]
    says = {each: its["doc"] for each, its in recipes.items() if not its["private"]}
    assert set(says) == {
        "setup", "fix", "check", "test", "build", "ci", "mutate", "audit", "release"
    }  # fmt: skip
    assert all(says.values())
    does = {each["recipe"] for each in recipes["ci"]["dependencies"]}
    assert does == {"check", "test", "covered", "build"}


def test_spec_names_that_stay__they_are_still_there(template: Path, tmp_path: Path) -> None:
    monorepo = render(template, tmp_path / "demo", **EXAMPLES["monorepo"])
    fill(template, monorepo, EXAMPLES["monorepo"]["languages"])

    def answered(path: str) -> set[str]:
        text = (monorepo / path / ".copier-answers.yml").read_text()
        return set(re.findall(r"^(\w+):", text, re.MULTILINE))

    assert {"kind", "name", "description", "languages", "publish"} <= answered(".")
    assert {"in_monorepo", "repository"} <= answered("py/core")
    assert "bindings" in answered("rs/engine")
    assert all((monorepo / folder).is_dir() for folder in ("py", "ts", "rs"))
    release = (monorepo / ".github/workflows/release.yml").read_text()
    assert {"pypi", "crates-io"} <= set(re.findall("environment: (.*)\n", release))


@pytest.mark.parametrize("kind", EXAMPLES)
def test_a_project_that_publishes_nowhere_needs_no_repository(
    template: Path, tmp_path: Path, kind: str
) -> None:
    answers = {"kind": kind, "name": "demo", "description": "A demo.", "languages": ["py"]}
    copier.run_copy(str(template), tmp_path / "demo", data=answers, defaults=True, quiet=True)
    assert "repository" not in (tmp_path / "demo/.copier-answers.yml").read_text()


def test_only_an_npm_name_can_have_a_scope(template: Path, tmp_path: Path) -> None:
    scoped = render(template, tmp_path / "ts", kind="ts-pkg", name="@example/demo")
    assert json.loads((scoped / "package.json").read_text())["name"] == "@example/demo"
    with pytest.raises(ValueError, match="lower-case words"):
        render(template, tmp_path / "py", kind="py-pkg", name="@example/demo")


@pytest.mark.parametrize("name", ["demo-", "de--mo", "1demo", "Demo"])
def test_a_name_is_words_joined_by_single_hyphens(
    template: Path, tmp_path: Path, name: str
) -> None:
    with pytest.raises(ValueError, match="lower-case words"):
        render(template, tmp_path / "demo", kind="py-pkg", name=name)


def test_projects_join_a_monorepo_and_change_no_other_file(template: Path, tmp_path: Path) -> None:
    monorepo = start(template, tmp_path / "demo", **EXAMPLES["monorepo"])
    fill(template, monorepo, EXAMPLES["monorepo"]["languages"])
    assert run(monorepo, "git", "status", "--porcelain", "--untracked-files=no")[1] == ""


class Update:
    """A package edited after its render, and a template to change before it updates."""

    def __init__(self, template: Path, project: Path) -> None:
        """Start the package."""
        self.layers = template / "layers"
        self.project = start(template, project, **EXAMPLES["py-pkg"])

    def run(self) -> str:
        """Commit the edits, release the template, update as Renovate does; return the diff."""
        commit(self.project, "chore: edit")
        release(self.layers.parent, "v1.1.0")
        copier.run_update(
            self.project, defaults=True, skip_answered=True, overwrite=True, quiet=True
        )
        return run(self.project, "git", "diff", "HEAD")[1]


@pytest.fixture
def update(template: Path, tmp_path: Path) -> Update:
    return Update(template, tmp_path / "demo")


def edit(path: Path, old: str, new: str) -> None:
    """Replace a part of a file that has to be there."""
    text = path.read_text()
    assert old in text
    path.write_text(text.replace(old, new))


def test_req_update_keeps_edits__and_shows_its_own_change(update: Update) -> None:
    ty = update.project / "ty.toml"
    ty.write_text(ty.read_text() + "# mine\n")
    edit(update.layers / "py/ty.toml", 'all = "error"', 'all = "warn"')
    diff = update.run()
    assert 'all = "warn"' in ty.read_text()
    assert ty.read_text().endswith("# mine\n")
    assert '+all = "warn"' in diff
    assert "+_commit: v1.1.0" in diff


def test_req_update_keeps_edits__and_the_samples(update: Update) -> None:
    (update.project / "tests/test_demo.py").write_text("# mine\n")
    (update.layers / "py-pkg/tests/test_[= module =].py").write_text("# theirs\n")
    (update.layers / "py-pkg/src/[= module =]/__init__.py").write_text("# theirs\n")
    for name in ("glossary", "architecture"):
        (update.project / f"docs/{name}.md").write_text("# Mine\n")
        (update.layers / f"base/docs/{name}.md").write_text("# Theirs\n")
    diff = update.run()
    assert [part for part in ("src/", "tests/", "docs/") if part in diff] == []


def test_req_update_keeps_edits__and_the_samples_of_a_binding(
    template: Path, tmp_path: Path
) -> None:
    project = start(
        template, tmp_path / "demo", kind="rs-pkg", in_monorepo=True, bindings=["rs-py"]
    )
    (project / "py/src/lib.rs").write_text("// mine\n")
    commit(project, "chore: edit")
    (template / "layers/rs-py/py/src/lib.rs").write_text("// theirs\n")
    release(template, "v1.1.0")
    copier.run_update(project, defaults=True, skip_answered=True, overwrite=True, quiet=True)
    assert (project / "py/src/lib.rs").read_text() == "// mine\n"


@pytest.mark.parametrize(
    ("kind", "adds", "sample"),
    [
        ("rs-pkg", {"bindings": ["rs-py"]}, "py/src/lib.rs"),
        ("rs-pkg", {"bindings": ["rs-wasm"]}, "wasm/src/lib.rs"),
        ("py-pkg", {"publish": ["pages"], "repository": "example/demo"}, "docs/site/index.md"),
    ],
)
def test_an_update_brings_the_samples_of_what_it_adds(
    template: Path, tmp_path: Path, kind: str, adds: dict[str, object], sample: str
) -> None:
    project = start(template, tmp_path / "demo", kind=kind, in_monorepo="bindings" in adds)
    copier.run_update(
        project, data=adds, defaults=True, skip_answered=True, overwrite=True, quiet=True
    )
    assert (project / sample).exists()
