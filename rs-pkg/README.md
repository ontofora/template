# rs-pkg

[![ci](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/example/demo/actions/workflows/ci.yml)
[![crates.io](https://img.shields.io/crates/v/rs-pkg)](https://crates.io/crates/rs-pkg)

A demo.

## Use

```sh
cargo add rs-pkg
```

```rust
use rs_pkg::greet;

assert_eq!(greet("Ada", false), "Hello, Ada.");
```

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell, and a C compiler for Rust to link with (build-essential, or Xcode's command line tools):

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.
