# The project's commands: https://just.systems/man/en/
# `fix`, `check`, `test`, `build` and `mutate` take paths: `just check README.md` checks that file alone.

set default-list
set positional-arguments
set quiet
set shell := ["bash", "-euo", "pipefail", "-c"]
set script-interpreter := ["bash", "-euo", "pipefail"]

# Installs the dependencies and the git hooks, after `mise install`
setup:
    just quiet cargo fetch ${CI:+--locked}
    just quiet uv sync --all-packages ${CI:+--locked}
    just quiet bun install ${CI:+--frozen-lockfile}
    just quiet prek install --scope repo # In a worktree too: git keeps one set of hooks for all.

# Rewrites what a tool can fix, then checks
fix *paths:
    -git ls-files -z --cached --others --exclude-standard --error-unmatch -- "$@" | prek run -qq --stage manual --files0-from /dev/stdin
    just check "$@"

# Every check in prek.toml, on what git does not ignore: prints those that fail, and the notes that people left
check *paths:
    git ls-files -z --cached --others --exclude-standard --error-unmatch -- "$@" | prek run $([ -n "${JUST_VERBOSE:-}" ] && echo --verbose || echo --quiet) --files0-from /dev/stdin
    git grep --untracked -nE '(^|[^`])NOTE:' -- "$@" ':!*justfile' || true

