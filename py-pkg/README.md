# py-pkg

[![ci](https://github.com/example/demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/example/demo/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/py-pkg)](https://pypi.org/project/py-pkg/)

A demo.

## Use

```sh
uv add py-pkg
```

```python
from py_pkg import greet

greet("Ada")  # "Hello, Ada."
```

## Work on it

With [mise](https://mise.jdx.dev/getting-started.html) activated in your shell:

```sh
mise trust && mise install
just setup
just ci
```

To release, run `just release`: it says what comes next. Before the first release, read the comments in `.github/workflows/release.yml`: a registry may have to trust this repository.
