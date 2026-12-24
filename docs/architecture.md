# Architecture

A project is made of layers: `base`, its kind, the kind's languages and tools, and where it publishes.

| Path | Holds |
| --- | --- |
| `copier.yml` | the questions, and the kinds with their layers |
| `layers/<layer>/` | the files that a layer adds, laid out as in the project |
| the files directly in `layers/` | what several layers share, through a link or an include |
| `render/` | a link to each layer's folder, named so that Copier follows it when the project has the layer |
| `tests/` | the examples (`project.py`), and a violation for every check (`violations.py`) |

Each file belongs to one layer. What another layer adds to it stands in that file, behind `[% if '<layer>' in here %]`: `git grep "'docker' in here"` shows all of them. So a layer that only adds to other files, such as `docker`, has no folder.

- `[% if %]` and `[% endif %]` stand on lines of their own, which leave nothing behind. The blank line that sets a part apart stands inside it, at its start.
- Projects add their own lines at the end of a file. So a layer's lines go above the common ones: at the end, an update would conflict.
- The commands that differ by language are in `layers/just/`: a file per language for a project of its own, and one for a monorepo. What writes the end of a project's `docs/architecture.md` is there too.

## Make a change

`just render` writes the examples into `renders/`, to look at. `just test` takes seconds; `just test-projects` runs the examples' own checks, and takes a few minutes and docker. A pull request shows its examples on the branch `renders-pr-<number>`.

- A tool's configuration links to its official documentation.
- A new check comes with a violation it must catch, in `tests/violations.py`.
- A recipe hands on its arguments as `"$@"`, never as `{{ args }}`, which a file name could turn into a command.
- Copier tasks and migrations are out: Renovate does not run them.

## Add a kind

Add one when a first project needs it.

1. A line in `kinds` in `copier.yml`.
2. Its files in `layers/<kind>/`, and a link in `render/`. Its manifest is a link too, to its language's in `layers/`: what only this kind needs goes in there.
3. In `tests/project.py`, an example and a project in `fill`. A row in the README.

The first kind in a new language also needs a layer for that language:

1. Its settings in `layers/<language>/`, a link in `render/`, and a choice in `languages` in `copier.yml`.
2. Its commands in `layers/just/`, and its part of what `git grep "'rs' in here"` shows.
3. Its manifest in `layers/`, with a link in `layers/monorepo/`.
4. A column in [Projects](projects.md#checks).

## Add a question

For what a project of any kind may have, such as a tool.

1. The question in `copier.yml`, with a default that changes nothing, and its layer in `here`.
2. Its part of the files in `layers/base/`. If it has files of its own, `layers/<layer>/` and a link in `render/`.
3. Its answer in the example `monorepo` in `tests/project.py`, and a violation for each check it brings.

## Not tried yet

The tests run rendered projects on Linux, but nothing has gone through these for real. Take a line out once a project has.

- A release to PyPI, npm, crates.io, `ghcr` or Pages.
- A pull request from Renovate, for a dependency or for the template.
- The wheels of a Python binding for macOS, Windows and Linux on ARM.
- Work on macOS.

## Names that stay

Projects and registries record these, and nothing can change them there. So never rename:

- a question in `copier.yml`, or one of its values: an update would drop the answer, without an error;
- `release.yml` and its environments, which PyPI, npm and crates.io trust;
- the folders `py/`, `ts/` and `rs/`.

## Release

As in the projects: `just release`, then tag the merged commit. Each project then gets its pull request. A commit that drops or renames a file says so in its subject, as that loses a project's edits.
