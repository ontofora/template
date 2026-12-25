---
status: active
because: need-stay-current
---

# One template, in layers

We make every project from one template in layers: `base` for all, then its kind, its languages and tools, and where it publishes, because one change then reaches every project that it concerns.

## Alternatives

- **A template per kind:** what they share would drift apart.
- **A template per layer:** a project would get an update from each, and no file could be shared between layers.

## Consequences

A file belongs to one layer. What another layer adds to it stands there behind a condition, which makes the shared files harder to read.
