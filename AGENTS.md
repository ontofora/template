# AGENTS.md

template: starts a project with its checks, tests, builds and releases in place, and keeps it up to date.

## Map

| Where | Holds |
| --- | --- |
| `docs/architecture.md` | how this repository works, and how to change it |
| `docs/qms/` | what the template promises, and why: `qms --help`. What every project gets: [its commands](docs/qms/spec-commands.md) and [its checks](docs/qms/spec-checks.md) |
| `docs/glossary.md` | the words: use them, and add one that the work brings up |
| `layers/base/docs/conventions.md` | how to write, and the project's own rules, here as in the projects |
| `justfile`, `prek.toml` | the commands, and the checks |

## Rules

- People own every merge and every version tag.
- `just check` regularly, `just ci` before you push, and `just test-projects` too where a layer changed. Commands print only what is wrong: `JUST_VERBOSE=1 just test` prints everything.
- Before you write a document in `docs/qms/`, or name a test after one: `qms guide`.
- Simple and elegant beats complete: document a known limit rather than build a guard against it.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog and the next version come from it.
- To run a rendered project's checks, commit it and clone it first: only a clone lacks what `.gitignore` hides.
- A `NOTE:` is a person's. Resolve one when it concerns your change, then delete it; never write one.
