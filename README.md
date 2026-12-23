# template

Starts a project with its checks, tests, builds and releases in place, and keeps it up to date.

[Look at the projects it makes](https://github.com/ontofora/template/tree/renders).

## Start a project

With [mise](https://mise.jdx.dev) and [uv](https://docs.astral.sh/uv/) installed:

```sh
uvx copier copy https://github.com/ontofora/template.git my-project
cd my-project && git init && mise trust && mise install && just setup
git add --all && git commit -m "feat: start" && just ci
```

[Copier](https://copier.readthedocs.io) asks which **layers** to put together. A layer brings along the ones it builds on.

| Pick | To make | Then, to publish it |
| --- | --- | --- |
| `py-pkg` | a Python package | `pypi` |
| `py-api` | a Python service, in an image | `ghcr` |
| `ws-uv` | a workspace: several Python projects in one repository. Add `docker` if one will be a service | `pypi`, `ghcr` |

If `mise install` stops at GitHub's rate limit, `export GITHUB_TOKEN=$(gh auth token)` first.

## Change it later

- **Add a layer:** `copier update --data 'layers=[py-pkg, pypi]'`, naming the old ones too.
- **Add a project to a workspace:** `copier copy https://github.com/ontofora/template.git packages/<name>`, answering yes to "in a workspace".
- **Take the template's changes:** Renovate opens a pull request for each release of the template. Copier has merged it with the project's own edits; look for three things:
    - conflict markers, where both changed a line (the checks fail on them);
    - a file the template dropped or renamed, which goes with the edits made to it;
    - an edit to one of several similar blocks, which can land in another.

## Read on

- [Conventions](docs/conventions.md): the commands, checks and versions of every project.
- [Layers](docs/layers.md): how this repository works, and how to add to it.
