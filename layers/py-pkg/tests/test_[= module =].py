import pytest

import [= module =]


@pytest.mark.parametrize(
    ("name", "shout", "expected"),
    [
        ("Ada", False, "Hello, Ada."),
        ("Ada", True, "HELLO, ADA."),
        ("  ", False, "Hello, world."),
    ],
)
def test_greet(name: str, *, shout: bool, expected: str) -> None:
    assert [= module =].greet(name, shout=shout) == expected
