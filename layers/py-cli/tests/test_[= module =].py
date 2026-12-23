from importlib.metadata import version

import pytest
from typer.testing import CliRunner

from [= module =].cli import app


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [
        (["greet", "Ada"], "Hello, Ada.\n"),
        (["greet", "Ada", "--shout"], "HELLO, ADA.\n"),
        (["--version"], f"{version('[= name =]')}\n"),
    ],
)
def test_a_command_prints(arguments: list[str], expected: str) -> None:
    result = CliRunner().invoke(app, arguments)
    assert (result.exit_code, result.output) == (0, expected)
