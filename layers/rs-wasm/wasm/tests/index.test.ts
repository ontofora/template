import { beforeAll, expect, test } from "bun:test";
import init, { greet } from "[= name =]";

beforeAll(async () => {
  await init();
});

test("greet", () => {
  expect(greet("Ada", true)).toBe("HELLO, ADA.");
  expect(greet("  ")).toBe("Hello, world.");
});
