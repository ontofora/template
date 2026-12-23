# template

Starts a project with every check in place, and keeps it up to date.

A project is made of **layers** that build on each other: pick `py-api`, and `py`, `docker` and `base` come along. [Copier](https://copier.readthedocs.io) renders it, and Renovate brings later changes as pull requests. [Look at the projects it makes](https://github.com/ontofora/template/tree/renders).

## Start a project

With [mise](https://mise.jdx.dev) and [uv](https://docs.astral.sh/uv/):

```sh
uvx copier copy https://github.com/ontofora/template.git my-project
cd my-project && git init && mise trust && mise install && just setup
git add --all && git commit -m "feat: start" && just ci
```

| Pick | For | With |
| --- | --- | --- |
| `py-pkg` | a Python package | `pypi` to publish it |
| `py-api` | a Python service, released as an image | `ghcr` to publish it |
| `ws-uv` | a workspace of Python projects | `docker` before it gets a service; `pypi`, `ghcr` |

A project joins a workspace with `copier copy … packages/<name>` there, answering yes to "in a workspace". `copier update --data 'layers=[py-pkg, pypi]'` adds a layer: name all that are picked.

## What an update does

Copier merges the template's change into the project's own edits. Read its pull request for three things:

- a line both changed comes between conflict markers, and the project's checks fail on them;
- a file the template dropped or renamed goes, with the edits made to it;
- an edit in one of several near-identical blocks can land in another.

## Write a layer

- A layer comes with the first project that needs it: a folder in `layers/`, laid out like the project it makes, a line in `copier.yml` that says what it builds on, and a link in `render/`.
- Each path belongs to one layer. What several layers write is joined from their `shared/` folders: `AGENTS.md`, `.gitignore`, `justfile`, `mise.toml`, `prek.toml` and the release workflow.
- A command for a verb of `base`'s justfile is named `<verb>-<layer>`, as `test-py`, and the verb runs it.
- Lock files hold versions, and the project's own Renovate moves them. An action or a base image has none, so it is pinned here and comes with an update.
- A tool's configuration links its official documentation.
- A new check comes with a violation it must catch, in `tests/violations.py`.
- No Copier tasks or migrations: the hosted Renovate does not run them.
- A release is a tag `vX.Y.Z`, one to a commit. It says which files it drops or renames.

`just` lists the commands. `just render` writes the examples into `renders/`.
