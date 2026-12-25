# monorepo

[![ci](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/example/demo/actions/workflows/ci.yml)

A demo.

Each project has its own folder, under its language: `py/<name>`, `ts/<name>`, `rs/<name>`. The root holds what they share: the checks, their settings and the lock files. They have one version, and are released together.

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell, and a C compiler for Rust to link with (build-essential, or Xcode's command line tools):

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.

## Add a project

- At the root: `uvx copier copy <the _src_path in .copier-answers.yml> <language>/<name>`, answering yes to "in a monorepo". Then `just setup && just fix`. Before its first release, its registry has to trust `release.yml`: the comments in that file say how.
- To let Python or JavaScript use a crate: `uvx copier update` in the crate's folder. A service cannot use such a binding yet, as no image has Rust.
