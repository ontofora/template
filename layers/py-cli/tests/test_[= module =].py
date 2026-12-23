import pytest
from typer.testing import CliRunner

from [= module =].cli import app


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [
        ([], "Hello, world.\n"),
        (["Ada"], "Hello, Ada.\n"),
        (["Ada", "--shout"], "HELLO, ADA.\n"),
    ],
)
def test_greet(arguments: list[str], expected: str) -> None:
    result = CliRunner().invoke(app, arguments)
    assert (result.exit_code, result.output) == (0, expected)
