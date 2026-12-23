# AGENTS.md

[= name =]: [= description =]

## Map

| Where | Holds |
| --- | --- |
[% if 'monorepo' in here %]
| [= languages | map('regex_replace', '^(.*)$', '`\\1/<name>/`') | join(', ') =] | the projects, by language |
[% else %]
| `src/`, `tests/` | the code, and its tests |
[% endif %]
| [docs/architecture.md](docs/architecture.md) | the parts, what each offers, and how to see what uses what: read it to find where a change belongs |
| [docs/glossary.md](docs/glossary.md) | the project's words: use them, and add one that the work brings up |
| [docs/conventions.md](docs/conventions.md) | how to design, name and write: read it before you do, and when you review |
| `justfile`, `prek.toml` | the commands, and the checks |

## Rules

- People own every merge and every version tag: pushing `vX.Y.Z` releases.
- A new clone or worktree first needs `mise install && just setup`. Where `just` is not found, put `mise exec --` before a command, `git commit` too.
- `just` lists the commands. `just fix` rewrites, `just check` only reads, and `just ci` is what CI runs.
- `just check` lists every `NOTE:`, which a person left. Resolve one when it concerns your change, then delete it; never write one.
- Where a rule does not fit, suppress it on that line alone, with the reason.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog and the next version come from it.
- `mise.toml` and the manifests name what they need without versions; the lock files hold them. Only what a published package depends on keeps the range that adding it writes, as whoever installs it does not get the lock.
[% if 'monorepo' in here %]

## Monorepo

- Each project is `<language>/<name>`, as `[= languages[0] =]/engine`. It names only what it alone needs: the root's manifest and settings bring every check to all of them.
- To add one: `uvx copier copy <the _src_path in .copier-answers.yml> <language>/<name>`, answering yes to "in a monorepo", then `just setup`. To remove one: `git rm -r <language>/<name>`, then `just setup`.
- One project may use another, but not a service, and not in a circle.
- A release publishes every project but the private ones, which a published one cannot use. Each new name first has to trust `release.yml`, as that file says.
[% endif %]
[% if 'docker' in here %]

## Images

- `just build` builds each `Dockerfile` from the repository's root as `<project>:dev`, starts it, and waits until its `HEALTHCHECK` passes.
- A `Dockerfile` names its project: `LABEL project=<name>`.
- A base image is pinned by its digest.
[% endif %]
[% if 'py' in here %]

## Python

- uv runs everything (`uv run`, `uv add`), never pip.
- `just test` fails on too little branch coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with hypothesis.
[% if 'monorepo' in here %]
- One project uses another through `uv add --package <name> <other>`. The classifier `Private :: Do Not Upload` makes one private.
[% endif %]
[% endif %]
[% if 'ts' in here %]

## TypeScript

- bun runs everything (`bun run`, `bun add`), never npm or node. What is published runs in node too.
- A command is an executable `src/cli.ts`, named in `package.json` by `"bin": { "<command>": "./src/cli.ts" }` and in `exports`, as the build starts from those.
- `just test` fails on too little coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with fast-check.
[% if 'monorepo' in here %]
- One project uses another through `bun add <other>` in `ts/<name>`. `"private": true` makes one private.
[% endif %]
[% endif %]
[% if 'rs' in here %]

## Rust

- cargo runs everything (`cargo run`, `cargo add`). To link, it needs a C compiler: `build-essential`, or Xcode's command line tools.
- `just test` fails on too little line coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with proptest.
[% if 'monorepo' in here %]
- One crate uses another through `cargo add --package <name> <other>`. `publish = false` makes one private.
- A crate's bindings are crates in its folder, `py/` and `wasm/`, which only convert: the work, and its tests, are in the crate. `py/<name>.pyi` has the types that Python sees, by hand.
- To add a binding: `uvx copier update` in the crate's folder. A service cannot use one yet, as no image has Rust.
[% endif %]
[% endif %]
