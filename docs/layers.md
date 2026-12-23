# Layers

A project is made of layers: `base`, its kind, the kind's languages and tools, and where it publishes.

| Path | Holds |
| --- | --- |
| `copier.yml` | the questions, and the kinds with their layers |
| `layers/<layer>/` | the files that a layer adds, laid out as in the project |
| the files directly in `layers/` | what several kinds share, through a link or an include |
| `render/` | a link to each layer's folder, named so that Copier follows it when the project has the layer |
| `tests/` | an example of each kind, and a violation for every check |

Each file belongs to one layer. What another layer adds to it stands in that file, behind `if '<layer>' in here`. So `layers/base/justfile` shows a command for every language, and a layer that only adds to other files, such as `docker`, has no folder.

## Make a change

`just render` writes the examples into `renders/`, to look at. `just test` takes seconds; `just test-projects` runs the examples' own checks, and takes a minute and docker. A pull request shows its examples on the branch `renders-pr-<number>`.

- A tool's configuration links to its official documentation.
- A new check comes with a violation it must catch, in `tests/violations.py`.
- Copier tasks and migrations are out: Renovate does not run them.

## Add a kind

Add one when a first project needs it.

1. A line in `kinds` in `copier.yml`.
2. Its files in `layers/<kind>/`, and a link in `render/`.
3. An example in `tests/project.py`, and a row in the README.

Its first project in a new language also brings that language's layer:

1. Its settings in `layers/<language>/`, a link in `render/`, and a choice in `languages` in `copier.yml`.
2. Its part of the files in `layers/base/`: the `justfile`, `prek.toml`, `mise.toml`, `.gitignore`, `AGENTS.md` and, to publish, `release.yml`.
3. A column in [Conventions](conventions.md#checks).

## Release

As in the projects: `just release`, then tag the merged commit. Each project then gets its pull request. A commit that drops or renames a file says so in its subject, as that loses a project's edits.
