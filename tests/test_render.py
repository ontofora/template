"""What a render and an update write, without running the project."""

import re
lazy from pathlib import Path

import copier
import pytest
from project import add, commit, release, render, run, start

ALL = ("ws-uv", "docker", "pypi", "ghcr")


def files(folder: Path) -> dict[str, str]:
    """Every file in a folder but git's, by its path."""
    return {
        str(path.relative_to(folder)): path.read_text()
        for path in folder.rglob("*")
        if path.is_file() and ".git" not in path.relative_to(folder).parts
    }


def test_the_same_answers_give_the_same_files(template: Path, tmp_path: Path) -> None:
    one, two = (render(template, tmp_path / part / "demo", "py-api", "ghcr") for part in "ab")
    assert files(one) == files(two)


def test_a_shared_file_holds_what_each_layer_adds(template: Path, tmp_path: Path) -> None:
    rendered = files(render(template, tmp_path / "demo", *ALL))
    for layer in ("base", "py", *ALL):
        for path, piece in files(template / "layers" / layer / "shared").items():
            plain = {line for line in piece.splitlines() if not re.search(r"\[=|#%", line)}
            assert path == "pyproject.toml" or plain <= set(rendered[path].splitlines())


@pytest.mark.parametrize("layers", [("py-pkg", "pypi"), ("py-api", "ghcr"), ALL])
def test_a_project_does_not_name_where_it_came_from(
    template: Path, tmp_path: Path, layers: tuple[str, ...]
) -> None:
    rendered = files(render(template, tmp_path / "demo", *layers))
    del rendered[".copier-answers.yml"]  # Copier's own record does.
    assert [path for path, text in rendered.items() if "ontofora" in text.lower()] == []


def test_a_project_joins_a_workspace_and_changes_no_other(template: Path, tmp_path: Path) -> None:
    workspace = start(template, tmp_path / "demo", *ALL)
    add(template, workspace, "py-pkg", "core")
    commit(workspace, "feat: core")
    add(template, workspace, "py-api", "service")
    assert run(workspace, "git", "status", "--porcelain")[1] == "?? packages/service/\n"


class Update:
    """A package edited after its render, and a template to change before it updates."""

    def __init__(self, template: Path, project: Path) -> None:
        """Start the package."""
        self.layers = template / "layers"
        self.project = start(template, project, "py-pkg", "pypi")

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


def test_an_update_keeps_the_projects_edit_and_shows_its_own_change(update: Update) -> None:
    ty = update.project / "ty.toml"
    ty.write_text(ty.read_text() + "# mine\n")
    edit(update.layers / "py/ty.toml", 'all = "error"', 'all = "warn"')
    diff = update.run()
    assert 'all = "warn"' in ty.read_text()
    assert ty.read_text().endswith("# mine\n")
    assert '+all = "warn"' in diff
    assert "+_commit: v1.1.0" in diff


def test_a_line_both_changed_comes_between_conflict_markers(update: Update) -> None:
    edit(update.project / "ty.toml", 'all = "error"', 'all = "ignore"')
    edit(update.layers / "py/ty.toml", 'all = "error"', 'all = "warn"')
    update.run()
    text = (update.project / "ty.toml").read_text()
    assert re.search(r'<{7}.*"ignore".*={7}.*"warn".*>{7}', text, re.DOTALL)


def test_an_edit_to_a_dropped_or_renamed_file_shows_in_the_diff(update: Update) -> None:
    for name in ("ty.toml", "tach.toml"):
        path = update.project / name
        path.write_text(path.read_text() + f"# mine in {name}\n")
    (update.layers / "py/ty.toml").rename(update.layers / "py/.ty.toml")
    (update.layers / "py/tach.toml").unlink()
    diff = update.run()
    assert "-# mine in ty.toml\n" in diff
    assert "-# mine in tach.toml\n" in diff


def test_an_update_leaves_the_samples_to_the_project(update: Update) -> None:
    (update.project / "tests/test_demo.py").write_text("# mine\n")
    (update.layers / "py-pkg/tests/test_[= module =].py").write_text("# theirs\n")
    assert "tests/" not in update.run()
