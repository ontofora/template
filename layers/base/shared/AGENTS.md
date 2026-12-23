# AGENTS.md

[= name =]: [= description =]

- People own every merge.
- `just` lists the commands. `just fix` rewrites, `just check` only reads, and `just ci` is what
  CI runs.
- Suppress a rule on its own line, with the reason.
- A commit message is a [Conventional Commit](https://www.conventionalcommits.org): the changelog
  and the next version come from it.
- `mise.toml` and the manifests name tools without versions; the lock files hold them.
