---
status: active
because: [need-start-right, need-stay-current]
---

# We use the template ourselves

We make our own tools, `qms` and `factory`, from the template, and hold this repository to the same conventions, commands and documents, because we only notice what is wrong with a rule when we work under it.

## Alternatives

**Render this repository from its own layers:** we tried it, and it works. But it added some 260 lines to save 35, and this repository would run a release behind its own layers.

## Consequences

What we learn in `qms` and `factory` (and anywhere else) becomes a change here, and returns to them as an update. This repository uses the files of its own layers, through symlinks, where they are the same.
