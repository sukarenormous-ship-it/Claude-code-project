---
type: mechanism
---
# ข้อจำกัดของ arbitrage ทำให้ราคาสองที่แยกกันได้นาน

**ใครปิดช่องว่าง และทำไมปิดไม่หมด:** ราคาของสิ่งเดียวกันในสองที่ (สอง exchange, spot กับ perpetual, futures กับดัชนี) ควรเท่ากันถ้ามีคนซื้อที่ถูกขายที่แพง แต่ผู้ทำ arbitrage ติดเงื่อนไข เช่น ทุนและ margin ที่ต้องวางสองฝั่ง การโอนเงินข้ามประเทศ ค่าธรรมเนียม และความเสี่ยงที่ช่องว่างกว้างขึ้นก่อนแคบลง

**อะไรทำให้ราคากลับ:** กลไกผูกราคา เช่น funding ของ perpetual การส่งมอบเมื่อหมดอายุ หรือการสร้างและไถ่ถอนหน่วย ETF ช่องว่างแคบลงเมื่อข้อจำกัดคลายหรือเมื่อมีผู้ทำ arbitrage เข้ามาเพิ่ม

**ถ้าจริงต้องเห็น:** ช่องว่างกว้างขึ้นเมื่อทุนของผู้ทำ arbitrage ตึง (ช่วงที่ราคาวิ่งแรงหรือมีการบังคับปิดสถานะ) และแคบลงตามเวลาเมื่อตลาดมีผู้เล่นและเครื่องมือมากขึ้น

**หลักฐานในคลัง:** การ์ดที่ชี้มาที่โน้ตนี้อยู่ในลิงก์ย้อนกลับด้านล่าง ข้อความในโน้ตนี้เป็นการสังเคราะห์ของผู้ช่วยจากการ์ดเหล่านั้น

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mechanism ← [SET50 futures กับดัชนี SET50 ช่วง roll: basis ที่เบี่ยงจากค่ายุติธรรมเพราะคนต้องย้ายสัญญาพร้อมกัน](../../ideas/I-075.md)
- mechanism ← [Trading and Arbitrage in Cryptocurrency Markets](../../papers/cards/2019-makarov-crypto-arbitrage.md)
- mechanism ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
- mechanism ← [Same Shock, Same Assets, Different Microstructure: A Comparative Analysis of CeFi and DeFi Venue Performance During the October 10, 2025 Cryptocurrency Cascade](../../papers/cards/2026-lim-october-2025-liquidation-cascade.md)
<!-- backlinks:end -->
