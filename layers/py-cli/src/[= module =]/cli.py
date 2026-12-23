"""The command line: each command reads its input, calls a plain function and prints the result.

- The work is in other modules, as mutmut skips a decorated function.
- `lazy` keeps `--help` and `--version` fast, whatever those modules import.
- A command calls an async function with `asyncio.run`, as Typer never awaits one.

https://typer.tiangolo.com
"""

from importlib.metadata import version
from typing import Annotated

import typer

lazy from [= module =].greeting import greeting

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


@app.command()
def greet(
    name: Annotated[str, typer.Argument(help="Who to greet.")],
    *,
    shout: Annotated[bool, typer.Option(help="In upper case.")] = False,
) -> None:
    """Print a greeting."""
    try:
        text = greeting(name, shout=shout)
    except ValueError as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(1) from error
    typer.echo(text)
