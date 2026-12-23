# This repository's commands; a project's are in layers/base/justfile.

set default-list
set positional-arguments

# Installs the dependencies, after `mise install`
setup:
    uv sync

# Rewrites what a tool can fix, then checks
fix: && check
    rumdl check --fix --quiet README.md AGENTS.md docs
    uv run ruff check --fix-only tests
    uv run ruff format tests

# The tests' lint, format and types, and the documents. A project's own checks run in `test-projects`
check:
    rumdl check --quiet README.md AGENTS.md docs
    typos README.md AGENTS.md docs
    uv run --locked ruff check tests
    uv run --locked ruff format --check tests
    uv run --locked ty check tests

# What rendering and updating write, in seconds
test *args:
    uv run --locked pytest -n auto tests/test_render.py "$@"

# Rendered projects at work: each passes its own checks, and each check catches its violation. Takes a few minutes, and docker
test-projects *args:
    uv run --locked pytest -n auto tests/test_projects.py "$@"

# An example of each project, written into a folder to look at
render folder="renders":
    uv run --locked tests/examples.py "$1"

# A place in the changelog for each commit
history:
    git-cliff --unreleased > /dev/null

# Writes the next version, read from the commits, into the changelog. Commit it, and tag the merged commit
release:
    git-cliff --bump --output CHANGELOG.md

# What CI runs
ci: check history test test-projects
