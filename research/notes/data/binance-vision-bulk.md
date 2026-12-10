---
type: dataset
access: here
markets: [crypto]
ideas: [I-078, I-079, I-081, I-082, I-083, I-084, I-085, I-086, I-087, I-088, I-090, I-091, I-093, I-094, I-095, I-096, I-097, I-098, I-100]
---
# Binance bulk data: ราคา funding rate และ metrics ของ futures ย้อนหลัง

- **แหล่ง:** https://data.binance.vision (ฟรี) ไฟล์ zip รายวันและรายเดือน: spot klines, USDⓈ-M futures klines, fundingRate, metrics (open interest และสัดส่วน long/short)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: klines, fundingRate, metrics ตอบ 200) · API สด api.binance.com และ fapi ตอบ 451 จึงใช้ได้แค่ไฟล์ย้อนหลัง

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mentions ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
<!-- backlinks:end -->
