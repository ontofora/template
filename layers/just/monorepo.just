# The tests, and how much they cover. With paths, only the tests in them, without the coverage: `just test [= languages[0] =]/engine`
[script]
test *paths:
    if [ $# -eq 0 ]; then
        rm -rf dist/tests # No results of a project that is gone.
        just test-all
    fi
    for path in "$@"; do
        case "$path" in
[% if 'rs' in here and 'py' in here %]
            rs/*/py | rs/*/py/*) just test-py "$path" ;;
[% endif %]
[% if 'rs' in here and 'ts' in here %]
            rs/*/wasm | rs/*/wasm/*) just test-ts "$path" ;;
[% endif %]
            [= languages | map('regex_replace', '$', '/*') | join(' | ') =]) just "test-${path%%/*}" "$path" ;;
[% if 'py' in here %]
            tests*) just test-py "$path" ;;
[% endif %]
            *) echo "Start with a path, as [= languages[0] =]/engine: $path" && exit 1 ;;
        esac
    done

[parallel]
[private]
test-all: [= languages | sort | map('regex_replace', '^', 'test-') | join(' ') =]
[% if 'py' in here %]

[private]
test-py *args:
    just quiet uv run --locked pytest --junit-xml=dist/tests/py.xml "${@:---cov}"
[% endif %]
[% if 'ts' in here %]

[private]
[script]
test-ts *args:
[% if 'rs' in here %]
    for manifest in $(git ls-files 'rs/*/wasm/package.json'); do
        just quiet bun run --silent --cwd "$(dirname "$manifest")" prepare # bun does not see that a crate changed.
    done
[% endif %]
    [ $# -gt 0 ] || set -- --coverage --pass-with-no-tests # Before the first project.
    mkdir -p dist/tests # bun does not.
    just quiet bun test --parallel --reporter=junit --reporter-outfile=dist/tests/ts.xml "$@"
[% endif %]
[% if 'rs' in here %]

# cargo, once there is a crate: without one it fails
[private]
cargo *args:
    [ -z "$(git ls-files 'rs/*.rs')" ] || cargo "$@"

# A crate's tests, and those of its bindings
[private]
[script]
test-rs *args:
    if [ $# -eq 0 ]; then
        just quiet just cargo llvm-cov nextest --no-clean --cargo-quiet --locked --workspace --no-tests=pass --fail-under-lines 95
        just quiet just cargo test --quiet --locked --workspace --doc
        exit
    fi
    project=$(cut --delimiter=/ --fields=1,2 <<< "$1")
    just quiet cargo test --quiet --locked --manifest-path "$project/Cargo.toml" "${@:2}"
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
[% if 'rs' in here %]
    [[ " $* " != *" rs/"* ]] || just build-crates
[% endif %]
    just build-docker "$@"
[% if 'py' in here %]

[private]
[script]
build-py project:
    cd "$1"
    grep --quiet "Private :: Do Not Upload" pyproject.toml || just quiet uv build --out-dir "{{ justfile_directory() }}/dist/py" .
[% endif %]
[% if 'ts' in here %]

[private]
[script]
build-ts project:
    cd "$1"
    if jq --exit-status .private package.json > /dev/null; then exit; fi
    just quiet bun build --library --outdir dist/lib
    sed -i "s/workspace:\*/$(jq --raw-output .version package.json)/" dist/lib/package.json # A project it uses, at the version they share.
    just quiet bun pm pack --cwd dist/lib --destination "{{ justfile_directory() }}/dist/ts"
[% endif %]
[% if 'rs' in here %]

# Whether a release can publish the crates, together as one may use another, and their documentation
[private]
[script]
build-crates:
    fresh=$(mktemp --directory) # In the same folder twice, cargo builds a crate against the first copy of another.
    trap 'rm -rf "$fresh"' EXIT
    just quiet cargo publish --quiet --locked --workspace --dry-run --allow-dirty --target-dir "$fresh"
    just quiet cargo doc --quiet --locked --workspace --no-deps --config 'build.warnings="deny"'

# A crate's bindings
[private]
[script]
build-rs project:
[% if 'py' in here %]
    if [ -d "$1/py" ]; then
        just quiet uv run --locked maturin build --quiet --locked --release --sdist --zig --manifest-path "$1/py/Cargo.toml" --out dist/py
    fi
[% endif %]
[% if 'ts' in here %]
    if [ -d "$1/wasm" ]; then
        just quiet bun pm pack --cwd "$1/wasm" --destination "$PWD/dist/ts" # It runs `prepare`.
    fi
[% endif %]
[% endif %]

# Whether the tests catch enough planted mistakes, in each project or in those named.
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
    just quiet uv run --locked mutmut run
    just quiet uv run --locked mutmut export-cicd-stats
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
    just quiet cargo mutants --output "{{ justfile_directory() }}/target" || [ $? -le 3 ] # 2 and 3: some were missed, or ran too long.
    jq --exit-status '.caught + .timeout >= 0.8 * (.total_mutants - .unviable) or error("below 80%")' "{{ justfile_directory() }}/target/mutants.out/outcomes.json" > /dev/null
[% endif %]

[private]
projects:
    git ls-files ':(glob)py/*/pyproject.toml' ':(glob)ts/*/package.json' ':(glob)rs/*/Cargo.toml' | xargs --no-run-if-empty dirname
