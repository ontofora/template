# [= name =]

[= description =]

```sh
bun add [= name =]
```

```js
import init, { greet } from "[= name =]";

await init(); // Once, before the first call. In node, pass it the bytes of "[= name =]/wasm".
greet("Ada"); // "Hello, Ada."
```
