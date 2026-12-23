"""Projects rendered from the template as it is in the working tree."""

import os
import shutil
import subprocess
from pathlib import Path
lazy from collections.abc import Sequence

import copier

HERE = Path(__file__).parents[1]

LANGUAGES = ["py", "ts", "rs"]

EXAMPLES = {
    "demo-pkg": ("py-pkg", "pypi", "pages"),
    "demo-cli": ("py-cli", "pypi"),
    "demo-api": ("py-api", "ghcr"),
    "demo-ts": ("ts-pkg", "npm"),
    "demo-rs": ("rs-pkg", "crates-io"),
    "demo-ws": ("monorepo", "pypi", "npm", "crates-io", "ghcr"),
}
"""A project of each kind, by name: the kind, and everywhere it can publish."""


def isolate(folder: Path) -> None:
    """Hide this machine's configuration; what is in `folder` may run."""
    for name in ("CI", "VIRTUAL_ENV"):
        os.environ.pop(name, None)
    (folder / "copier.yml").write_text("{}\n")
    os.environ |= {
        "COPIER_SETTINGS_PATH": str(folder / "copier.yml"),
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Template",
        "GIT_AUTHOR_EMAIL": "template@example.invalid",
        "GIT_COMMITTER_NAME": "Template",
        "GIT_COMMITTER_EMAIL": "template@example.invalid",
        "MISE_CONFIG_DIR": str(folder / "mise"),
        "MISE_TRUSTED_CONFIG_PATHS": str(folder),
        "NO_COLOR": "1",
    }


def run(folder: Path, *command: str, check: bool = True) -> tuple[int, str]:
    """Run a command, which has to succeed when `check`; return its exit status and output."""
    ran = subprocess.run(  # noqa: S603  # The tests' own commands.
        command,
        cwd=folder,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    if check and ran.returncode:
        message = f"{' '.join(command)}: exit {ran.returncode}\n{ran.stdout}"
        raise AssertionError(message)
    return ran.returncode, ran.stdout


def tool(folder: Path, *command: str, check: bool = True) -> tuple[int, str]:
    """Run a command with the project's own tools, at the versions its mise.lock holds."""
    return run(folder, "mise", "exec", "--", *command, check=check)


def commit(folder: Path, message: str) -> None:
    """Commit everything, without the hooks."""
    run(folder, "git", "add", "--all")
    run(folder, "git", "commit", "--quiet", "--no-verify", "--message", message)


def copy_template(into: Path) -> Path:
    """Copy the template into a repository of its own, released as v1.0.0."""
    into.mkdir(parents=True)
    shutil.copy(HERE / "copier.yml", into)
    for folder in ("layers", "render"):
        shutil.copytree(HERE / folder, into / folder, symlinks=True)
    run(into, "git", "init", "--quiet", "--initial-branch=main")
    release(into, "v1.0.0")
    return into


def release(template: Path, version: str) -> None:
    """Commit the template as it is, and tag it."""
    commit(template, version)
    run(template, "git", "tag", version)


def render(template: Path, into: Path, kind: str, *publish: str, **answers: object) -> Path:
    """Render a project named after its folder; `answers` are to the other questions."""
    answers = {
        "kind": kind,
        "name": into.name,
        "description": "A demo.",
        "publish": list(publish),
        "repository": "example/demo",
        "languages": LANGUAGES,
    } | answers
    copier.run_copy(str(template), into, data=answers, defaults=True, quiet=True)
    return into


def fill(template: Path, monorepo: Path, languages: Sequence[str] = LANGUAGES) -> None:
    """Add a project of each kind to a monorepo."""
    for kind, path in (
        ("py-pkg", "py/core"),
        ("py-cli", "py/tool"),
        ("py-api", "py/service"),
        ("ts-pkg", "ts/client"),
        ("rs-pkg", "rs/engine"),
    ):
        if path[:2] in languages:
            bindings = ["rs-py", "rs-wasm"] if kind == "rs-pkg" else []
            render(template, monorepo / path, kind, in_monorepo=True, bindings=bindings)


def start(template: Path, into: Path, kind: str, *publish: str, **answers: object) -> Path:
    """Render a new project in a repository of its own, and commit it."""
    render(template, into, kind, *publish, **answers)
    run(into, "git", "init", "--quiet", "--initial-branch=main")
    commit(into, "feat: start")
    return into
