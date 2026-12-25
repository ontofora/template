# @example/ts-pkg

[![ci](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/example/demo/actions/workflows/ci.yml)
[![npm](https://img.shields.io/npm/v/@example/ts-pkg)](https://www.npmjs.com/package/@example/ts-pkg)

A demo.

## Use

```sh
bun add @example/ts-pkg
```

```ts
import { greet } from "@example/ts-pkg";

greet("Ada"); // "Hello, Ada."
```

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell:

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.
