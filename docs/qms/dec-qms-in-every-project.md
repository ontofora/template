---
status: active
because: [need-agents-work-well, need-stay-current]
---

# Every project comes with qms

We put `qms` in `base`, for every project and without a question, because agents keep to a purpose only where it is written down, and a project that has to choose it later rarely does.

## Alternatives

**A question:** it doubles what we have to test, to spare a project an empty folder.

## Consequences

- **One way:** the template uses `qms`. `qms` knows nothing of the template (though it is a product of it), and works in any repository with Markdown documents and test results.
- **No new command:** `just check` checks the documents, and a release needs them covered. People and agents call `qms` itself, as they do `git`.
- A project without documents notices nothing. One that wants no `qms` deletes it, and updates leave it out.
- TypeScript and Rust projects get Python too, about 210 MB.
