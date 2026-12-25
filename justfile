# This repository's commands; a project's are in layers/base/justfile.

set default-list
set positional-arguments
set quiet
set shell := ["bash", "-euo", "pipefail", "-c"]
set script-interpreter := ["bash", "-euo", "pipefail"]

# `just covered` and `just quiet`, as projects have them.

import "layers/just/covered.just"
import "layers/just/quiet.just"

# Installs the dependencies and the git hooks, after `mise install`
setup:
    just quiet uv sync ${CI:+--locked}
    just quiet prek install --scope repo --hook-command "$(type -P mise) exec -- prek" # An editor commits without mise's tools.

# Rewrites what a tool can fix, then checks
fix *paths:
    -git ls-files -z --cached --others --exclude-standard --error-unmatch -- "$@" | prek run -qq --stage manual --files0-from /dev/stdin
    just check "$@"

# Every check in prek.toml, on what git does not ignore: prints those that fail, and the notes that people left
check *paths:
    git ls-files -z --cached --others --exclude-standard --error-unmatch -- "$@" | prek run $([ -n "${JUST_VERBOSE:-}" ] && echo --verbose || echo --quiet) --files0-from /dev/stdin
    git grep --untracked -nE '(^|[^`])NOTE:' -- "$@" ':!*justfile' || true

# What rendering and updating write, in seconds
test *args:
    just quiet uv run --locked pytest -n auto --junit-xml=dist/tests/render.xml tests/test_render.py "$@"

# Rendered projects at work, which takes a few minutes and docker: each passes its own checks, and each check catches its violation
test-projects *args:
    just quiet uv run --locked pytest -n auto --junit-xml=dist/tests/projects.xml tests/test_projects.py "$@"

# An example of each project, written into a folder to look at
render folder="renders":
    uv run --locked tests/examples.py "$1"

# What CI runs on every change, beside `test-projects`: `check` and `test`, that the tests cite documents that exist, and that each commit has no secret and a place in the changelog
ci: check && test covered
    just quiet betterleaks git --redact --no-banner --log-level=warn .
    just quiet git-cliff --unreleased

# No dependency with a known vulnerability. CI runs it every week
audit:
    just quiet uv audit --locked --preview-features audit-command

# Writes the next version, read from the commits, into the changelog
[script]
release bump="auto":
    just quiet git-cliff --bump "$1" --output CHANGELOG.md
    version=$(RUST_LOG=warn git-cliff --bump "$1" --bumped-version)
    echo "Next: commit this and merge it. Then, on the merged commit: git tag -m $version $version && git push origin $version"
