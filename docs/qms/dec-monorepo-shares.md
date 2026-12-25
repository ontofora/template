---
status: active
because: [need-stay-current, need-agents-work-well]
---

# A monorepo has one of everything

We give a monorepo one version, one set of checks, and one glossary, conventions, architecture and `docs/qms/`, all at its root, because its projects change and release together.

## Alternatives

**Documents per project:** one word or rule would then have several homes, and a requirement that spans projects would have none.

## Consequences

- A folder such as `py/engine/` holds only what that project alone needs: its source, tests and dependencies.
- Tests of any project, in any language, can cite the same documents.
- A project that releases on its own is better off in its own repository.
- A document that outgrows one file becomes the index of a folder beside it, as `docs/glossary.md` of `docs/glossary/`.
