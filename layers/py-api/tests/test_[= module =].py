from importlib.metadata import version

import logfire
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from [= module =] import app
from [= module =].app import create_app
from [= module =].settings import Settings


@pytest.fixture(autouse=True)
def _no_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LOGFIRE_TOKEN", raising=False)  # A test's traces stay here.


@pytest.fixture
def client() -> TestClient:
    # The app in-process, over httpx2: no server, no network.
    return TestClient(create_app(Settings(greeting="Hello")))


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"version": version("[= name =]")}


def test_openapi_names_the_service(client: TestClient) -> None:
    assert client.get("/openapi.json").json()["info"]["title"] == "[= name =]"


def test_traces_name_the_release_and_stay_here_without_a_token() -> None:
    create_app()
    config = logfire.DEFAULT_LOGFIRE_INSTANCE.config
    assert (config.service_name, config.service_version) == ("[= name =]", version("[= name =]"))
    assert config.send_to_logfire == "if-token-present"


def test_health_leaves_no_trace(client: TestClient, capsys: pytest.CaptureFixture[str]) -> None:
    client.get("/health")
    client.get("/openapi.json")
    traced = capsys.readouterr().out
    assert "GET /openapi.json" in traced
    assert "/health" not in traced


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        ({"name": "Ada"}, "Hello, Ada."),
        ({"name": "Ada", "shout": True}, "HELLO, ADA."),
        ({"name": "  Ada "}, "Hello, Ada."),
        ({"name": "A"}, "Hello, A."),
        ({"name": "a" * 100}, f"Hello, {'a' * 100}."),
    ],
)
def test_greet(client: TestClient, body: dict[str, object], expected: str) -> None:
    response = client.post("/greetings", json=body)
    assert response.status_code == 200
    assert response.json() == {"message": expected}


@pytest.mark.parametrize("name", ["", "   ", "a" * 101])
def test_greet_rejects_a_bad_name(client: TestClient, name: str) -> None:
    assert client.post("/greetings", json={"name": name}).status_code == 422


def test_main_serves_the_app_where_the_settings_say(monkeypatch: pytest.MonkeyPatch) -> None:
    served: dict[str, object] = {}

    def run(target: object, **where: object) -> None:
        served.update(where, app=target)

    monkeypatch.setattr(app.uvicorn, "run", run)
    monkeypatch.setenv("[= module | upper =]_HOST", "localhost")
    monkeypatch.setenv("[= module | upper =]_PORT", "9000")
    app.main()
    assert isinstance(served.pop("app"), FastAPI)
    assert served == {"host": "localhost", "port": 9000}


def test_settings_come_from_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("[= module | upper =]_GREETING", "Hi")
    with TestClient(create_app()) as client:
        response = client.post("/greetings", json={"name": "Ada"})
    assert response.json() == {"message": "Hi, Ada."}
