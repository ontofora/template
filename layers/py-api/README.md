# [= name =]
[% include "layers/badges.md" %]

[= description =]

## Run

```sh
uv run [= name =]  # http://127.0.0.1:8000/docs
uv run uvicorn --factory --reload [= module =].app:create_app  # The same, restarted on every change.
```

`just build` makes its image: `docker run --rm --publish 8000:8000 [= name =]:dev`.

Its settings are environment variables (`src/[= module =]/settings.py`). Traces go to the console, and to Logfire once `LOGFIRE_TOKEN` is set.
[% include "layers/setup.md" %]
