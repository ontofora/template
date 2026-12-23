from importlib.metadata import version

import pytest
from typer.testing import CliRunner

from [= module =].cli import app


@pytest.mark.parametrize(
    ("arguments", "code", "stdout", "stderr"),
    [
        (["greet", "Ada"], 0, "Hello, Ada.\n", ""),
        (["greet", "Ada", "--shout"], 0, "HELLO, ADA.\n", ""),
        (["greet", " "], 1, "", "Error: The name is empty.\n"),
        (["--version"], 0, f"{version('[= name =]')}\n", ""),
    ],
)
def test_a_command_prints(arguments: list[str], code: int, stdout: str, stderr: str) -> None:
    result = CliRunner().invoke(app, arguments, catch_exceptions=False)
    assert (result.exit_code, result.stdout, result.stderr) == (code, stdout, stderr)
