## Workspace

- Each project is `packages/<name>`, with its own `pyproject.toml`, `src/` and `tests/`. The tools
  and their settings are the root's, and cover them all.
- `copier copy <this template> packages/<name>` adds a project: answer yes to "in a workspace".
  A service first needs the `docker` layer at the root.
- A project may use another (`uv add --package <name> <other>`), but not a service, and not in a
  circle.
