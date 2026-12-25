---
status: active
because: [need-stay-current, risk-update-breaks]
---

# We take the newest version, after seven days

We take the newest version of every tool and dependency once it is seven days old, because staying close to the newest keeps each step small, and a compromised release is usually found within days.

## Consequences

- A manifest names a tool or dependency, and its lock file holds the version. Renovate moves the lock.
- What a published package depends on also has a lowest version in its manifest, as its users do not get the lock.
- Actions and base images have no lock: the template pins them, and its updates move them.
- **Exceptions:** base images do not wait, as their registries give no date. Nor do releases of this template.
