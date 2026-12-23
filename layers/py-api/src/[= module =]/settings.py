"""The service's configuration, read from the environment, never from a file in the image."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Each field from the variable named by its prefix and the field, in any case.

    `greeting` is read from `[= module | upper =]_GREETING`.

    Secrets stay out of it: logfire reads its own `LOGFIRE_TOKEN` and `LOGFIRE_ENVIRONMENT`.
    """

    model_config = SettingsConfigDict(
        env_prefix="[= module | upper =]_",
        frozen=True,
        hide_input_in_errors=True,  # An error would print every value, a secret too.
    )

    host: str = "127.0.0.1"
    """The address to serve on; this machine only, unless set (the image sets 0.0.0.0)."""
    port: int = 8000
    """The port to serve on."""
    greeting: str = "Hello"
    """The word `/greetings` starts with; replace with the first real setting."""
