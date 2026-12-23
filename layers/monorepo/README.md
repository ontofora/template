# [= name =]

[= description =]

Each project has its own folder, under its language: [= languages | map('regex_replace', '(.+)', '`\\1/<name>`') | join(', ') =]. The root holds what they share: the checks, their settings and the lock files. They have one version, and are released together.
[% include "layers/setup.md" -%]
