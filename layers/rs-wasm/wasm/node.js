// node cannot fetch a file, so it reads it here: `init()` then has nothing left to do.
import { readFileSync } from "node:fs";
import { initSync } from "./dist/index.js";

initSync({ module: readFileSync(new URL("./dist/index_bg.wasm", import.meta.url)) });

export * from "./dist/index.js";
export { default } from "./dist/index.js";
