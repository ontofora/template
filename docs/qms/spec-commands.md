---
status: active
because: req-same-commands
---

# Commands

| Command | Does | In CI |
| --- | --- | --- |
| `just setup` | installs the dependencies and the git hooks | first |
| `just fix` | rewrites what a tool can, then does `check` | |
| `just check` | runs the checks in `prek.toml`, and lists the notes that people left | in `ci` |
| `just test` | runs the tests, and measures their coverage | in `ci` |
| `just build` | makes what a release publishes | in `ci` |
| `just ci` | `check`, `test` and `build`, and looks at every commit | on each pull request and merge |
| `just mutate` | shows whether the tests notice planted mistakes | after each merge or manually |
| `just audit` | looks for known vulnerabilities | every day |
| `just release` | writes the next version and its changelog, to merge and then tag | |

- **A name** is a verb for what someone wants done, never the name of a tool.
- **It fails** with an exit status other than 0.
- **A path narrows it:** `check`, `fix` and `test` take paths; in a monorepo, `build` and `mutate` too. Only without a path does `test` measure the coverage.
- **`JUST_VERBOSE=1`** before a command prints everything, as it comes. CI sets it.
