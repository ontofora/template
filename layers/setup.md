[% if not in_workspace %]
## Work on it

With [mise](https://mise.jdx.dev) installed:

```sh
mise trust && mise install
just setup
just ci
```
[% endif -%]
