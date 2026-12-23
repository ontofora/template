# service

A demo.

## Run

```sh
uv run service  # http://127.0.0.1:8000/docs
uv run uvicorn --factory --reload service.app:create_app  # The same, restarted on every change.
```

`just build` makes its image: `docker run --rm --publish 8000:8000 service:dev`.

Its settings are environment variables (`src/service/settings.py`). Traces go to the console, and to Logfire once `LOGFIRE_TOKEN` is set.
