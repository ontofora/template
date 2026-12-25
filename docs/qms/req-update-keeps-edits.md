---
status: active
because: risk-update-breaks
---

# An update keeps the edits of a project

An update shall keep the lines that a project changed and the template did not, and leave alone the samples that the project started with.

## Background

An update is a pull request that Copier and Renovate make. Where both the template and project changed a line, it shows both, and a person or an agent settles it there. We build no guards around this: what keeps getting in the way, we fix in the template.
