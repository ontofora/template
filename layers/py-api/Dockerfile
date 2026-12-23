# Built from the repository's root, which holds uv.lock:
# https://docs.astral.sh/uv/guides/integration/docker/
FROM ghcr.io/astral-sh/uv:trixie-slim@sha256:0b87012c8205662b20c0bd21ac93d06455e7b1d44a2c9a07ff41c02c397ce7c8 AS build
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_INSTALL_DIR=/python
WORKDIR /app
COPY .python-version .
RUN uv python install
COPY . .
# Frozen, as checking the lock takes every project's manifest: `just check` does that.
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-editable --package [= name =]

# Only Python and the service: no shell, no package manager, no root.
FROM gcr.io/distroless/cc-debian13:nonroot@sha256:147226966a55b5d45e282d5c504872f2b0abcc2ef2a3a7eba44f8e175f872bdd
COPY --from=build /python /python
COPY --from=build /app/.venv /app/.venv
ENV [= module | upper =]_HOST=0.0.0.0 [= module | upper =]_PORT=8000 PYTHONUNBUFFERED=1
# The name that `just build` gives the image.
LABEL project=[= name =]
EXPOSE 8000
HEALTHCHECK --start-period=30s --start-interval=1s \
    CMD ["/app/.venv/bin/python", "-c", "from os import environ; from urllib.request import urlopen; urlopen(f'http://127.0.0.1:{environ[\"[= module | upper =]_PORT\"]}/health', timeout=2)"]
ENTRYPOINT ["/app/.venv/bin/[= name =]"]
