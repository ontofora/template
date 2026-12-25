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
