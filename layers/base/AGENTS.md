# AGENTS.md

[= name =]: [= description =]

- People own every merge and every version tag: pushing `vX.Y.Z` releases.
- A new clone or worktree first needs `mise install && just setup`. Where `just` is not found, put `mise exec --` before a command, `git commit` too.
- `just` lists the commands. `just fix` rewrites, `just check` only reads, and `just ci` is what CI runs.
- `just check` lists every `NOTE:`, which a person left. Resolve one when it concerns your change, then delete it; never write one.
- Suppress a rule on its own line, with the reason.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog and the next version come from it.
- `mise.toml` and the manifests name tools without versions; the lock files hold them. What the project itself depends on keeps the range that `[= 'uv add' if 'py' in here else 'bun add' =]` writes, as whoever installs it does not get the lock.
[% if 'monorepo' in here %]
## Monorepo

- Each project is `<language>/<name>`, as `[= languages[0] =]/engine`. It names only what it alone needs: the root's manifest and settings bring every check to all of them.
- To add one: `uvx copier copy <the _src_path in .copier-answers.yml> <language>/<name>`, answering yes to "in a monorepo", then `just setup`. To remove one: `git rm -r <language>/<name>`, then `just setup`.
- To use another project: [% if 'py' in here %]`uv add --package <name> <other>`[% endif %][= ', or ' if 'py' in here and 'ts' in here else '' =][% if 'ts' in here %]`bun add <other>` in `ts/<name>`[% endif %]. Not a service, and not in a circle.
- A release publishes every project but those marked private ([% if 'py' in here %]the classifier `Private :: Do Not Upload`[% endif %][= ', ' if 'py' in here and 'ts' in here else '' =][% if 'ts' in here %]`"private": true`[% endif %]), which a published one cannot use. PyPI and npm have to trust `release.yml` for each new name.
[% endif -%]
[% if 'docker' in here %]
## Images

- `just build` builds each `Dockerfile` from the repository's root as `<project>:dev`, starts it, and waits until its `HEALTHCHECK` passes.
- A `Dockerfile` names its project: `LABEL project=<name>`.
- A base image is pinned by its digest.
[% endif -%]
[% if 'py' in here %]
## Python

- uv runs everything (`uv run`, `uv add`), never pip.
- `just test` fails on too little branch coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with hypothesis.
[% endif -%]
[% if 'ts' in here %]
## TypeScript

- bun runs everything (`bun run`, `bun add`), never npm or node. What is published runs in node too.
- A command is an executable `src/cli.ts`, named in `package.json` by `"bin": { "<command>": "./src/cli.ts" }` and in `exports`, as the build starts from those.
- `just test` fails on too little coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with fast-check.
[% endif %]
## This project

- What holds only here goes below.
