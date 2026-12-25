# [= name =]
[% include "layers/badges.md" %]

[= description =]

## Use

```sh
cargo add [= name =]
```

```rust
use [= module =]::greet;

assert_eq!(greet("Ada", false), "Hello, Ada.");
```
[% if bindings %]

Also from [= '[Python](py/README.md)' if 'rs-py' in here else '' =][= ' and ' if bindings | length == 2 else '' =][= '[JavaScript](wasm/README.md)' if 'rs-wasm' in here else '' =].
[% endif %]
[% include "layers/setup.md" %]
