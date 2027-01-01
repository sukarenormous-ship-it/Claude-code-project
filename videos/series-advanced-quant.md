# ร่างแผนชุด advanced quant trading: 5 ช่วง, คลิปยาว 10 ตอน, Short 10 ตอน

ร่าง 1 ม.ค. 2027 ยังไม่อนุมัติ · เจ้าของช่อง: "ถ้าผมจะทำ advance quant trading ต้องเพิ่มเนื้อหาอะไร"
ชุดนี้คลิปยาวเป็นหลัก Short หยิบคำถามเดียวที่คนทั่วไปสงสัยมาเปิดทาง · คนเล่าไม่บอกว่าตัวเองทำอาชีพอะไร
คนดูควรผ่านมาแล้ว: ชุด 1 และ 4 ของ `series-plan.md`, ช่วง B และ C ของ `series-financial-math.md`

| ช่วง | Short | Short | ยาว | ยาว |
|---|---|---|---|---|
| A ทดสอบให้เข้ม | ลอง 1,000 สูตร ทำไมต้องเจอสูตรสวยเสมอ | หุ้นที่เจ๊งไปแล้ว หายไปจากผลทดสอบได้ยังไง (survivorship bias) | ทดสอบแบบเดินไปข้างหน้า (walk-forward, purged cross-validation) | Sharpe ratio 2 เชื่อได้แค่ไหน (bootstrap, deflated Sharpe) |
| B ตลาดเปลี่ยนตลอด | วันนี้แกว่งแรง พรุ่งนี้จะแกว่งแรงไหม (volatility clustering) | สูตรที่เคยดี ทำไมอยู่ๆ เลิกดี (regime) | พยากรณ์ความผันผวน (GARCH) | เส้นที่ปรับตัวเองได้ (Kalman filter) |
| C สร้างสัญญาณ | ทายถูกแค่ 51% พอทำเงินไหม | สัญญาณดี มีวันหมดอายุไหม (alpha decay) | รวมหลายสัญญาณเข้าด้วยกัน (factor, information coefficient) | machine learning ทายราคาได้แค่ไหน |
| D จัดพอร์ต | พอร์ตดีที่สุดบนกระดาษ ทำไมพังตอนใช้จริง | ตลาดแกว่งแรง ควรลดขนาดไหม (volatility targeting) | จาก Markowitz ถึง risk parity | ลงเท่าไรถึงไม่เจ๊ง (Kelly, CVaR) |
| E ส่งคำสั่งจริง | ซื้อเยอะ ทำไมราคาวิ่งหนี (market impact) | สูตรเดิม เงินมากขึ้น ทำไมกำไรหาย (capacity) | order book ทำงานยังไง | ทั้งระบบ ตั้งแต่ไอเดียจนถึงเฝ้าดูหลังใช้จริง |

ลำดับที่เสนอ: A → D → B → C → E

## จุดเริ่มค้นเนื้อหา (หาแหล่งภายนอกยืนยันทุกครั้ง)
A: `docs/math-part11.html`, `theory-part5.html` · B: `theory-part5.html`, `math-part9.html` · C: `theory-part2.html`, `arb-part5.html` · D: `math-part5.html`, `math-part10.html`, `pillars-part4.html` · E: `pillars-part3.html`

## ซ้ำกับชุดอื่น ต้องตัดสินก่อนเขียน
- arbitrage ตอน 10 (ลองเป็นร้อยคู่) กับ A Short 1: เก็บไว้ที่ใดที่หนึ่ง · arbitrage ตอน 14 (factor) เป็นพื้นให้ C
- การซื้อขายความผันผวน, Greeks: ไปชุด options แยก

## ข้อมูลที่ยังไม่มี
- หุ้นจำนวนมากและหุ้นที่ออกจากตลาดไปแล้ว (A Short 2, C) · order book และราคาระหว่างวัน (E)
- ใช้ราคารายวันที่มีได้: A ส่วนใหญ่, B, D
