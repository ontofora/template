# engine

A demo.

```sh
bun add engine
```

```js
import init, { greet } from "engine";

await init(); // Once, before the first call.
greet("Ada"); // "Hello, Ada."
```
