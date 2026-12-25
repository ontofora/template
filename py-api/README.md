# py-api

[![ci](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/example/demo/actions/workflows/ci.yml)

A demo.

## Run

```sh
uv run py-api  # http://127.0.0.1:8000/docs
uv run uvicorn --factory --reload py_api.app:create_app  # The same, restarted on every change.
```

`just build` makes its image: `docker run --rm --publish 8000:8000 py-api:dev`.

Its settings are environment variables (`src/py_api/settings.py`). Traces go to the console, and to Logfire once `LOGFIRE_TOKEN` is set.

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell:

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.
