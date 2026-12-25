---
status: draft
because: [req-check-proven, req-design-checked]
---

# What the checks catch

In every project, as far as it has them:

| Catches | With |
| --- | --- |
| Broken TOML, YAML or JSON, conflict markers, large files | prek |
| Secrets, in files and in commits | betterleaks |
| Typos, broken Markdown | typos, rumdl |
| Wrong or unsafe workflows | arbitre, shellcheck |
| A commit on `main`, or without a place in the changelog | git hooks, git-cliff |
| An outdated end of `docs/architecture.md` | `just architecture` |
| Faulty documents, and tests that misspell one; before a release, uncovered ones | qms |
| Images that break good practice, or do not start | hadolint, `HEALTHCHECK` |

By language:

| Catches | Python | TypeScript | Rust |
| --- | --- | --- | --- |
| Faulty format, lint | ruff | bun | cargo, clippy |
| Wrong types | ty | bun | cargo |
| Lock files behind their manifest | uv | bun | cargo |
| Undeclared or unused dependencies | tach | knip | cargo |
| Dead code | vulture | knip | cargo |
| Use of a module that is not allowed | tach | | cargo, unless it is `pub` |
| Code for node that only runs in bun | | bun | |
| Imports in a circle | uv, between projects | bun | cargo, between crates |
| Public code without documentation | ruff | | cargo |
| Functions more complex than 15 | complexipy | bun | clippy |
| A rule that some input breaks | hypothesis | fast-check | proptest |
| Failing tests, or under 95% covered | pytest | bun | cargo-nextest, cargo-llvm-cov |
| Over 20% of planted mistakes missed | mutmut | stryker | cargo-mutants |
| Forbidden licences | | | cargo-deny |
| Known vulnerabilities | uv | bun, from high | cargo-deny |

## Background

Each tool's configuration links to its documentation. An empty cell is a gap: none of the project's tools checks it.
