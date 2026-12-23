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

If `mise install` stops at GitHub's rate limit, `export GITHUB_TOKEN=$(gh auth token)` first.

Copier asks which layers to pick: one of the first three, and any that publish. A project joins a workspace with `copier copy … packages/<name>` there, answering yes to "in a workspace". `copier update --data 'layers=[py-pkg, pypi]'` adds a layer: name all that are picked.

## What each layer adds

| Layer | Adds | Brings along |
| --- | --- | --- |
| `py-pkg` | a Python package: source, tests, MIT licence, a documentation site ([Zensical](https://zensical.org)) | `py` |
| `py-api` | a Python service: a [FastAPI](https://fastapi.tiangolo.com) app, settings from the environment, traces ([Logfire](https://logfire.pydantic.dev)), a `Dockerfile` | `py`, `docker` |
| `ws-uv` | a workspace: one repository and one `uv.lock` for several Python projects | `py` |
| `pypi` | a release publishes the packages to PyPI | `py` |
| `ghcr` | a release publishes the images to GitHub's registry | `docker` |
| `py` | Python and its checks | `base` |
| `docker` | the checks of images | `base` |
| `base` | the commands (`justfile`), the git hooks, the workflows for CI, every night and a release, and Renovate | |

The checks they bring, and what runs each:

| Layer | Check | Tool | Runs in |
| --- | --- | --- | --- |
| `base` | Files parse, and hold no conflict markers | [prek](https://prek.j178.dev), which also runs the other hooks | `just check` |
| `base` | No secrets, in the files or in any commit | [betterleaks](https://github.com/betterleaks/betterleaks) | `just check`, `just history` |
| `base` | Markdown is well formed | [rumdl](https://rumdl.dev) | `just check` |
| `base` | Workflows and their scripts are correct and safe | [arbitre](https://github.com/jdx/arbitre), [shellcheck](https://www.shellcheck.net) | `just check` |
| `base` | Commit messages are Conventional Commits, so the changelog writes itself | prek, [git-cliff](https://git-cliff.org) | on commit, `just history` |
| `docker` | Dockerfiles follow good practice | [hadolint](https://github.com/hadolint/hadolint) | `just check` |
| `docker` | Each image starts and becomes healthy | docker | `just build` |
| `py` | Format and lint, every rule | [ruff](https://docs.astral.sh/ruff/) | `just check` |
| `py` | Types | [ty](https://docs.astral.sh/ty/) | `just check` |
| `py` | A package imports what it declares, no more and no less | [tach](https://docs.gauge.sh) | `just check` |
| `py` | Complexity of a function, at most 15 | [complexipy](https://rohaquinlop.github.io/complexipy/) | `just check` |
| `py` | Tests cover at least 95% of the branches | [pytest](https://docs.pytest.org) with coverage | `just test` |
| `py` | Tests catch at least 80% of planted mistakes | [mutmut](https://mutmut.readthedocs.io) | `just mutate`, every night |
| `py` | No dependency with a known vulnerability | [uv](https://docs.astral.sh/uv/) | `just audit`, every night |
| `ws-uv` | No project uses a service, or another one in a circle | pytest | `just test` |

`just ci` runs all but the nightly ones.

## What is in a workspace

A new workspace has no projects yet: each `copier copy … packages/<name>` adds one. Pick `docker` with `ws-uv` if one of them will be a service. A project there has its own source, tests and `pyproject.toml`; the root has the checks and their settings, which cover every project. So `mutmut` is in the root's dev dependencies, and a project's own hold only what it alone needs.

The folder is `packages/` for packages and services alike, as in the documentation of uv and bun ("member" is the word for what is in it). It is for one language: uv refuses a folder in `packages/` without a `pyproject.toml`. Projects in several languages each get a repository.

## Versions and updates

A manifest (`mise.toml`, `pyproject.toml`) names a tool; its lock file (`mise.lock`, `uv.lock`) holds the exact version, and CI fails when the two disagree. So a new project starts with the newest versions, and everyone who clones it gets the same ones.

| What moves | In a project | Here |
| --- | --- | --- |
| Tools in `mise.lock` | its own Renovate, a pull request each | the same, for this repository's tools |
| Packages in `uv.lock` | its own Renovate, all in one pull request a week; one with a lower bound, as `uv add` writes, gets its own | the same |
| GitHub actions and base images, which no lock file holds | an update of the template | Renovate, in `layers/` |
| The template's files | Renovate, on each release of the template | a pull request by a person |

Nothing newer than seven days gets in, as a compromised release is usually caught by then: mise and uv hold it back themselves, and Renovate does for the rest. Only the template's own releases skip the wait. The versions a project has are never the template's concern: a new release can break a new project without a change here, which is why CI here also runs weekly.

## What an update does

Copier merges the template's change into the project's own edits. Read its pull request for three things:

- a line both changed comes between conflict markers, and the project's checks fail on them;
- a file the template dropped or renamed goes, with the edits made to it;
- an edit in one of several near-identical blocks can land in another.

## Write a layer

- A layer comes with the first project that needs it. It is a line in `copier.yml` that says what it adds and builds on, and rows in the tables above. If it has files of its own, they are a folder in `layers/`, laid out like the project it makes, with a link in `render/`.
- Each path belongs to one layer. What another layer adds to it stands there behind `if '<layer>' in here`, as in `base`'s `justfile`, `mise.toml` and `prek.toml`.
- A layer adds its commands to the verbs of the `justfile` (`setup`, `test`, `build`, …), so every project has the same ones.
- An action or a base image is pinned here, by its digest.
- A tool's configuration file links to its official documentation.
- A new check comes with a violation it must catch, in `tests/violations.py`.
- No Copier tasks or migrations: the hosted Renovate does not run them.

`just` lists the commands. `just render` writes the examples into `renders/`. A pull request shows them on the branch `renders-pr-<its number>`, to compare with `renders`, which follows `main`.

## Release

As in the projects: commits are Conventional Commits, and `just release` writes the next version into `CHANGELOG.md`. Commit that, and tag the merged commit `vX.Y.Z`, never two tags on one commit. Projects get their update from the tag, so the subject of a commit that drops or renames a file says so.
