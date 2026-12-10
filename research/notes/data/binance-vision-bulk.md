---
type: dataset
access: here
markets: [crypto]
ideas: [I-078]
---
# Binance bulk data: ราคา funding rate และ metrics ของ futures ย้อนหลัง

- **แหล่ง:** https://data.binance.vision (ฟรี) ไฟล์ zip รายวันและรายเดือน: spot klines, USDⓈ-M futures klines, fundingRate, metrics (open interest และสัดส่วน long/short)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: klines, fundingRate, metrics ตอบ 200) · API สด api.binance.com และ fapi ตอบ 451 จึงใช้ได้แค่ไฟล์ย้อนหลัง

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mentions ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
<!-- backlinks:end -->
