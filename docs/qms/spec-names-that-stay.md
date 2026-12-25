---
status: active
because: req-update-keeps-edits
---

# Names that stay

The template never renames these, because something outside it has stored the name:

| Name | Stored by | A rename would |
| --- | --- | --- |
| a question in `copier.yml`, or one of its values | each project, in `.copier-answers.yml` | drop the project's answer at its next update, without an error |
| `release.yml` and its environments | PyPI, npm and crates.io, as what they trust | make the project's next release fail |
| the folders `py/`, `ts/` and `rs/` | each monorepo, with its projects in them | leave those projects outside its commands and checks |
