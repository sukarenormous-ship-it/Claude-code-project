---
type: dataset
access: here
markets: [crypto]
ideas: [I-095, I-102, I-115, I-116, I-117]
---
# Deribit public API: futures และ options ของ BTC และ ETH (basis, implied vol, วันหมดอายุ)

- **แหล่ง:** https://www.deribit.com/api/v2/public/ (ฟรี)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: get_book_summary_by_currency ตอบ 200) ข้อมูลย้อนหลังของ options ละเอียดน้อย ยังไม่ได้ตรวจ
- **ย้อนหลังได้แค่ไหน (ตรวจ 2026-12-10):** get_delivery_prices ให้ราคาชำระรายวันของดัชนี btc_usd 2,694 วัน (เก่าสุดที่ลองคือ 2021-06-18 ที่ offset 2000) · get_instruments แบบ expired=true คืนแค่สัญญาที่เพิ่งหมดอายุวันก่อน · get_last_settlements_by_currency ตอบ method_switched_off_by_admin · ประวัติการซื้อขายจาก history.deribit.com คืนรายการว่างทุกช่วงที่ลอง · สรุป: **open interest ตาม strike ย้อนหลังไม่มีให้ดึงฟรีจากที่นี่** ที่ได้คือวันหมดอายุ (คำนวณจากกติกา: ทุกวันศุกร์ 08:00 UTC รายเดือนคือศุกร์สุดท้ายของเดือน) และราคาชำระ ถ้าต้องการ open interest ย้อนหลังต้องเป็นข้อมูลซื้อ (เช่น Tardis, Amberdata) ยังไม่ได้ตรวจราคา

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mentions ← [Crypto Carry](../../papers/cards/2026-schmeling-crypto-carry.md)
<!-- backlinks:end -->
