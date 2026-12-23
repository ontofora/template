# [= name =]

[= description =]

## Run

```sh
uv run [= name =]  # http://127.0.0.1:8000/docs
```

Its settings are environment variables (`src/[= module =]/settings.py`). Traces go to the console,
and to Logfire once `LOGFIRE_TOKEN` is set.[% if not in_workspace %]

[% include "layers/base/shared/README.md" %][% else %]
[% endif %]