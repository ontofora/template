import engine


def test_greet() -> None:
    assert engine.greet("Ada", shout=True) == "HELLO, ADA."
    assert engine.greet("  ") == "Hello, world."
