export function sub(xs: number[]) {
  const last = xs.at(-1)!/2   // non-null แล้วหาร ไม่ใช่ regex
  return { last, first: xs[0] }
}
export function after() { return 1 }
