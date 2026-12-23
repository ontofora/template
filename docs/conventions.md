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

| Concern | Python | TypeScript |
| --- | --- | --- |
| Packages and their lock | [uv](https://docs.astral.sh/uv/) | [bun](https://bun.com/docs) |
| Format and lint | [ruff](https://docs.astral.sh/ruff/) | bun |
| Types | [ty](https://docs.astral.sh/ty/) | bun |
| Dependencies: all declared, all used | [tach](https://docs.gauge.sh) | [knip](https://knip.dev) |
| Dead code | [vulture](https://github.com/jendrikseipp/vulture) | knip |
| Complexity of a function, at most 15 | [complexipy](https://rohaquinlop.github.io/complexipy/) | bun |
| Tests, in random order, covering 95% | [pytest](https://docs.pytest.org), of the branches | bun, of the lines and functions |
| Tests of a rule over any input | [hypothesis](https://hypothesis.readthedocs.io) | [fast-check](https://fast-check.dev) |
| Planted mistakes that the tests catch, at least 80% | [mutmut](https://mutmut.readthedocs.io) | [stryker](https://stryker-mutator.io) |
| Known vulnerabilities | uv | bun, from high |
| Documentation site | [Zensical](https://zensical.org) | |

## Versions

A manifest (`mise.toml`, `pyproject.toml`, `package.json`) names the tools and dependencies; its lock file holds their versions. A new project starts with the newest, and Renovate moves them from then on. Actions and base images have no lock file: the template pins them, and its updates move them.

Nothing younger than seven days gets in, as a compromised release is usually found by then.

## Workspaces

A workspace is one repository with several projects, which change and release together: they share one version and one tag. The root holds the checks, their settings and a lock file for each language. A project has its own source, tests and dependencies, in the folder of its language: `py/engine`, `ts/client`.

Projects that release on their own are better off in their own repositories.
