# Conventions

What every project from this template shares, whatever its language.

## Commands

The same [just](https://just.systems/man/en/) commands work in every project, and CI runs them too.

| When | Run | In CI |
| --- | --- | --- |
| After cloning | `just setup` | |
| While working | `just fix`, `just test` | |
| Before pushing | `just ci`: `check`, `history`, `test` and `build` | on every pull request and merge |
| When you doubt the tests | `just mutate` | after every merge |
| When you doubt the dependencies | `just audit` | every day |
| To release | `just release`, commit and merge it, then tag that commit `vX.Y.Z` | the tag publishes |

## Checks

`prek.toml` lists them. `just check` runs them on every file; the git hooks run them on what you commit, and check its message.

| Catches | With |
| --- | --- |
| Secrets, in files and in commits | [betterleaks](https://github.com/betterleaks/betterleaks) |
| Typos and broken Markdown | [typos](https://github.com/crate-ci/typos), [rumdl](https://rumdl.dev) |
| Wrong or unsafe workflows | [arbitre](https://github.com/jdx/arbitre), [shellcheck](https://www.shellcheck.net) |
| Commits that have no place in the changelog | [Conventional Commits](https://www.conventionalcommits.org), [git-cliff](https://git-cliff.org) |
| Images that break good practice, or do not start | [hadolint](https://github.com/hadolint/hadolint), the image's `HEALTHCHECK` |

For the rest, each language has its own tool:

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
| Planted mistakes that the tests catch, at least 80% | [mutmut](https://mutmut.readthedocs.io) |
| Known vulnerabilities | uv |
| Documentation site | [Zensical](https://zensical.org) |

## Versions

`mise.toml` and `pyproject.toml` name the tools and dependencies; `mise.lock` and `uv.lock` hold their versions. A new project starts with the newest, and Renovate moves them from then on. Actions and base images have no lock file: the template pins them, and its updates move them.

Nothing younger than seven days gets in, as a compromised release is usually found by then.

## Workspaces

Put projects in one repository when they change and release together: they share one version, one tag and one lock file per language. The root holds the checks and their settings. Each project is a folder in `packages/`, with its own source, tests and dependencies.

Projects that release on their own are better off in their own repositories.
