# The tests, and how much they cover. With arguments, only the tests they pick, without the coverage
test *args:
    just quiet bun test "${@:---coverage}"

# What a release publishes, in dist/
build:
    just quiet bun build --library --outdir dist/lib
    just quiet bun pm pack --cwd dist/lib --destination "$PWD/dist/ts"

# Whether the tests catch enough planted mistakes, where a run that times out counts as caught. Slow: CI runs it after a merge
mutate:
    bun --bun stryker run
