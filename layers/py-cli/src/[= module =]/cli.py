"""The command line: each command only reads its input and prints what a plain function returns.

So `just mutate` covers the work, as mutmut skips a decorated function. https://typer.tiangolo.com
"""

from typing import Annotated

import typer

app = typer.Typer()


def greeting(name: str, *, shout: bool) -> str:
    """A greeting for `name`, upper case when `shout`; replace with the first real function."""
    text = f"Hello, {name}."
    return text.upper() if shout else text


@app.command()
def greet(
    name: Annotated[str, typer.Argument(help="Who to greet.")] = "world",
    *,
    shout: Annotated[bool, typer.Option("--shout", help="In upper case.")] = False,
) -> None:
    """Print a greeting."""
    typer.echo(greeting(name, shout=shout))
