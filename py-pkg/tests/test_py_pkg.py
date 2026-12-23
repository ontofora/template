import pytest
from hypothesis import given, strategies

import py_pkg


@pytest.mark.parametrize(
    ("name", "shout", "expected"),
    [
        ("Ada", False, "Hello, Ada."),
        ("Ada", True, "HELLO, ADA."),
        ("  ", False, "Hello, world."),
    ],
)
def test_greet(name: str, *, shout: bool, expected: str) -> None:
    assert py_pkg.greet(name, shout=shout) == expected


@given(strategies.text())
def test_shouting_changes_only_the_case(name: str) -> None:
    assert py_pkg.greet(name, shout=True) == py_pkg.greet(name).upper()
