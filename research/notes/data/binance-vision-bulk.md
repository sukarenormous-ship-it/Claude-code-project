---
type: dataset
access: here
markets: [crypto]
ideas: [I-078, I-079, I-081, I-082, I-083, I-084, I-085, I-086, I-087, I-088, I-090, I-091, I-093, I-094, I-095, I-096, I-097, I-098, I-100, I-101, I-102, I-103, I-104, I-105, I-106, I-107, I-108, I-109, I-110, I-111, I-112, I-113, I-114, I-115, I-116, I-117, I-118]
---
# Binance bulk data: ราคา funding rate และ metrics ของ futures ย้อนหลัง

- **แหล่ง:** https://data.binance.vision (ฟรี) ไฟล์ zip รายวันและรายเดือน: spot klines, USDⓈ-M futures klines, fundingRate, metrics (open interest และสัดส่วน long/short)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: klines, fundingRate, metrics ตอบ 200) · API สด api.binance.com และ fapi ตอบ 451 จึงใช้ได้แค่ไฟล์ย้อนหลัง
- **ย้อนหลังได้แค่ไหน (ตรวจ 2026-12-10):** USDⓈ-M futures klines และ fundingRate ของ BTCUSDT เริ่ม 2020-01 (2019-12 ตอบ 404) · metrics มีเฉพาะไฟล์รายวัน เริ่ม 2020-09-01 ช่วงแรกเป็นราย 5 นาทีแต่มีแถวซ้ำ (577 แถวต่อวัน ปี 2021 เหลือ 289) ไม่มีไฟล์รายเดือน · มี premiumIndexKlines (premium ราย 1 นาทีและ 1 ชั่วโมง) ไม่ต้องคำนวณ premium เอง · spot มี klines 1 วินาที
- **ขนาดไฟล์ zip ต่อเดือน (ตรวจ 2026-12-10):** klines 1h ประมาณ 40 KB · klines 1m ประมาณ 2 MB · premiumIndexKlines 1m ประมาณ 0.9 MB · spot klines 1s ของ BTCUSDT 84 MB · aggTrades ของ BTCUSDT spot 0.4–0.6 GB, perpetual 0.5–1.0 GB, ETHUSDT perpetual 0.4 GB, SOLUSDT spot 0.14 GB, ADAUSDT และ DOGEUSDT spot 0.05 GB · metrics รายวันประมาณ 12 KB ต่อวันต่อเหรียญ (ไฟล์ละครั้ง จึงเป็นหลายพันคำขอ) · ดิสก์ของ session มีราว 60 GB งานที่ใช้ aggTrades ต้องดึงทีละไฟล์ สรุปผล แล้วลบ

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- mentions ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
- mentions ← [Crypto Carry](../../papers/cards/2026-schmeling-crypto-carry.md)
<!-- backlinks:end -->
