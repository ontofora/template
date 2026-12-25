# The tests, and how much they cover. With arguments, only the tests they pick, without the coverage and those in the documentation
[script]
test *args:
    if [ $# -gt 0 ]; then
        set -- "${@/#tests\//--test=}" # How cargo names a file in tests/.
        just quiet cargo nextest run --locked "${@%.rs}"
        exit
    fi
    just quiet cargo llvm-cov nextest --no-clean --locked --no-tests=pass --fail-under-lines 95
    just quiet cargo test --locked --doc

# Whether a release can publish it, and its documentation, which docs.rs builds by itself
build:
    just quiet cargo publish --locked --dry-run --allow-dirty
    just quiet cargo doc --locked --no-deps --config 'build.warnings="deny"'

# Whether the tests catch enough planted mistakes.
[script]
mutate:
    just quiet cargo mutants --output target || [ $? -le 3 ] # 2 and 3: some were missed, or ran too long.
    jq --exit-status '.caught + .timeout >= 0.8 * (.total_mutants - .unviable) or error("below 80%")' target/mutants.out/outcomes.json > /dev/null
