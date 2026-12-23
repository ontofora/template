"""The greeting; replace with the first real module."""


def greeting(name: str, *, shout: bool) -> str:
    """A greeting for `name`, upper case when `shout`."""
    if not name.strip():
        msg = "The name is empty."
        raise ValueError(msg)
    text = f"Hello, {name}."
    return text.upper() if shout else text
