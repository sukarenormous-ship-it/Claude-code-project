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
- mechanism ← [Kimchi premium เป็นมาตรวัดแรงซื้อที่ติดอยู่ในประเทศ: premium สูงทำนายการกลับตัวของราคา BTC ทั่วโลกใน 2–15 วัน](../../ideas/I-079.md)
- mechanism ← [DR หุ้นต่างประเทศบน SET ช่วงที่ตลาดแม่ปิด: premium จากแรงซื้อรายย่อยไทยที่ผู้ออก DR hedge ไม่ได้จนตลาดแม่เปิด](../../ideas/I-080.md)
- mechanism ← [Coinbase premium ช่วงที่ระบบโอนเงินดอลลาร์ปิด: ส่วนต่าง BTC-USD กับ BTC-USDT กว้างช่วงสุดสัปดาห์และวันหยุดธนาคารสหรัฐฯ แล้วหดเมื่อระบบเปิด](../../ideas/I-081.md)
- mechanism ← [ปลายไตรมาสทุนของ arbitrageur ตึง: ส่วนเบี่ยง ρ ของ perpetual กว้างในวันท้ายไตรมาส แล้วหดต้นไตรมาสใหม่](../../ideas/I-083.md)
- mechanism ← [ρ ฝั่งลบค้างนานในเหรียญที่ยืม spot มา short ไม่ได้: arbitrage ของ perpetual ที่ทำได้ทางเดียว](../../ideas/I-086.md)
- mechanism ← [ชั่วโมงที่ราคาอ้างอิงแบบมี clamp กับแบบ F = S อ่านคนละทาง: ทดสอบว่า premium เดินเข้าหาสูตรไหน](../../ideas/I-087.md)
- mechanism ← [perpetual สองตลาดของเหรียญเดียวกัน: ส่วนต่าง Binance กับ OKX ถูกดึงด้วยผลต่างของ funding และกว้างเมื่อหลักประกันย้ายข้ามตลาดช้า](../../ideas/I-088.md)
- mechanism ← [ตลาดไทย: การปรับ margin ของ SET50 futures คือเหตุการณ์ portfolio margin ของ Binance ฉบับไทย ส่วนเบี่ยงของ basis ควรเปลี่ยนตามทุนที่ arbitrageur ต้องวาง](../../ideas/I-089.md)
- mechanism ← [เหรียญหลักประกันที่ราคาหลุดบน exchange ที่ใช้ oracle ภายใน: ผู้ถูกบังคับขายอยู่ที่เดียว ราคากลับเมื่อถอนและไถ่ถอนได้](../../ideas/I-096.md)
- mechanism ← [ความกว้างของแถบที่ arbitrage ไม่ทำงานระหว่างสองตลาด วัดเป็นรายวัน: แถบกว้างบอกว่าทุนของ arbitrageur ตึง และทำนาย ρ ของ perpetual ที่เบี่ยงมากและหดช้า](../../ideas/I-097.md)
- mechanism ← [เข้าเทรดส่วนต่างข้ามตลาดเฉพาะตอนที่ช่องทางโอนกลับมาเปิด: ส่วนต่างของ CeFi ที่หยุดถอนกับตลาดอื่นหลัง cascade](../../ideas/I-100.md)
- mechanism ← [ตลาดตั้งราคาการจ่าย funding ครบไหม: premium ของ perpetual กระโดดที่เวลาเก็บเท่ากับ f หรือน้อยกว่า](../../ideas/I-103.md)
- mechanism ← [แถบรอบ peg ที่ไม่มีใครปิด: ส่วนเบี่ยงของ USDT ที่เล็กกว่าค่าธรรมเนียมแลกคืนค้างนาน ส่วนที่ใหญ่กว่าหดเร็ว](../../ideas/I-107.md)
- mechanism ← [USDe คือ cash and carry ที่ถูกบังคับให้ hedge: การ mint ของ Ethena กด premium ของ perpetual และการแลกคืนดันกลับ](../../ideas/I-108.md)
- mechanism ← [ราคา USDT ก่อนการ mint บอกว่าใครดึง: mint ที่ตามหลังราคาเหนือ peg คือ arbitrage ที่ตอบความต้องการ ส่วน mint ที่ peg คือการเตรียมสต็อก](../../ideas/I-109.md)
- mechanism ← [inflow ที่ถูก hedge: ในสัปดาห์ที่ basis ของ futures สูง เงินไหลเข้า ETF ส่วนหนึ่งมาจาก basis trade และดันราคา BTC น้อยกว่า](../../ideas/I-112.md)
- mechanism ← [เหรียญที่ stake ได้ควรมี perpetual ถูกกว่า: อัตราผลตอบแทนของตัวเหรียญ (r_b) กด premium ภายในแถบ clamp](../../ideas/I-113.md)
- mechanism ← [perpetual แบบ inverse กับ linear ของเหรียญเดียวกัน: ผู้ long inverse ถูกบังคับปิดแรงกว่าตอนราคาลง ส่วนต่างราคาของสองสัญญากว้างแล้วกลับ](../../ideas/I-114.md)
- mechanism ← [perpetual คือ futures ที่วันหมดอายุสุ่ม: เทียบ premium ของ perpetual กับเส้น basis ของ quarterly futures ที่อายุ 1/κ แล้วดูว่าขาไหนปิดส่วนที่ไม่ตรง](../../ideas/I-115.md)
- mechanism ← [ผู้ทำ cash and carry ถูกบังคับปิด short: basis กระโดดในชั่วโมงที่ราคาขึ้นแรงขณะที่ carry สูง แล้วหดกลับใน 1–5 วัน](../../ideas/I-116.md)
- mechanism ← [carry หลังช่วงที่ตัวอย่างจบ: carry สูงยังทำนายราคาลงไหมเมื่อ basis trade ผ่าน ETF และ CME โตขึ้น และสัญญาณย้ายไปกรอบเวลาไหน](../../ideas/I-117.md)
- mechanism ← [stablecoin ที่ mint ใหม่คือทุนของ arbitrageur: การ mint ก้อนใหญ่ตามหลัง carry สูง แล้ว carry หดลงโดยราคา spot ไม่ขึ้นตาม](../../ideas/I-118.md)
- mechanism ← [Trading and Arbitrage in Cryptocurrency Markets](../../papers/cards/2019-makarov-crypto-arbitrage.md)
- mechanism ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
- mechanism ← [Perpetual Futures Pricing](../../papers/cards/2025-ackerer-perpetual-futures-pricing.md)
- mechanism ← [Same Shock, Same Assets, Different Microstructure: A Comparative Analysis of CeFi and DeFi Venue Performance During the October 10, 2025 Cryptocurrency Cascade](../../papers/cards/2026-lim-october-2025-liquidation-cascade.md)
- mechanism ← [Stablecoin Runs and the Centralization of Arbitrage](../../papers/cards/2026-ma-stablecoin-runs-arbitrage.md)
- mechanism ← [Crypto Carry](../../papers/cards/2026-schmeling-crypto-carry.md)
<!-- backlinks:end -->
