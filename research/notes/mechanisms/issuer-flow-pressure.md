---
type: mechanism
---
# ผู้ออกหน่วยหรือผู้ถือ mandate ซื้อขายโดยไม่สนราคา

**ใครถูกบังคับ:** ผู้ที่ต้องซื้อหรือขายสินทรัพย์อ้างอิงเมื่อมีการออกหรือไถ่ถอนหน่วย เช่น ผู้ออก stablecoin ที่นำเงินไปซื้อเหรียญ ผู้ร่วมค้า (AP) ของ ETF ตอนสร้างหรือไถ่ถอนหน่วย บริษัทที่ออกหุ้นเพื่อซื้อ Bitcoin และโครงการที่ปลดล็อกเหรียญให้ผู้ถือที่อยากขาย

**อะไรทำให้ราคากลับ:** ถ้าแรงซื้อขายนี้ไม่ได้มาพร้อมข่าวพื้นฐาน ส่วนที่ราคาขยับเกินควรกลับเมื่อ flow หยุด ถ้า flow นั้นเกิดซ้ำเป็นรอบ ราคาอาจขยับล่วงหน้าตามที่ตลาดคาด

**ถ้าจริงต้องเห็น:** ราคาขยับตามขนาดของ flow ที่ไม่คาดคิด มากกว่า flow ที่คาดไว้แล้ว และส่วนหนึ่งกลับในวันถัดไป

**หลักฐานในคลัง:** การ์ดที่ชี้มาที่โน้ตนี้อยู่ในลิงก์ย้อนกลับด้านล่าง ข้อความในโน้ตนี้เป็นการสังเคราะห์ของผู้ช่วยจากการ์ดเหล่านั้น

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mechanism ← [ETF หุ้นไทยที่ซื้อขายในสหรัฐฯ: แรงซื้อขายช่วงที่ SET ปิดถูกส่งมาที่ราคาเปิด แล้วกลับตัวระหว่างวัน](../../ideas/I-015.md)
- mechanism ← [การ mint stablecoin หลังราคาลง: ทดสอบ push กับ pull ของ Griffin & Shams ซ้ำด้วย supply รายวันของ USDT และ USDC ช่วง 2019–2026](../../ideas/I-082.md)
- mechanism ← [ใต้ตัวเลขกลมหลังวัน mint ก้อนใหญ่: ทดสอบ discontinuity ของ Griffin & Shams ซ้ำกับ BTC ช่วงหลัง 2019](../../ideas/I-084.md)
- mechanism ← [spot bitcoin ETF คือการพิมพ์แบบใหม่: ผู้สร้างหน่วยซื้อ BTC ในหน้าต่างราคาอ้างอิงก่อนปิดตลาดหุ้นสหรัฐฯ ราคาถูกดันในหน้าต่างนั้นแล้วกลับข้ามคืน](../../ideas/I-085.md)
- mechanism ← [วัน USDT mint ก้อนใหญ่เป็นสัญญาณความต้องการที่ยังไหลเข้า: ราคา BTC ขึ้นต่อหลายวันเพราะคำสั่งซื้อที่ทยอยเข้า ไม่ใช่เพราะผู้ออกพยุงราคา](../../ideas/I-101.md)
- mechanism ← [mint เข้าคลังกับการโอนออกจากคลัง: แยกเหตุการณ์ของ Ante เป็นสองจังหวะ แล้วดูว่าราคา BTC ตอบสนองจังหวะไหน](../../ideas/I-104.md)
- mechanism ← [วัน burn และวันที่ราคาลงเท่ากันแต่ไม่มีการ mint: แยกผลของการ mint ออกจาก benchmark ที่ติดลบใน event study ของ Ante](../../ideas/I-105.md)
- mechanism ← [mint ที่เกิดตอนระบบโอนดอลลาร์ปิด: ใช้วันหยุด Fedwire แยกการ mint ที่มีเงินดอลลาร์เข้าจริงออกจากการ mint ล่วงหน้า](../../ideas/I-106.md)
- mechanism ← [USDe คือ cash and carry ที่ถูกบังคับให้ hedge: การ mint ของ Ethena กด premium ของ perpetual และการแลกคืนดันกลับ](../../ideas/I-108.md)
- mechanism ← [ราคา USDT ก่อนการ mint บอกว่าใครดึง: mint ที่ตามหลังราคาเหนือ peg คือ arbitrage ที่ตอบความต้องการ ส่วน mint ที่ peg คือการเตรียมสต็อก](../../ideas/I-109.md)
- mechanism ← [stablecoin ที่ mint ใหม่คือทุนของ arbitrageur: การ mint ก้อนใหญ่ตามหลัง carry สูง แล้ว carry หดลงโดยราคา spot ไม่ขึ้นตาม](../../ideas/I-118.md)
- mechanism ← [The Influence of Stablecoin Issuances on Cryptocurrency Markets](../../papers/cards/2020-ante-stablecoin-issuance.md)
- mechanism ← [Is Bitcoin Really Untethered?](../../papers/cards/2020-griffin-tether-bitcoin.md)
- mechanism ← [Spot Bitcoin ETF flows and Bitcoin returns: Timestamp alignment and asymmetric feedback](../../papers/cards/2026-fabus-etf-flows-timestamp.md)
- mechanism ← [Stablecoin Runs and the Centralization of Arbitrage](../../papers/cards/2026-ma-stablecoin-runs-arbitrage.md)
<!-- backlinks:end -->
