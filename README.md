# template

[![ci](https://github.com/ontofora/template/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ontofora/template/actions/workflows/ci.yml)

Starts a project with its checks, tests, builds and releases in place, consistently applied, per best-practices, and keeps it up to date. It is for whoever wants a project to be reliable and disciplined from its first commit. [Look at the projects it makes on the `renders` branch](https://github.com/ontofora/template/tree/renders).

## Start a project

With [uv](https://docs.astral.sh/uv/) installed, and [mise](https://mise.jdx.dev/getting-started.html) activated in your shell:

```sh
uvx copier copy https://github.com/ontofora/template.git my-project
cd my-project && git init -b main && mise trust && mise install && just setup && just fix
git add --all && git commit -m "feat: start" && just ci
```

[Copier](https://copier.readthedocs.io) asks what kind of project it is, and where a release publishes it, if anywhere:

| Kind | Makes | Publishes to |
| --- | --- | --- |
| `py-pkg` | a Python package, for other projects to import | `pypi`, and its documentation to `pages` |
| `py-api` | a Python [FastAPI](https://fastapi.tiangolo.com/) service, in an image | `ghcr`, GitHub's registry of images |
| `ts-pkg` | a TypeScript package, for other projects to import | `npm` |
| `rs-pkg` | a Rust package, for other projects to use | `crates-io` |
| `monorepo` | several of these in one repository, in one or more languages | `pypi`, `npm`, `crates-io` and `ghcr` |

- **Several packages that release together** are a [monorepo](docs/qms/dec-monorepo-shares.md). So is a Rust package with py/wasm bindings.
- **Before the first release**, each registry has to trust the repository. The comments in `.github/workflows/release.yml` say how. npm and crates.io want a first version published by hand.
- **macOS** is untried: the commands count on GNU's `sed`, `cut`, `paste` and `xargs`, and on `flock`.
- **If `mise install` stops at GitHub's rate limit**, `export GITHUB_TOKEN=$(gh auth token)` first.

## Change it later

- **Add a project to a monorepo:** at its root, `uvx copier copy https://github.com/ontofora/template.git <language>/<name>`, as `py/engine`, answering yes to "in a monorepo". Then `just setup && just fix`.
- **Change an answer**, to publish it after all or to add a language or a binding: `uvx copier update`, which asks again.
- **Get the template's changes:** with the [Renovate app](https://github.com/apps/renovate) on the repository, each release of the template arrives as a pull request, merged with the project's own edits. Look for:
  - a new tool or dependency: the checks fail until you run `mise install && just setup && just fix` and commit what that writes;
  - conflict markers, where both changed a line: the checks fail on them;
  - a file the template dropped or renamed, which goes with the edits made to it;
  - an edit to one of several similar blocks, which can land in another.

## Licence

This repository is under the [AGPL](LICENSE). A project made with it is not: it is yours, and starts under the MIT License. For another one, replace the project's `LICENSE` and the `license` in its package files: updates keep that.

## Read on

- [Glossary](docs/glossary.md): the ubiquitous language used in this repo.
- [Commands](docs/qms/spec-commands.md), [checks](docs/qms/spec-checks.md) and [versions](docs/qms/dec-newest-after-seven-days.md): what every project shares.
- [`docs/qms/`](docs/qms): what the template promises, and why.
- [Architecture](docs/architecture.md): how this repository works, and how to change it.
