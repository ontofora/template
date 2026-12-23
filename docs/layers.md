# Layers

A layer is one reason for a project to have certain files: a language, a kind of project, a place to publish.

| Path | Holds |
| --- | --- |
| `copier.yml` | the questions, and every layer with what it builds on |
| `layers/<layer>/` | the layer's files, laid out as in the project |
| `render/` | a link to each of those folders, which Copier follows when the project has the layer |
| `tests/` | the example projects, and a violation for every check |

A file belongs to one layer. When another layer adds to it, the addition stands in that file, behind `if '<layer>' in here`: `layers/base/justfile` shows every language's part of a command.

## Change a layer

`just render` writes the example projects into `renders/`, to look at. `just test` takes seconds; `just test-projects` runs the examples' own checks, and takes a minute and docker. A pull request shows its examples on the branch `renders-pr-<number>`.

- A tool's configuration links to its official documentation.
- A new check comes with a violation it must catch, in `tests/violations.py`.
- Copier tasks and migrations are out: Renovate does not run them.

## Add a layer

Add one when a first project needs it.

1. Add it to `catalog` in `copier.yml`.
2. Put its files in `layers/<layer>/`, and link that folder in `render/`. A layer that only adds to other files needs neither.
3. For a language, fill in the commands of `layers/base/justfile` and a column in [Conventions](conventions.md#checks).
4. Add an example to `tests/project.py`.

## Release

`just release` writes the next version into `CHANGELOG.md`. Commit it, and tag the merged commit `vX.Y.Z`: each project then gets its pull request. A commit that drops or renames a file says so in its subject, as those lose a project's edits.
