# Changelog

## [0.2.0] - 2026-12-25

### Added

- Write the end of docs/architecture.md from the code
- List what each Python module may use of the others
- [**breaking**] Drop the py-cli kind
- Print only what is wrong, unless JUST_VERBOSE is set
- Give every project qms, quicker checks and tests, and mutation testing on each pull request
- Show in the README whether CI passes, and the latest version

### Fixed

- *(ts)* A mutation score that starved test runs cannot raise
- *(py)* Let a pydantic validator have its cls
- Leave skills copied from upstream as they are
- A blank line between two recipes of a Python project
- Leave the agent skills as upstream wrote them
- Let Renovate move lock files, base images and all of the layers

## [0.1.0] - 2026-12-23

### Added

- Layers that make a project, and their tests (#1)
