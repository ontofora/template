# Runs a command, and shows what it printed only if it fails. `JUST_VERBOSE=1 just test` shows all, as it comes
[no-cd]
[no-exit-message]
[private]
[script("bash")]
quiet *command:
    [ -z "${JUST_VERBOSE:-}" ] || exec "$@"
    output=$("$@" 2>&1) || { status=$?; printf '%s\n' "$output"; exit "$status"; }
