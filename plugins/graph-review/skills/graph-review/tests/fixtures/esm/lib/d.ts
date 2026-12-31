import type { C } from "./c"
import { cValue } from "./c"
export type D = { c?: C }
export function dValue() { return cValue() }
