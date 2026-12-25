---
status: active
because: [need-agents-work-well, need-stay-current]
---

# Every project comes with qms

We put `qms` in `base`, for every project and without a question, because agents keep to a purpose only where it is written down, and a project that has to choose it later rarely does.

## Alternatives

**A question, with a layer of its own:** some 20 lines, and one more example to test. But the tools would be no less coupled: `qms` stays as independent, and a project can delete it either way. We can still add the question later, while a question can never be taken back (`spec-names-that-stay`).

## Consequences

- **One way:** the template uses `qms`. `qms` knows nothing of the template (though it is a product of it), and works in any repository with Markdown documents and test results.
- **No new command:** `just check` checks the documents, and a release needs them covered. People and agents call `qms` itself, as they do `git`.
- A project without documents notices nothing. One that wants no `qms` deletes it, and updates leave it out.
- TypeScript and Rust projects get Python too, about 210 MB.
