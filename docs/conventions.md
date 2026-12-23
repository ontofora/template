# Conventions

What every project from this template shares, whatever its language.

## Commands

The same [just](https://just.systems/man/en/) commands work in every project, and CI runs them too.

| When | Run | In CI |
| --- | --- | --- |
| After cloning | `just setup` | |
| While working | `just fix`, `just test` | |
| Before pushing | `just ci`: `check`, `test`, `build`, and a look at every commit | on every pull request and merge |
| When you doubt the tests | `just mutate` | after every merge |
| When you doubt the dependencies | `just audit` | every day |
| To release | `just release`, commit and merge it, then tag that commit `vX.Y.Z` | the tag publishes |

A path narrows a command: `just check README.md`, `just test tests/test_a.py`, or in a monorepo `just build py/engine`. Without one, it covers everything; only then does `just test` measure the coverage.

## Where to read

| In each repository | Holds |
| --- | --- |
| `README.md` | what it is, and how to use it |
| `AGENTS.md` | a map, and the rules an agent needs every time |
| `docs/architecture.md` | the parts, what each is responsible for and offers, and the commands that show what uses what |
| `docs/glossary.md` | the project's words |
| `docs/conventions.md` | how to design, name and write, as far as no check can tell. It grows with the repository, and reviews go by it |

## Checks

`prek.toml` lists them. `just check` runs them on every file; the git hooks run them on what you commit, and check its message.

| Catches | With |
| --- | --- |
| Secrets, in files and in commits | [betterleaks](https://github.com/betterleaks/betterleaks) |
| Typos and broken Markdown | [typos](https://github.com/crate-ci/typos), [rumdl](https://rumdl.dev) |
| Wrong or unsafe workflows | [arbitre](https://github.com/jdx/arbitre), [shellcheck](https://www.shellcheck.net) |
| Commits that have no place in the changelog | [Conventional Commits](https://www.conventionalcommits.org), [git-cliff](https://git-cliff.org) |
| Commits made on `main`, which only a merge changes | a git hook |
| Images that break good practice, or do not start | [hadolint](https://github.com/hadolint/hadolint), the image's `HEALTHCHECK` |

For the rest, each language has its own tool:

| Concern | Python | TypeScript | Rust |
| --- | --- | --- | --- |
| Packages and their lock | [uv](https://docs.astral.sh/uv/) | [bun](https://bun.com/docs) | [cargo](https://doc.rust-lang.org/cargo/) |
| Format and lint | [ruff](https://docs.astral.sh/ruff/) | bun | cargo, with [clippy](https://doc.rust-lang.org/clippy/) |
| Types | [ty](https://docs.astral.sh/ty/) | bun | cargo |
| Dependencies: all declared, all used | [tach](https://docs.gauge.sh) | [knip](https://knip.dev) | cargo |
| Dead code | [vulture](https://github.com/jendrikseipp/vulture) | knip | cargo |
| Modules use only what they may of each other, once declared | tach | bun, by a rule in `bunfig.toml` | cargo |
| No import in a circle | | bun | cargo, between crates |
| Documentation of what is public | ruff | | cargo |
| Complexity of a function, at most 15 | [complexipy](https://rohaquinlop.github.io/complexipy/) | bun | clippy |
| Tests, covering 95% | [pytest](https://docs.pytest.org), of the branches | bun, of the lines and functions | [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov), of the lines |
| Tests of a rule over any input | [hypothesis](https://hypothesis.readthedocs.io) | [fast-check](https://fast-check.dev) | [proptest](https://proptest-rs.github.io/proptest/) |
| Planted mistakes that the tests catch, at least 80% | [mutmut](https://mutmut.readthedocs.io) | [stryker](https://stryker-mutator.io) | [cargo-mutants](https://mutants.rs) |
| Licences | | | [cargo-deny](https://embarkstudios.github.io/cargo-deny/) |
| Known vulnerabilities | uv | bun, from high | cargo-deny |
| Documentation site | [Zensical](https://zensical.org) | | docs.rs |

## Versions

A manifest (`mise.toml`, `pyproject.toml`, `package.json`, `Cargo.toml`) names the tools and dependencies; its lock file holds their versions. A new project starts with the newest, and Renovate moves them from then on. What a published package depends on also has a lowest version in the manifest, as whoever installs it does not get the lock. Actions and base images have no lock file: the template pins them, and its updates move them.

Nothing younger than seven days gets in, as a compromised release is usually found by then.

## Monorepos

A monorepo is one repository with several projects that change and release together: one version, one tag.

| At the root | Holds |
| --- | --- |
| `py/<name>/` | a Python project, with its own source, tests and dependencies |
| `ts/<name>/` | a TypeScript project, likewise |
| `rs/<name>/` | a Rust crate, likewise; with its bindings, if any, in `py/` and `wasm/` inside it |
| `uv.lock`, `bun.lock`, `Cargo.lock` | the versions of all projects in that language |
| everything else | the checks and their settings, for all projects |

Each language has its own tools, and the commands bring them together: `just test` runs the tests of all, `just test rs/engine` those of a crate and its bindings.

A binding makes a crate a package in another language: `rs/engine/py` is on PyPI, `rs/engine/wasm` on npm, and the projects in `py/` and `ts/` use it as any other.

Projects that release on their own are better off in their own repositories.
