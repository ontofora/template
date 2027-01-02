# How to work in this repository

monorepo: A demo.

## Map

| Where | Holds |
| --- | --- |
| `py/<name>/`, `ts/<name>/`, `rs/<name>/` | the projects, by language |
| `docs/glossary.md` | the project's ubiquitous language |
| `docs/architecture.md` | the projects, what each is responsible for, and what uses what |
| `docs/conventions.md` | how to write, and the project's own rules |
| `docs/qms/` | what was agreed about the product, and why: `qms --help` |
| `README.md` | how to set up, release, and add a project |
| `justfile`, `prek.toml` | the commands, and the checks |

## Rules

- People own every merge and every version tag: pushing `vX.Y.Z` [semver](https://semver.org/) releases.
- Use [Conventional Commit](https://www.conventionalcommits.org) messages: the changelog and the next version come from it.
- A new clone or worktree first needs `mise install && just setup`. Where `just` is not found, put `mise exec --` before a command.
- Use `just check` regularly, `just ci` before you push. `just fix` rewrites what a tool can, such as the end of `docs/architecture.md`.
- Commands print only what is wrong. A path narrows `check`, `test`, `build` and `mutate`, and `JUST_VERBOSE=1 just test` prints everything.
- `just check` lists every `NOTE:`, which a person left. Resolve one when it concerns your change, then delete it; never write one.
- Before you write a document in `docs/qms/`, or name a test after one: `qms guide`.
- Where a check is wrong about a line, suppress it on that line alone, with the reason.

## Monorepo

- A project's manifest names only what that project needs: the checks and their settings are at the root.
- One project may use another, but not a service.
- A release publishes every project that is not private. So a published project cannot use a private one.

## Python

- `uv add --raw <name>` leaves the version to `uv.lock`; add `--dev` for a tool. Leave `--raw` out for what a published package needs to run: its users do not get the lock file.
- Where a rule holds for any input, test it with hypothesis.
- One project uses another through `uv add --package <name> <other>`. The classifier `Private :: Do Not Upload` makes one private.

## TypeScript

- What is published runs in node too.
- A command is an executable `src/cli.ts`, named in `package.json` by `"bin": { "<command>": "./src/cli.ts" }` and in `exports`, as the build starts from those.
- After `bun add`, change the version it wrote to `latest` and run `bun install`: `bun.lock` holds it. Keep the version of what a published package needs to run: its users do not get the lock file.
- Where a rule holds for any input, test it with fast-check.
- One project uses another through `bun add <other>` in `ts/<name>`. `"private": true` makes one private.

## Rust

- Where a rule holds for any input, test it with proptest.
- One crate uses another through `cargo add --package <name> <other>`. `publish = false` makes one private.
- A crate's bindings are crates in its folder, `py/` and `wasm/`, which only convert: the work, and its tests, are in the crate. `py/<name>.pyi` has the types that Python sees, by hand.
