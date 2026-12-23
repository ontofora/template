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
- The tests cover at least 95% of the branches, and catch at least 80% of the mistakes mutmut plants (`just mutate`). Where a rule holds for any input, test it with hypothesis.
[% endif -%]
[% if 'ws-uv' in here %]
## Workspace

- Each project, a package or a service, is `packages/<name>`, with its own `pyproject.toml`, `src/` and `tests/`. The root's `pyproject.toml` and settings bring every check to all of them; a project's own names only what it alone needs.
- `copier copy <this template> packages/<name>` adds a project: answer yes to "in a workspace". A service first needs the `docker` layer at the root.
- A project may use another (`uv add --package <name> <other>`), but not a service, and not in a circle.
[% endif -%]
