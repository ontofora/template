# The tests, and how much they cover. With arguments, only the tests they pick, without the coverage
test *args:
    just quiet uv run --locked pytest "${@:---cov}"
[% if 'docker' in here %]

# What a release publishes
build: build-docker
[% else %]

# What a release publishes, in dist/
build:
    just quiet uv build --out-dir dist/py
[% if 'pages' in here %]
    just quiet uv run --locked zensical build --clean --strict
[% endif %]
[% endif %]

# Whether the tests catch enough planted mistakes. Slow: CI runs it after a merge
[script]
mutate:
    rm -rf mutants # A second run would trust results that a changed constant made wrong.
    just quiet uv run --locked mutmut run
    just quiet uv run --locked mutmut export-cicd-stats
    uv run --locked mutmut results # Those the tests missed: `uv run mutmut show <name>` shows one.
    jq --exit-status '.killed + .timeout >= 0.8 * .total or error("below 80%")' mutants/mutmut-cicd-stats.json > /dev/null
