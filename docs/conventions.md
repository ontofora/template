# Conventions

What every project from this template has in common, whatever its language.

## Commands

The same [just](https://just.systems/man/en/) commands work in every project, and CI runs nothing else.

| When | Run | CI runs it |
| --- | --- | --- |
| After cloning | `just setup` | |
| While working | `just fix`, `just test` | |
| Before pushing | `just ci`: `check`, `history`, `test` and `build` | on every pull request |
| When the tests may be weak | `just mutate` | after every merge |
| | `just audit` | every day |
| To release | `just release` | publishes, once the version is tagged |

`just check` only reads, and is the one place that lists every check (`prek.toml`); the git hooks run the same list.

## Checks

| No project has | Because of |
| --- | --- |
| a secret, in a file or a commit | [betterleaks](https://github.com/betterleaks/betterleaks) |
| a typo, or broken Markdown | [typos](https://github.com/crate-ci/typos), [rumdl](https://rumdl.dev) |
| a wrong or unsafe workflow | [arbitre](https://github.com/jdx/arbitre), with [shellcheck](https://www.shellcheck.net) |
| a commit that the changelog cannot place | [Conventional Commits](https://www.conventionalcommits.org), with [git-cliff](https://git-cliff.org) |
| an image that breaks good practice, or does not start | [hadolint](https://github.com/hadolint/hadolint), and the image's own `HEALTHCHECK` |

Each language has its own tool for the same concerns:

| Concern | Python |
| --- | --- |
| Packages and their lock | [uv](https://docs.astral.sh/uv/) |
| Format and lint | [ruff](https://docs.astral.sh/ruff/), every rule |
| Types | [ty](https://docs.astral.sh/ty/) |
| Dependencies: all declared, all used | [tach](https://docs.gauge.sh) |
| Dead code | [vulture](https://github.com/jendrikseipp/vulture) |
| Complexity of a function, at most 15 | [complexipy](https://rohaquinlop.github.io/complexipy/) |
| Tests, in random order, covering 95% of the branches | [pytest](https://docs.pytest.org) |
| Tests of a rule over any input | [hypothesis](https://hypothesis.readthedocs.io) |
| Planted mistakes caught, at least 80% | [mutmut](https://mutmut.readthedocs.io) |
| Known vulnerabilities | uv |
| Documentation site | [Zensical](https://zensical.org) |

## Versions

`mise.toml` and `pyproject.toml` name what a project uses; `mise.lock` and `uv.lock` hold the exact versions. A new project so starts with the newest, and from then on its own Renovate moves them. Actions and base images have no lock file: the template pins them, and an update brings the next.

Nothing younger than seven days gets in, as a compromised release is usually found by then.

## Workspaces

A workspace has one language and one lock file. Its root holds the checks and their settings, for all its projects; each project is a folder in `packages/`, with only its own source, tests and dependencies. Projects in different languages are different repositories.
