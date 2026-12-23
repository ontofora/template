"""The HTTP API: a health check, and the endpoints of each subject.

`main` serves it, as the project's command and the image's: importing the module configures nothing.
https://fastapi.tiangolo.com
"""

from importlib.metadata import version
from typing import Annotated

import logfire
import uvicorn
from fastapi import APIRouter, FastAPI
from pydantic import BaseModel, StringConstraints

from [= module =].settings import Settings


class Health(BaseModel):
    """The service is up, and which version of it."""

    version: str


class GreetingRequest(BaseModel):
    """Who to greet; the name is trimmed, then must be 1 to 100 characters."""

    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
    shout: bool = False


class Greeting(BaseModel):
    """The greeting."""

    message: str


def greetings(settings: Settings) -> APIRouter:
    """The endpoints of one subject: replace with the first real one, and give each its own module.

    They stand inside a function because mutmut skips a decorated one at the top of a module.
    """
    router = APIRouter()

    @router.post("/greetings")
    def greet(request: GreetingRequest) -> Greeting:
        message = f"{settings.greeting}, {request.name}."
        return Greeting(message=message.upper() if request.shout else message)

    return router


def create_app(settings: Settings | None = None) -> FastAPI:
    """The app, configured by `settings` (from the environment when not given)."""
    settings = settings or Settings()
    app = FastAPI(
        title="[= name =]",
        version=version("[= name =]"),
    )
    logfire.configure(
        service_name="[= name =]",
        service_version=app.version,
        send_to_logfire="if-token-present",
    )
    logfire.instrument_fastapi(app, excluded_urls="/health$")  # The image asks all the time.
    app.include_router(greetings(settings))

    @app.get("/health")
    def health() -> Health:
        return Health(version=app.version)

    return app


def main() -> None:
    """Serve the app where the settings say: the `[= name =]` command."""
    settings = Settings()
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)
