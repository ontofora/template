# AGENTS.md

[= name =]: [= description =]

- People own every merge.
- `just` lists the commands. `just fix` rewrites, `just check` only reads, and `just ci` is what CI runs.
- `just check` lists every `NOTE:`, which a person left. Resolve one when it concerns your change, then delete it; never write one.
- Suppress a rule on its own line, with the reason.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog and the next version come from it.
- `mise.toml` and the manifests name tools without versions; the lock files hold them.
[% if 'docker' in here %]
## Images

- `just build-docker` builds each `Dockerfile` from the repository's root as `<project>:dev`, starts it, and waits until its `HEALTHCHECK` passes.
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

- bun runs everything (`bun run`, `bun add`), never npm or node.
- `just test` fails on too little coverage, `just mutate` on too many planted mistakes missed. Where a rule holds for any input, test it with fast-check.
[% endif -%]
[% if 'workspace' in here %]
## Workspace

- Each project is `<language>/<name>`, as `py/engine`. It names only what it alone needs: the root's manifest and settings bring every check to all of them.
- To add a project: `uvx copier copy <the _src_path in .copier-answers.yml> <language>/<name>`, answering yes to "in a workspace", then `just setup`.
- A project may use another (`uv add --package <name> <other>`), but not a service, and not in a circle.
[% endif -%]
