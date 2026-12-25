---
status: draft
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
| `just ci` | `check`, `test` and `build`, and looks at every commit and at the documents that tests cite | on each pull request and merge |
| `just mutate` | shows whether the tests notice planted mistakes | on each pull request and merge |
| `just audit` | looks for known vulnerabilities | every day |
| `just release` | checks that `test` covers every active document, writes the next version and its changelog, and says what to do next | |

- **A name** says what someone wants done, never which tool does it.
- **It fails** with an exit status other than 0.
- **A path narrows it:** `check`, `fix` and `test` take paths; in a monorepo, `build` and `mutate` too. Only without a path does `test` measure the coverage.
- **`JUST_VERBOSE=1`** before a command shows what passes too. CI sets it.
