# The tests, and how much they cover. With arguments, only the tests they pick, without the coverage
test *args:
    mkdir -p dist/tests # bun does not.
    just quiet bun test --parallel --reporter=junit --reporter-outfile=dist/tests/ts.xml "${@:---coverage}"

# What a release publishes, in dist/
build:
    just quiet bun build --library --outdir dist/lib
    just quiet bun pm pack --cwd dist/lib --destination "$PWD/dist/ts"

# Whether the tests catch enough planted mistakes, where a run that times out counts as caught.
mutate:
    bun --bun stryker run