# The tests, and how much they cover. With paths, only the tests in them, without the coverage: `just test py/engine`
[script]
test *paths:
    if [ $# -eq 0 ]; then
        rm -rf dist/tests # No results of a project that is gone.
        just test-all
    fi
    for path in "$@"; do
        case "$path" in
            rs/*/py | rs/*/py/*) just test-py "$path" ;;
            rs/*/wasm | rs/*/wasm/*) just test-ts "$path" ;;
            py/* | ts/* | rs/*) just "test-${path%%/*}" "$path" ;;
            tests*) just test-py "$path" ;;
            *) echo "Start with a path, as py/engine: $path" && exit 1 ;;
        esac
    done

[parallel]
[private]
test-all: test-py test-rs test-ts

[private]
test-py *args:
    just quiet uv run --locked pytest --junit-xml=dist/tests/py.xml "${@:---cov}"

[private]
[script]
test-ts *args:
    for manifest in $(git ls-files 'rs/*/wasm/package.json'); do
        just quiet bun run --silent --cwd "$(dirname "$manifest")" prepare # bun does not see that a crate changed.
    done
    [ $# -gt 0 ] || set -- --coverage --pass-with-no-tests # Before the first project.
    mkdir -p dist/tests # bun does not.
    just quiet bun test --parallel --reporter=junit --reporter-outfile=dist/tests/ts.xml "$@"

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
    [ ! -d "$project/py" ] || just test-py "$project/py"
    [ ! -d "$project/wasm" ] || just test-ts "$project/wasm"

# What a release publishes, in dist/, and the images
[script]
build *projects:
    [ $# -gt 0 ] || set -- $(just projects)
    for project in "$@"; do
        just "build-${project%%/*}" "$project"
    done
    [[ " $* " != *" rs/"* ]] || just build-crates
    just build-docker "$@"

[private]
[script]
build-py project:
    cd "$1"
    grep --quiet "Private :: Do Not Upload" pyproject.toml || just quiet uv build --out-dir "{{ justfile_directory() }}/dist/py" .

[private]
[script]
build-ts project:
    cd "$1"
    if jq --exit-status .private package.json > /dev/null; then exit; fi
    just quiet bun build --library --outdir dist/lib
    sed -i "s/workspace:\*/$(jq --raw-output .version package.json)/" dist/lib/package.json # A project it uses, at the version they share.
    just quiet bun pm pack --cwd dist/lib --destination "{{ justfile_directory() }}/dist/ts"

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
    if [ -d "$1/py" ]; then
        just quiet uv run --locked maturin build --quiet --locked --release --sdist --zig --manifest-path "$1/py/Cargo.toml" --out dist/py
    fi
    if [ -d "$1/wasm" ]; then
        just quiet bun pm pack --cwd "$1/wasm" --destination "$PWD/dist/ts" # It runs `prepare`.
    fi

# Whether the tests catch enough planted mistakes, in each project or in those named.
[script]
mutate *projects:
    [ $# -gt 0 ] || set -- $(just projects)
    for project in "$@"; do
        just "mutate-${project%%/*}" "$project"
    done

[private]
[script]
mutate-py project:
    cd "$1"
    rm -rf mutants # A second run would trust results that a changed constant made wrong.
    just quiet uv run --locked mutmut run
    just quiet uv run --locked mutmut export-cicd-stats
    uv run --locked mutmut results # Those the tests missed: `uv run mutmut show <name>` shows one.
    jq --exit-status '.killed + .timeout >= 0.8 * .total or error("below 80%")' mutants/mutmut-cicd-stats.json > /dev/null

[private]
mutate-ts project:
    PROJECT="$1" bun --bun stryker run --mutate "$1/src/**/*.ts"

[private]
[script]
mutate-rs project:
    cd "$1"
    just quiet cargo mutants --output "{{ justfile_directory() }}/target" || [ $? -le 3 ] # 2 and 3: some were missed, or ran too long.
    jq --exit-status '.caught + .timeout >= 0.8 * (.total_mutants - .unviable) or error("below 80%")' "{{ justfile_directory() }}/target/mutants.out/outcomes.json" > /dev/null

[private]
projects:
    git ls-files ':(glob)py/*/pyproject.toml' ':(glob)ts/*/package.json' ':(glob)rs/*/Cargo.toml' | xargs --no-run-if-empty dirname

# Each Dockerfile's image, started until its HEALTHCHECK passes, then tagged `<project>:dev` after its label
[private]
[script]
build-docker *projects:
    git ls-files -- "$@" | { grep 'Dockerfile$' || true; } | while read -r file; do
        (
            image=$(docker build --quiet --file "$file" .) || { docker build --file "$file" .; exit 1; } # Again, to show why.
            name=$(docker inspect --format '{{{{ .Config.Labels.project }}' "$image")
            container=$(docker run --detach "$image")
            trap 'docker rm --force "$container" > /dev/null' EXIT
            while health=$(docker inspect --format '{{{{ .State.Health.Status }}' "$container"); [ "$health" = starting ]; do sleep 1; done
            [ "$health" = healthy ] || { docker logs "$container"; exit 1; }
            docker tag "$image" "$name:dev" # Not before: a second checkout's build would take the tag, and the image with it.
            docker image prune --force --filter "label=project=$name" > /dev/null || true # The one that had the tag, unless another build is pruning too.
            echo "$name:dev is $image"
        )
    done

# docs/architecture.md with its end written anew: what each project is for, from its first comment, and what uses what
[private]
[script]
architecture:
    export LC_ALL=C # The same order everywhere.
    shopt -s globstar inherit_errexit nullglob
    printf '%s\n\n' "$(sed '/^<!-- generated/,$d' docs/architecture.md)"
    echo '<!-- generated: `just fix` writes all from here on -->'
    printf '\n## Projects\n\n| Project | Responsible for |\n| --- | --- |\n'
    # Of each file, the first line with a letter in it, if that is a comment.
    awk '
        FNR == 1 { found = 0 }
        found || !/[[:alpha:]]/ { next }
        {
            found = 1
            name = FILENAME
            sub("/src/.*", "", name)
            text = ""
            if (match($0, /^ *("""|\/\*\*|\/\/!|\/\/|\*) */)) text = substr($0, RLENGTH + 1)
            sub(/ *("""|\*\/)$/, "", text)
            gsub(/\|/, "\\|", text)
            print "| `" name "` | " text " |"
        }
    ' py/*/src/*/__init__.py ts/*/src/index.ts rs/*/{,py/,wasm/}src/lib.rs /dev/null
    uses=$(
        uv workspace metadata --quiet --locked --preview-features workspace-metadata |
            jq -r '.members as $all | .resolution as $its | $all[]? | .path as $from | $its[.id].dependencies[].id as $id | $all[] | select(.id == $id) | "\($from) --> \(.path)"'
        jq -rn '[inputs | .path = (input_filename | rtrimstr("/package.json"))] as $all | $all[] as $from | $all[] | select($from.dependencies[.name]) | "\($from.path) --> \(.path)"' ts/*/package.json rs/*/wasm/package.json /dev/null
        # Without a crate, cargo fails.
        ! compgen -G "rs/*/Cargo.toml" > /dev/null || cargo metadata --quiet --locked --no-deps --format-version 1 |
            jq -r '.packages[] | (.manifest_path | rtrimstr("/Cargo.toml")) as $from | .dependencies[] | select(.path and .kind == null) | "\($from) --> \(.path)"'
    )
    # Mermaid cannot read a path with brackets in it.
    if [ -n "$uses" ]; then
        printf '\nWhat uses what:\n\n```mermaid\ngraph TD\n%s\n```\n' "$(sed "s|$PWD/||g; s|^|    |" <<< "$uses" | sort --unique)"
    fi

# Runs a command, and shows what it printed only if it fails, or with `JUST_VERBOSE=1`
[no-cd]
[no-exit-message]
[private]
[script]
quiet *command:
    [ -z "${JUST_VERBOSE:-}" ] || exec "$@"
    said=$(mktemp)
    trap 'cat "$said"; rm "$said"' EXIT
    trap 'exit 143' INT TERM # Shows what it has when someone stops it, such as a test that hangs.
    "$@" > "$said" 2>&1
    : > "$said"

# What CI runs on every change: `check`, `test` and `build`, and that each commit has no secret and a place in the changelog
ci: check && test build
    just quiet betterleaks git --redact --no-banner --log-level=warn .
    just quiet git-cliff --unreleased

# No dependency with a known vulnerability. CI runs it every day
audit:
    just quiet uv audit --locked --preview-features audit-command
    just quiet bun audit --audit-level=high
    just quiet just cargo deny --locked check advisories

# Whether tests show all that was agreed, by the results of the last `just test`. A release needs it
[private]
[script]
covered:
    ! compgen -G "docs/qms/*.md" > /dev/null || just quiet qms check --strict dist/tests/*.xml

# Writes the next version, read from the commits, into the changelog and the packages. `just release major` picks it
[script]
release bump="auto": test covered
    just quiet git-cliff --bump "$1" --output CHANGELOG.md
    version=$(RUST_LOG=warn git-cliff --bump "$1" --bumped-version | tr -d v)
    sed -i "s/^version = .*/version = \"$version\"/" Cargo.toml
    sed -i "s/version = \"[^\"]*\", path = /version = \"$version\", path = /" $(git ls-files 'rs/*Cargo.toml') Cargo.toml # A crate it uses, at the version they share.
    just quiet cargo update --workspace
    names=$(uv workspace list | paste --serial --delimiters '|')
    for manifest in $(git ls-files ':(glob)py/*/pyproject.toml'); do
        just quiet uv version --frozen --project "$(dirname "$manifest")" "$version"
        sed -i -E "s/^( +\"($names)(\[.*\])?)(==.*)?\"/\1==$version\"/" "$manifest" # A project it uses, at the version they share.
    done
    just quiet uv lock
    for manifest in $(git ls-files ':(glob)ts/*/package.json' 'rs/*/wasm/package.json'); do
        (cd "$(dirname "$manifest")" && just quiet bun pm pkg set version="$version")
    done
    just quiet bun install
    echo "Next: commit this and merge it. Then, on the merged commit: git tag -m v$version v$version && git push origin v$version"
