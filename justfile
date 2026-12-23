# This repository's commands; a project's are in layers/base/justfile.

set default-list
set positional-arguments

# Installs the dependencies, after `mise install`
setup:
    uv sync

# Rewrites what ruff can fix, then checks. The one command that writes
fix: && check
    uv run ruff check --fix-only tests
    uv run ruff format tests

# Lint, format and types
check:
    uv run --locked ruff check tests
    uv run --locked ruff format --check tests
    uv run --locked ty check tests

# What rendering and updating write, in seconds
test *args:
    uv run --locked pytest -n auto tests/test_render.py "$@"

# Rendered projects at work: each passes its own checks, and each check catches its violation. Takes a minute, and docker
test-projects *args:
    uv run --locked pytest -n auto tests/test_projects.py "$@"
    # The images a later build of the same name replaced.
    docker image prune --force --filter label=project=demo-api
    docker image prune --force --filter label=project=service

# An example of each project, written into a folder to look at
render folder="renders":
    uv run --locked tests/examples.py "$1"

# What CI runs
ci: check test test-projects
