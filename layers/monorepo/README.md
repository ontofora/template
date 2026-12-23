# [= name =]

[= description =]

Each project has its own folder, under its language: [= languages | map('regex_replace', '(.+)', '`\\1/<name>`') | join(', ') =]. The root holds what they share: the checks, their settings and the lock files. They have one version, and are released together.
[% include "layers/setup.md" %]

## Add or remove a project

- To add one, at the root: `uvx copier copy <the _src_path in .copier-answers.yml> <language>/<name>`, answering yes to "in a monorepo". Then `just setup`. Before its first release, its registry has to trust `release.yml`: the comments in that file say how.
- To remove one: `git rm -r <language>/<name>`, then `just setup`.
[% if 'rs' in here %]
- To let Python or JavaScript use a crate: `uvx copier update` in the crate's folder. A service cannot use such a binding yet, as no image has Rust.
[% endif %]
