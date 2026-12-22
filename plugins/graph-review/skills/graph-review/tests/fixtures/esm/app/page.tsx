import "./styles.css"
import { add, minus, labels, type Shape } from "@/lib"
import * as B from "../lib/b"
import { Button } from "../components/button"
import { dValue } from "@/lib/d"
import { useBroken } from "../lib/broken"

const fmt = (n: number) => n.toFixed(2)

export default function Page({ s }: { s: Shape }) {
  if (s.w > 1) {
    const fmt = "local"   // ชื่อซ้ำในบล็อกเดียว ไม่บัง fmt ข้างนอก
    console.log(fmt)
  }
  return (
    <div className="x">
      <p>don't break the parser</p>
      <Button label={fmt(add(1, 2))} />
      <span>{minus([1, 2]).last}{labels.a}{B.useA()}{dValue()}{useBroken()}</span>
    </div>
  )
}
