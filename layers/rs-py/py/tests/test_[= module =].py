import [= module =]


def test_greet() -> None:
    assert [= module =].greet("Ada", shout=True) == "HELLO, ADA."
    assert [= module =].greet("  ") == "Hello, world."
