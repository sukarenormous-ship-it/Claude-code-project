import { add, testOnly } from "../lib/math"
test("add", async () => {
  const { lazyThing } = await import("../lib/lazy")
  expect(add(1, 1) + testOnly()).toBe(5)
  expect(lazyThing()).toBe("lazy")
})
