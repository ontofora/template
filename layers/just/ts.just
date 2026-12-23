# The tests, and how much they cover. With arguments, only the tests they pick, without the coverage
test *args:
    bun test "${@:---coverage}"

# What a release publishes, in dist/
build:
    bun build --library --outdir dist/lib
    bun pm pack --cwd dist/lib --destination "$PWD/dist/ts"

# Whether the tests catch enough planted mistakes, where a run that times out counts as caught. Slow: CI runs it after a merge
mutate:
    bun --bun stryker run
