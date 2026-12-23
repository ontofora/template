## Python

- uv runs everything (`uv run`, `uv add`), never pip.
- ruff formats and lints, ty checks types, complexipy caps how complex a function is, and tach
  holds imports to the dependencies declared. pytest covers at least 95% of the branches.
- The tests catch at least 80% of the mistakes mutmut plants: `just mutate-py`, then
  `uv run mutmut browse` in the project.
