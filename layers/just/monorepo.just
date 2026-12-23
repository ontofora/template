# The tests, and how much they cover. With a path, only the tests in it: `just test [= languages[0] =]/engine`
[script]
test *args:
    case "${1:-}" in
        "") for language in [= languages | sort | join(' ') =]; do just "test-$language"; done ;;
        [= languages | map('regex_replace', '$', '/*') | join(' | ') =]) just "test-${1%%/*}" "$@" ;;
        *) echo "Start with a path, as [= languages[0] =]/engine" && exit 1 ;;
    esac
[% if 'py' in here %]

[private]
test-py *args:
    uv run --locked pytest "${@:---cov}"
[% endif %]
[% if 'ts' in here %]

[private]
test-ts *args:
    bun test --pass-with-no-tests "${@:---coverage}"
[% endif %]
[% if 'rs' in here %]

# A crate's tests, and those of its bindings
[private]
[script]
test-rs *args:
    [ -n "$(git ls-files 'rs/*.rs')" ] || exit 0 # cargo fails without a crate.
[% if 'ts' in here %]
    for manifest in $(git ls-files 'rs/*/wasm/package.json'); do
        bun run --silent --cwd "$(dirname "$manifest")" prepare # bun does not see that the crate changed.
    done
[% endif %]
    if [ $# -eq 0 ]; then
        cargo llvm-cov --quiet --locked --workspace --fail-under-lines 95
        cargo test --quiet --locked --workspace --doc
        exit
    fi
    project=$(cut --delimiter=/ --fields=1,2 <<< "$1")
    cargo test --quiet --locked --manifest-path "$project/Cargo.toml" "${@:2}"
[% if 'py' in here %]
    [ ! -d "$project/py" ] || just test-py "$project/py"
[% endif %]
[% if 'ts' in here %]
    [ ! -d "$project/wasm" ] || just test-ts "$project/wasm"
[% endif %]
[% endif %]

# What a release publishes, in dist/, and the images
[script]
build *projects:
    [ $# -gt 0 ] || set -- $(just projects)
    for project in "$@"; do
        just "build-${project%%/*}" "$project"
    done
    just build-docker "$@"
[% if 'py' in here %]

[private]
[script]
build-py project:
    cd "$1"
    grep --quiet "Private :: Do Not Upload" pyproject.toml || uv build --out-dir "{{ justfile_directory() }}/dist/py" .
[% endif %]
[% if 'ts' in here %]

[private]
[script]
build-ts project:
    cd "$1"
    if jq --exit-status .private package.json > /dev/null; then exit; fi
    bun build --library --outdir dist/lib
    sed -i "s/workspace:\*/$(jq --raw-output .version package.json)/" dist/lib/package.json # A project it uses, at the version they share.
    bun pm pack --cwd dist/lib --destination "{{ justfile_directory() }}/dist/ts"
[% endif %]
[% if 'rs' in here %]

# The crates, checked together as one may use another, and one's bindings
[private]
[script]
build-rs project:
    cargo publish --quiet --locked --workspace --dry-run --allow-dirty --no-verify # It would verify against the last release of another.
    cargo doc --quiet --locked --workspace --no-deps --config 'build.warnings="deny"'
[% if 'py' in here %]
    if [ -d "$1/py" ]; then
        uv run --locked maturin build --quiet --locked --release --sdist --zig --compatibility pypi --manifest-path "$1/py/Cargo.toml" --out dist/py
    fi
[% endif %]
[% if 'ts' in here %]
    if [ -d "$1/wasm" ]; then
        bun run --silent --cwd "$1/wasm" prepare
        bun pm pack --cwd "$1/wasm" --destination "$PWD/dist/ts"
    fi
[% endif %]
[% endif %]

# Whether the tests catch enough planted mistakes, in each project or in those named. Slow: CI runs it after a merge
[script]
mutate *projects:
    [ $# -gt 0 ] || set -- $(just projects)
    for project in "$@"; do
        just "mutate-${project%%/*}" "$project"
    done
[% if 'py' in here %]

[private]
[script]
mutate-py project:
    cd "$1"
    rm -rf mutants # A second run would trust results that a changed constant made wrong.
    uv run --locked mutmut run
    uv run --locked mutmut export-cicd-stats
    uv run --locked mutmut results # Those the tests missed: `uv run mutmut show <name>` shows one.
    jq --exit-status '.killed + .timeout >= 0.8 * .total or error("below 80%")' mutants/mutmut-cicd-stats.json > /dev/null
[% endif %]
[% if 'ts' in here %]

[private]
mutate-ts project:
    PROJECT="$1" bun --bun stryker run --mutate "$1/src/**/*.ts"
[% endif %]
[% if 'rs' in here %]

[private]
[script]
mutate-rs project:
    cd "$1"
    cargo mutants --output "{{ justfile_directory() }}/target" || [ $? -le 3 ] # 2 and 3: some were missed, or ran too long.
    jq --exit-status '.caught + .timeout >= 0.8 * (.total_mutants - .unviable) or error("below 80%")' "{{ justfile_directory() }}/target/mutants.out/outcomes.json" > /dev/null
[% endif %]

[private]
projects:
    @git ls-files ':(glob)py/*/pyproject.toml' ':(glob)ts/*/package.json' ':(glob)rs/*/Cargo.toml' | xargs --no-run-if-empty dirname
