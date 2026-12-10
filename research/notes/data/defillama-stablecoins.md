---
type: dataset
access: here
markets: [crypto]
ideas: [I-082, I-084, I-101, I-105, I-106, I-108, I-109, I-118]
---
# DefiLlama: supply ของ stablecoin รายเหรียญและรายเชน (mint และ burn)

- **แหล่ง:** https://stablecoins.llama.fi (ฟรี)
- **ใครดึงได้:** ผู้ช่วย (ทดสอบดึงไฟล์จริงจาก environment นี้ 2026-12-10: /stablecoins ตอบ 200)
- **ย้อนหลังได้แค่ไหน (ตรวจ 2026-12-10):** /stablecoin/1 (USDT) มี supply รายวัน 3,299 วันตั้งแต่ 2017-11-29 ถึงวันนี้ พร้อมยอดแยกรายเชน (ไฟล์ JSON ประมาณ 22 MB) · ฟิลด์ `minted` เป็น 0 ทุกวัน การ mint สุทธิต้องคำนวณจากผลต่างของ `circulating` รายวัน ซึ่งรวมการย้ายข้ามเชนไว้ด้วย ต้องรวมทุกเชนก่อนหาผลต่าง

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- ยังไม่มี
<!-- backlinks:end -->
