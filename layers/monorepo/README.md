# [= name =]

[= description =]

Each project is a folder in that of its language:[% if 'py' in here %] `py/`[% endif %][% if 'ts' in here %] `ts/`[% endif %]. The root holds what they share: the checks, their settings and the lock files.
[% include "layers/setup.md" -%]
