"""The HTTP API: a health check and one typed endpoint; replace the latter with the first real one.

https://fastapi.tiangolo.com

Served by `main`, the project's command and the image's, so importing the module configures
nothing.
"""

from importlib.metadata import version
from typing import Annotated, Literal

import logfire
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel, StringConstraints

from [= module =].settings import Settings


class Health(BaseModel):
    """The service is up, and which version of it."""

    status: Literal["ok"] = "ok"
    version: str


class GreetingRequest(BaseModel):
    """Who to greet; the name is trimmed, then must be 1 to 100 characters."""

    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
    shout: bool = False


class Greeting(BaseModel):
    """The greeting."""

    message: str


def create_app(settings: Settings | None = None) -> FastAPI:
    """The app, configured by `settings` (from the environment when not given)."""
    settings = settings or Settings()
    app = FastAPI(
        title="[= name =]",
        version=version("[= name =]"),
    )
    logfire.configure(
        service_name="[= name =]",
        send_to_logfire="if-token-present",
    )
    logfire.instrument_fastapi(app)

    @app.get("/health")
    def health() -> Health:
        return Health(version=app.version)

    @app.post("/greetings")
    def greet(request: GreetingRequest) -> Greeting:
        message = f"{settings.greeting}, {request.name}."
        return Greeting(message=message.upper() if request.shout else message)

    return app


def main() -> None:
    """Serve the app where the settings say: the `[= name =]` command."""
    settings = Settings()
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)
