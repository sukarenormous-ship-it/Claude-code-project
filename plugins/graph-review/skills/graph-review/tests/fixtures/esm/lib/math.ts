const helper = (x: number): number => x * 2
export function add(a: number, b: number): number { return helper(a) + b }
export const ONE = 1,
  TWO = 2
export const labels: Record<string, string> = { a: "x", b: "y" }
export type Shape = { w: number }
// export ที่ไม่มีใคร import และในไฟล์ก็ไม่ได้ใช้ → C2 warn
export function unusedExport() { return ONE }
// มีแต่เทสต์ที่เรียก → C2 info
export function testOnly() { return TWO }
