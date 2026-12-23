[% if not in_workspace %]
## Work on it

```sh
mise trust && mise install
just setup
just ci
```
[% endif -%]
