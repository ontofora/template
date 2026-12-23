"""The [= name =] package."""


def greet(name: str, *, shout: bool = False) -> str:
    """A greeting for `name`, upper case when `shout`; replace with the first real function."""
    greeting = f"Hello, {name.strip() or 'world'}."
    return greeting.upper() if shout else greeting
