import pytest
from hypothesis import given, strategies

import core


@pytest.mark.parametrize(
    ("name", "shout", "expected"),
    [
        ("Ada", False, "Hello, Ada."),
        ("Ada", True, "HELLO, ADA."),
        ("  ", False, "Hello, world."),
    ],
)
def test_greet(name: str, *, shout: bool, expected: str) -> None:
    assert core.greet(name, shout=shout) == expected


@given(strategies.text())
def test_shouting_changes_only_the_case(name: str) -> None:
    assert core.greet(name, shout=True) == core.greet(name).upper()
