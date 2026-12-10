---
type: dataset
access: here
markets: [crypto]
ideas: [I-088, I-097, I-100, I-114]
---
# OKX public API: funding rate history ราคา และ open interest

- **แหล่ง:** https://www.okx.com/api/v5/public/ (ฟรี ไม่ต้องใช้ key)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: funding-rate-history ตอบ 200)
- **ย้อนหลังได้แค่ไหน (ตรวจ 2026-12-10):** market/history-candles ของ BTC-USDT ราย 1 นาทีย้อนไปถึง 2020-01-01 (ครั้งละ 100 แท่ง ปีหนึ่งราว 5,300 คำขอ) · ไฟล์ trades รายวันที่ static.okx.com/cdn/okex/traderecords/trades/daily/ มีตั้งแต่ 2022 (2021-01-15 ตอบ 404) ไฟล์ BTC-USDT วันหนึ่งประมาณ 3.5 MB มีฝั่ง ราคา ขนาด และเวลาระดับมิลลิวินาที

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mentions ← [Crypto Carry](../../papers/cards/2026-schmeling-crypto-carry.md)
<!-- backlinks:end -->
