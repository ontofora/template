# AGENTS.md

- People own every merge.
- Simple and elegant beats complete: document a known limit rather than build a guard against it.
- [docs/layers.md](docs/layers.md) says how this repository works; [docs/conventions.md](docs/conventions.md) what its projects have in common.
- `just check` and `just test` take seconds; `just test-projects` proves a change to a layer.
- To look at a change, `just render`. Test from a fresh clone, never in the rendered folder: an ignored file shows only there.
- Never write `NOTE:` - it is a flag humans write and adds nuance for agents.
