# Architecture

The parts of this project, what each is responsible for, and what it uses. How a part works inside is told in that part.

[% if 'monorepo' in here %]
| Project | Responsible for | Uses |
| --- | --- | --- |
| `[= languages[0] =]/<name>` | one thing, in one sentence | the other projects it needs |
[% else %]
| Part | Responsible for | Uses |
| --- | --- | --- |
| `src/` | one thing, in one sentence | the other parts it needs |
[% endif %]
