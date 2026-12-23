# Architecture

A map to find where a change belongs, and what it touches. How a part works inside is told in that part.

## The parts

[% if 'monorepo' in here %]
| Project | Responsible for | Offers the others |
| --- | --- | --- |
| `[= languages[0] =]/<name>` | one thing, in one sentence | its interface: what they may use, and count on |
[% else %]
| Part | Responsible for | Offers the others |
| --- | --- | --- |
| `src/` | one thing, in one sentence | its interface: what they may use, and count on |
[% endif %]

## Across the parts

What no single part shows, such as the way of a request through them.

## What uses what

The tools read this from the code, so it is not written down here:

[% if 'py' in here %]
[% if 'monorepo' in here %]
- `uv tree --no-dev --depth 1`: the Python projects, and what each uses.
[% endif %]
- `uv run tach map`: the Python files, and what each imports. Once `tach.toml` has modules, `just check` holds them to what they may use, and `uv run tach show --mermaid -o -` draws them.
[% endif %]
[% if 'ts' in here %]
- `bun build src/index.ts --outdir dist/map --metafile-md=dist/map/modules.md`[= ', in a project' if 'monorepo' in here else '' =]: writes the TypeScript files, and what each imports, into `modules.md`.
[% endif %]
[% if 'rs' in here %]
- `cargo tree --workspace --depth 1 --edges normal`: [= 'the crates, and what each uses' if 'monorepo' in here else 'what the crate uses' =].
[% endif %]
