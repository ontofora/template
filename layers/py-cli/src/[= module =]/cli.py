"""The command line: each command only reads its input and prints what a plain function returns.

So `just mutate` covers the work, as mutmut skips a decorated function. https://typer.tiangolo.com
"""

from importlib.metadata import version
from typing import Annotated

import typer

app = typer.Typer(no_args_is_help=True)


def print_version(asked: bool) -> None:  # noqa: FBT001  # Typer passes it by position.
    """Print the version and stop, when asked."""
    if asked:
        typer.echo(version("[= name =]"))
        raise typer.Exit


@app.callback(help="[= description =]")
def main(
    *,
    _version: Annotated[
        bool,
        typer.Option("--version", callback=print_version, is_eager=True, help="Print the version."),
    ] = False,
) -> None:
    """Take the options that come before a command."""


def greeting(name: str, *, shout: bool) -> str:
    """A greeting for `name`, upper case when `shout`; replace with the first real function."""
    text = f"Hello, {name}."
    return text.upper() if shout else text


@app.command()
def greet(
    name: Annotated[str, typer.Argument(help="Who to greet.")],
    *,
    shout: Annotated[bool, typer.Option(help="In upper case.")] = False,
) -> None:
    """Print a greeting."""
    typer.echo(greeting(name, shout=shout))
