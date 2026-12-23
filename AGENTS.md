# AGENTS.md

template: starts a project with its checks, tests, builds and releases in place, and keeps it up to date.

## Map

| Where | Holds |
| --- | --- |
| [docs/architecture.md](docs/architecture.md) | how this repository works, and how to change it |
| [docs/projects.md](docs/projects.md) | what its projects have in common |
| [docs/glossary.md](docs/glossary.md) | the words: use them, and add one that the work brings up |
| [layers/base/docs/conventions.md](layers/base/docs/conventions.md) | how to design, name and write, here as in the projects |
| `justfile` | the commands |

## Rules

- People own every merge and every version tag.
- Simple and elegant beats complete: document a known limit rather than build a guard against it.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog and the next version come from it.
- To run a rendered project's checks, commit it and clone it first: only a clone lacks what `.gitignore` hides.
- A `NOTE:` is a person's. Resolve one when it concerns your change, then delete it; never write one.
