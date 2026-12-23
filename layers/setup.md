[% if not in_monorepo %]

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell[= ', and a C compiler for Rust to link with (build-essential, or Xcode\'s command line tools)' if 'rs' in here else '' =]:

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.
[% endif %]
