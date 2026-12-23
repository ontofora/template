[% if not in_monorepo %]

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell[= ', and a C compiler for Rust to link with' if 'rs' in here else '' =]:

```sh
mise trust && mise install
just setup
just ci
```
[% endif %]
