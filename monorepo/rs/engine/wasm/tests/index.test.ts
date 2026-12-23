import { beforeAll, expect, test } from "bun:test";
import init, { greet } from "engine";

beforeAll(async () => {
  await init();
});

test("greet", () => {
  expect(greet("Ada", true)).toBe("HELLO, ADA.");
  expect(greet("  ")).toBe("Hello, world.");
});
