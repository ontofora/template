# The types of src/lib.rs, by hand: PyO3 cannot write them reliably yet.

def greet(name: str, *, shout: bool = False) -> str:
    """A greeting for `name`, upper case when `shout`."""
