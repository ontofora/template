# Architecture

The parts, what each is responsible for, and how they work together: enough to find where a change belongs, and what else it touches. How a part works inside is told in its code and comments.

## The parts

| Project | Responsible for | Its interface |
| --- | --- | --- |
| `py/<name>` | One thing, in one sentence. Replace this row with the first real project. | the file that defines what others may use |

## Across the parts

What no single part shows, such as how a request goes through them. Replace this line with the first real one.

## What uses what

The tools read this from the code, so it is not written down here:

- `uv tree --no-dev --depth 1`: the Python projects, and what each uses.
- `uv run tach map`: the Python files, and what each imports. Once `tach.toml` has modules, `just check` holds them to what they may use, and `uv run tach show --mermaid -o -` draws them.
- `bun build src/index.ts --outdir dist/map --metafile-md=dist/map/modules.md`, in a project: then read "Full Module Graph" in `dist/map/modules.md`, for each file that `src/index.ts` reaches and what imports it.
- `cargo tree --workspace --depth 1 --edges normal`: the crates, and what each uses.
