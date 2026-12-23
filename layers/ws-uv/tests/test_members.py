"""How the workspace's projects may depend on each other."""

import tomllib
from graphlib import TopologicalSorter
from pathlib import Path

ROOT = Path(__file__).parents[1]
MEMBERS = {
    package["name"]: package
    for package in tomllib.loads((ROOT / "uv.lock").read_text())["package"]
    if package["source"].get("editable", "").startswith("packages/")
}
USES = {
    name: {used["name"] for used in package.get("dependencies", [])} & MEMBERS.keys()
    for name, package in MEMBERS.items()
}


def test_no_project_uses_a_service() -> None:
    services = {
        name
        for name, package in MEMBERS.items()
        if "Private :: Do Not Upload"
        in (ROOT / package["source"]["editable"] / "pyproject.toml").read_text()
    }
    assert {name: used & services for name, used in USES.items() if used & services} == {}


def test_no_projects_use_each_other_in_a_circle() -> None:
    TopologicalSorter(USES).prepare()  # Raises CycleError, which names the circle.
