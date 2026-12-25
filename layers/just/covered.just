# What the last `just test` shows of docs/qms/: fails where a test cites what does not exist, and with `--strict` on what is not covered
[private]
[script]
covered *args:
    shopt -s nullglob # Before the first test there are no results.
    just quiet qms check "$@" dist/tests/*.xml
