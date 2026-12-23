"""The templates under test, and the environment they are tested in."""

import os
from pathlib import Path

import project
import pytest

# Beside uv's cache, so the packages of a project are hard links and take no space.
CACHE = Path.home() / ".cache"
CACHE.mkdir(exist_ok=True)
os.environ["PYTEST_DEBUG_TEMPROOT"] = str(CACHE)


@pytest.fixture(scope="session", autouse=True)
def _clean_machine(tmp_path_factory: pytest.TempPathFactory) -> None:
    """No configuration of the machine reaches git, mise, uv or Copier."""
    project.isolate(tmp_path_factory.getbasetemp().parent)


@pytest.fixture
def template(tmp_path: Path) -> Path:
    """A copy of the template, released as v1.0.0, for a test to change."""
    return project.copy_template(tmp_path / "template")
