---
type: paper
kind: academic
check: full
ids:
  doi: 10.1287/mnsc.2024.05069
  openalex: W7160426931
questions: [Q5, Q2]
markets: [crypto]
mechanisms: [arbitrage-limits, forced-deleveraging]
carded: 2026-12-10
summary: >-
  วัด crypto carry หรือส่วนต่างระหว่างราคา futures แบบมีวันหมดอายุกับราคา spot ของ BTC และ ETH
  บน 7 exchange รวม CME ช่วงมีนาคม 2019 ถึงมกราคม 2022 พบว่า carry เฉลี่ยราว 10% ต่อปี ขึ้นไปได้ถึงราว 60% ต่อปี
  และเคลื่อนไปด้วยกันข้าม exchange โดยอัตราดอกเบี้ยอธิบายได้น้อยมาก ผู้เขียนโยงการเปลี่ยนแปลงของ carry
  กับความต้องการ leverage ของนักลงทุนรายเล็กที่ไล่ราคา และทุนของฝั่ง cash and carry ที่ถูกจำกัดด้วยความเสี่ยงเรื่อง margin
  และการถูกบังคับปิดสถานะ ฉบับที่อ่านคือ BIS Working Paper No. 1087 ปี 2023
---
# Crypto Carry

- **ผู้เขียน:** Maik Schmeling, Andreas Schrimpf, Karamfil Todorov
- **ปีและที่เผยแพร่:** ตีพิมพ์ใน Management Science (ปี 2026 ตาม OpenAlex, doi 10.1287/mnsc.2024.05069) · ฉบับที่การ์ดนี้อ่านคือ **BIS Working Papers No 1087 เดือนเมษายน 2023** (หน้าปกในเขียน "This version: March 24, 2023") **ฉบับตีพิมพ์อาจต่างจากฉบับนี้** เช่น บทคัดย่อของฉบับตีพิมพ์ใน OpenAlex เขียนว่า carry *"sometimes exceeding 40% per annum"* ขณะที่ฉบับ BIS เขียนว่า *"up to 60% p.a."* และฉบับตีพิมพ์ใช้คำว่า *"inconvenience yield associated with holding spot"* และ *"regulatory and margin frictions"* ซึ่งไม่มีในบทคัดย่อของฉบับ BIS การ์ดนี้ไม่ได้อ่านฉบับตีพิมพ์
- **ลิงก์:** https://doi.org/10.1287/mnsc.2024.05069 · ฉบับ BIS: https://www.bis.org/publ/work1087.pdf (ลิงก์นี้ตอบเป็นหน้าเว็บของงาน ไฟล์ PDF ที่ใช้จริงคือ https://www.bis.org/publications/working-paper-1087-crypto-carry.pdf)
- **ประเภท:** เปเปอร์วิชาการ (อ่านจากฉบับ working paper)
- **ตอบคำถามใน watchlist:** Q5, Q2
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว เฉพาะฉบับ BIS Working Paper No 1087 (54 หน้า: Section 1–4, Table 1–8, Figure 1–5, ภาคผนวก A.1–A.4 รวม Table A.1–A.7 และ Figure A.1–A.4) รูปที่เป็นกราฟแท่งหรือเส้นอ่านจากคำบรรยายใต้รูปและข้อความในเนื้อเรื่อง ไม่ได้อ่านค่าจากกราฟเอง ภาคผนวกออนไลน์และไฟล์ข้อมูลของฉบับตีพิมพ์ยังไม่ได้ดู
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
งานนี้ศึกษา **crypto carry** คือส่วนต่างระหว่างราคา futures แบบมีวันหมดอายุกับราคา spot ของ BTC และ ETH ซึ่งเท่ากับผลตอบแทนของกลยุทธ์ cash and carry (long spot และ short futures ถือจนหมดอายุ) ผู้เขียนพบว่า carry เฉลี่ยราว 10% ต่อปีข้าม exchange (บทนำ) ขึ้นไปได้ถึงราว 60% ต่อปี (Table 1, Table A.1) และเคลื่อนไปด้วยกันเกือบทั้งหมดข้าม exchange ที่ไม่ได้กำกับดูแล อัตราดอกเบี้ยอธิบายความผันผวนของ carry ได้ราว 2% เท่านั้น ผู้เขียนจึงตีความว่า carry ส่วนใหญ่มาจาก **convenience yield ของการถือ futures** ซึ่งผู้เขียนโยงกับสองแรง คือ (1) นักลงทุนรายเล็กที่ไล่ราคาและต้องการ leverage ด้านขาขึ้นผ่าน long futures และ (2) ทุนของฝั่ง cash and carry ที่มีจำกัด เพราะการ short futures ระหว่างทางเสี่ยงต่อ margin call และการถูกบังคับปิดสถานะ งานยังพบว่า carry ที่สูงทำนายราคาที่ลดลง การบังคับปิดสถานะ short ที่เพิ่มขึ้น และ skew ที่ติดลบมากขึ้นในเดือนถัดไป

## ทำที่ไหน
- **ตลาด:** futures แบบมีวันหมดอายุของ BTC และ ETH บน exchange crypto 6 แห่ง คือ Binance, OKEx, FTX, Huobi, BitMEX, Deribit และ exchange ที่กำกับดูแลคือ CME (Section 2.1) Table และรูปบางส่วนมี Kraken ด้วย (Table 2, Table A.1) งานนี้ไม่ได้ศึกษา perpetual futures (ค้นคำว่า "perpetual" และ "funding rate" ในฉบับเต็มไม่พบ)
- **ช่วงเวลาและความถี่:** ข้อมูลรายวัน มีนาคม 2019 ถึงมกราคม 2022 (Section 2.1) บาง exchange สั้นกว่า เช่น CME BTC เริ่มสิงหาคม 2020 และ CME ETH เริ่มกุมภาพันธ์ 2021 (Table 1) กลยุทธ์บน CME ใช้ช่วงยาวสุดมกราคม 2018 ถึงมกราคม 2022 (Table 5)
- **ตัวแปร carry:** basis แบบ constant maturity 1 เดือนและ 3 เดือน คิดเป็นต่อปี ที่ผู้ให้บริการข้อมูลคำนวณมาให้ (Section 2.1)
- **แหล่งข้อมูล:**
  - **Skew** (ผู้ให้บริการข้อมูล): basis, ปริมาณซื้อขาย, open interest, การบังคับปิดสถานะฝั่งซื้อและฝั่งขาย, ข้อมูล options (open interest, put-call ratio, ATM implied vol 1 เดือน, 25-delta risk reversal), realized vol และจำนวนสมาชิก Reddit ในกลุ่มที่เกี่ยวกับ BTC และ ETH ซึ่งมีตั้งแต่กุมภาพันธ์ 2021 เท่านั้น (Section 2.1) งานไม่ได้บอกว่าข้อมูลนี้ฟรีหรือต้องซื้อ
  - อัตราดอกเบี้ยกู้และให้กู้รายวันจาก Aave (DeFi) และ Binance (ระดับลูกค้า VIP) และ LIBOR 1 เดือน (Section 2.1, 2.3)
  - สถานะสุทธิรายสัปดาห์ของ futures บน CME แยกตามประเภทผู้ค้า จาก Commitments of Traders (COT) ของ CFTC (Section 2.1, 3.1)
  - ราคา futures ดิบของ CME จาก Bloomberg สำหรับการทดสอบความทนทาน (Appendix A.3) และ basis ของ commodity กับ VIX futures จาก Bloomberg และ CME (Table A.2) ราคาชำระจาก Cryptocompare (Figure A.2)
- **ขนาดตลาดในตัวอย่าง:** open interest ของ BTC futures รวมทุก exchange ในตัวอย่าง 13.3 พันล้านดอลลาร์ ณ มกราคม 2022 ส่วนของ exchange crypto คิดเป็น 81% ของ open interest และ 97% ของปริมาณซื้อขาย ส่วนที่เหลือเป็น CME (Section 2.2)

## ทำอย่างไร
**1. กรอบคิด (Equation 1, Section 2.3):** f − s = r − r* + δ + ε โดย f และ s เป็น log ของราคา futures และ spot, r เป็นอัตราดอกเบี้ยดอลลาร์, r* เป็นอัตราดอกเบี้ยของ crypto, ε เป็นความคลาดเคลื่อนเฉพาะของแต่ละ exchange และ δ เป็น **convenience yield ของการถือ futures เทียบกับ spot** ที่เป็นของทั้งตลาด ผู้เขียนกลับนิยามจากแบบแผนเดิมที่ convenience yield เป็นของการถือ spot เพราะมองว่า futures มีความสะดวกในฐานะเครื่องมือ leverage (เชิงอรรถ 2) ถ้าไม่มี δ และ ε สมการนี้คือ covered interest parity แบบเดียวกับตลาดเงินตรา

**2. แยกว่าความผันผวนของ carry มาจากส่วนไหน (Section 2.3, Table 3):**
- regression แบบ panel ของ carry 1 เดือนของ BTC ทุก exchange บน fixed effect ของ exchange อย่างเดียว เทียบกับ fixed effect ของเวลาอย่างเดียว
- regression ของ carry บนส่วนต่างอัตราดอกเบี้ยสองแบบ (อัตรากู้ของ Binance − LIBOR และอัตราของ Aave − LIBOR) ถ้าทฤษฎีไม่มีแรงเสียดทาน สัมประสิทธิ์ควรเท่ากับ −1 (Section 2.3)

**3. Fama regression (Section 2.4, Equation 2–5):** ใช้ identity ว่า carry = (F_t − F_T) + (S_T − S_t) แล้ว regress การเปลี่ยนของ spot จนหมดอายุ (β1) และ futures premium (β2) บน carry ณ วันเริ่ม β1 + β2 = 1 เสมอ ถ้า β2 > 0.5 แปลว่าการเปลี่ยนของราคา futures ผันผวนกว่า spot ในหน่วยของความแปรปรวนของ carry (Equation 5) ใช้ข้อมูลรายวันที่ซ้อนกัน (overlapping) และ Newey-West standard errors (คำบรรยาย Figure 3, Figure A.4) เปรียบเทียบกับ gold, silver, oil, gas (Figure A.1)

**4. ใครอยู่ฝั่งไหน (Section 3.1, Equation 6):** regress carry 1 เดือนของ BTC รายสัปดาห์บนสถานะสุทธิของ dealer intermediaries, leveraged funds, nonreportables และ other reportables จาก COT ของ CME โดยมี institutional investors เป็นกลุ่มอ้างอิง

**5. ความต้องการ leverage ของรายเล็ก (Section 3.2, Table 4):** regress carry 1 เดือนรายวันบนการเปลี่ยนแปลงรายวันของจำนวนสมาชิก Reddit (วัดความสนใจ), ผลตอบแทน spot ย้อนหลัง 1 สัปดาห์และ 1 เดือน (วัดการไล่ราคา) และคุมแรงกดดันราคาด้วย signed volume (ปริมาณซื้อขาย futures คูณเครื่องหมายของผลตอบแทน) และ open interest ตัวแปรอิสระทุกตัว standardize แยก OKEx (ตัวแทนของ exchange ที่ไม่ได้กำกับดูแล) กับ CME

**6. กลยุทธ์ cash and carry และขีดจำกัดของ arbitrage (Section 3.3, Table 5, Figure 5):**
- บน CME BTC 1 เดือน: ถ้า basis เป็นบวก 28 วันก่อนหมดอายุ ให้ short futures และ long spot ถ้าเป็นลบทำกลับ ถือจนหมดอายุ ใช้ช่วงเดือนที่ไม่ซ้อนกัน หลักประกันกู้ที่ LIBOR (เชิงอรรถ 22) รายงานขา futures และขา spot แยกกัน เพราะถ้ารวมกันจนหมดอายุจะได้ Sharpe เป็นอนันต์ ส่วน "combined strategy" ปรับน้ำหนักสองขาให้เท่ากันทุกเดือน (เชิงอรรถ 23)
- Figure 5 ดูเส้นทางกำไรขาดทุนรายวันของขา futures ก่อนหมดอายุ แล้วนับว่าที่ leverage 5, 10, 20 สถานะจะ "ล้มละลาย" กี่เปอร์เซ็นต์ของเดือน (เช่น leverage 5 ล้มเมื่อขาดทุนสะสมเกิน 20%)
- ผู้เขียนอธิบายแรงเสียดทานไว้เป็นข้อความ: บน CME ถือ spot เป็นหลักประกันไม่ได้ จึงไม่มี cross-margining ระหว่างสองขา บาง exchange crypto คิด margin เป็นดอลลาร์ ทำให้ต้องขาย spot ที่เป็นขา hedge เพื่อเติม margin และบาง exchange จำกัดขาดทุนสูงสุดต่อสถานะ เช่น FTX ในปี 2021 กำหนดไว้ 30,000 ดอลลาร์ ทำให้ short futures 1 ล้านดอลลาร์ถูกปิดเมื่อ BTC ขึ้น 3% (Section 3.3, เชิงอรรถ 21)

**7. carry ทำนายการบังคับปิดสถานะและความผันผวน (Section 3.3, Table 6):** regress การบังคับปิดสถานะฝั่งซื้อและฝั่งขายสะสมในเดือนถัดไป (หารด้วย open interest) implied vol และ realized vol บน carry 1 เดือนของ OKEx ผู้เขียนระบุว่าตัวเลขการบังคับปิดนี้รวมทั้งที่ exchange ปิดเพราะเติม margin ไม่ทันและที่ผู้ค้าปิดเอง (Section 3.3)

**8. carry กับความเสี่ยงการร่วงแรง (Section 3.4, Table 7–8):** regress carry บนตัวชี้วัดจาก options (25-delta skew, put-call open interest, ATM vol, realized vol) แบบเวลาเดียวกัน และ regress skew ที่คาดจาก options, realized skew และผลตอบแทน spot ในอีก 1 และ 3 เดือนบน carry วันนี้ (Equation 7) ทำซ้ำทุกตารางสำหรับ ETH ในภาคผนวก A.4

## ต่างจากวิธีทั่วไปตรงไหน
- **มองช่องว่าง futures–spot เป็นราคาของ leverage ไม่ใช่ราคาของเงิน:** แทนที่จะอธิบาย basis ด้วยอัตราดอกเบี้ยแบบ covered interest parity งานนี้ใช้ convenience yield ที่ผู้เขียนกลับทิศให้เป็นของฝั่ง futures แล้ววัดว่าใครจ่ายมัน (เชิงอรรถ 2)
- **ยืมเครื่องมือจากตลาดเงินตราและ commodity:** Fama regression ของ Fama (1984) และ Fama and French (1987) และการเปรียบเทียบกับโลหะมีค่า ซึ่งพบรูปแบบ β ที่ "แปลก" คล้ายกัน (Section 2.4.3)
- **ใช้ข้อมูลที่ไม่ใช่ราคา:** สถานะตามประเภทผู้ค้าจาก COT, จำนวนสมาชิก Reddit, ปริมาณการบังคับปิดสถานะ และ open interest ของ options เพื่อระบุว่าใครอยู่ฝั่งไหนของ carry
- **มองกลยุทธ์ที่สื่อเรียกว่า "risk-free" จากมุมความเสี่ยงระหว่างทาง:** แทนที่จะถามว่าราคาบรรจบกันหรือไม่ (ซึ่งบรรจบแน่นอนตอนหมดอายุ) งานถามว่าผู้ทำ arbitrage จะถือสถานะรอดถึงวันหมดอายุหรือไม่ภายใต้ margin และ leverage (Section 3.3, Figure 5)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-108](../../ideas/I-108.md) USDe คือ cash and carry ที่ถูกบังคับให้ hedge: การ mint ของ Ethena กด premium ของ perpetual และการแลกคืนดันกลับ · รวมสองงาน, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-112](../../ideas/I-112.md) inflow ที่ถูก hedge: ในสัปดาห์ที่ basis ของ futures สูง เงินไหลเข้า ETF ส่วนหนึ่งมาจาก basis trade และดันราคา BTC น้อยกว่า · รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-115](../../ideas/I-115.md) perpetual คือ futures ที่วันหมดอายุสุ่ม: เทียบ premium ของ perpetual กับเส้น basis ของ quarterly futures ที่อายุ 1/κ แล้วดูว่าขาไหนปิดส่วนที่ไม่ตรง · รวมสองงาน, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-116](../../ideas/I-116.md) ผู้ทำ cash and carry ถูกบังคับปิด short: basis กระโดดในชั่วโมงที่ราคาขึ้นแรงขณะที่ carry สูง แล้วหดกลับใน 1–5 วัน · ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-117](../../ideas/I-117.md) carry หลังช่วงที่ตัวอย่างจบ: carry สูงยังทำนายราคาลงไหมเมื่อ basis trade ผ่าน ETF และ CME โตขึ้น และสัญญาณย้ายไปกรอบเวลาไหน · ข้อจำกัดเป็นไอเดีย, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-118](../../ideas/I-118.md) stablecoin ที่ mint ใหม่คือทุนของ arbitrageur: การ mint ก้อนใหญ่ตามหลัง carry สูง แล้ว carry หดลงโดยราคา spot ไม่ขึ้นตาม · รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขหลัก (ผู้เขียนรายงานเองจากฉบับ BIS 2023 ทุกตัวเป็นการประมาณในตัวอย่างเดียวกัน):
- **ขนาดของ carry:** carry 1 เดือนของ BTC บน OKEx เฉลี่ย 11.10% ต่อปี (median 8.77%, SD 11.21%, ต่ำสุด −25.65%, สูงสุด 55.42%) บน CME เฉลี่ย 8.69% (SD 6.78%, สูงสุด 33.40%) carry 1 เดือนของ ETH บน OKEx สูงสุด 60.69% (Table 1) ค่าสูงสุดข้าม exchange คือ ETH 1 เดือนบน Deribit 64.98% (Table A.1 Panel C) การกระจายเบ้ขวาทุกชุด และ AR(1) รายวัน 0.83–1.00 (Table 1)
- **เคลื่อนไปด้วยกัน:** correlation ของ carry 1 เดือนของ BTC ระหว่าง Deribit, Kraken, OKEx, Huobi อยู่ที่ 0.95–0.99 แต่กับ CME เหลือ 0.66–0.74 (Table 2 Panel B) BTC กับ ETH บน OKEx 0.93–0.98 (Table 2 Panel A) carry ของ BTC บน CME ไม่สัมพันธ์กับ basis ของ oil, gas, gold หรือ VIX (ทุกค่าไม่มีนัยสำคัญ, Table A.2)
- **อัตราดอกเบี้ยอธิบายได้น้อย:** R² ของ fixed effect ของ exchange 0.01 เทียบกับ fixed effect ของเวลา 0.88 (Table 3 คอลัมน์ 1–2) สำหรับ ETH ผู้เขียนบอกว่าได้ต่ำกว่า 0.2% เทียบกับ 93% แต่ไม่ได้แสดงตาราง (Section 2.3) ส่วนต่าง Binance − LIBOR ได้สัมประสิทธิ์ −0.24 (R² 0.02) และ Aave − LIBOR −0.33 (R² 0.005) ไกลจาก −1 ที่ทฤษฎีคาด (Table 3 คอลัมน์ 4–5)
- **Fama regression:** สำหรับ futures 1 เดือนบน OKEx ผู้เขียนเขียนว่า carry ที่เพิ่มหนึ่งดอลลาร์ *"roughly predicts a six-dollars drop in the futures premium and five-dollars drop in the spot at expiration"* และสำหรับ 3 เดือนสัมประสิทธิ์เกิน 10 ทุก exchange (Section 2.4.1, Figure 3) ผู้เขียนตีความว่าความแปรปรวนของการเปลี่ยนราคา futures สูงกว่า spot อย่างน้อย 11 เท่าในหน่วยของความแปรปรวนของ carry (Section 2.4.2) ใน commodity ทั่วไป β ใกล้ 1 กว่ามาก (Figure A.1)
- **สถานะตามประเภทผู้ค้า:** ทุกสัมประสิทธิ์มีนัยสำคัญที่ 5% สถานะ long ของ nonreportables ที่เพิ่ม 1,000 สัญญาสัมพันธ์กับ carry ที่สูงขึ้น 0.9% ส่วน dealer intermediaries สัมพันธ์ในทางลบ (คำบรรยาย Figure 4) nonreportables ถือ long สุทธิโดยเฉลี่ย ส่วน leveraged funds และ dealers ถือ short สุทธิ (Section 3.1)
- **ความสนใจและการไล่ราคา:** บน OKEx การเปลี่ยนของสมาชิก Reddit ที่เพิ่ม 1 SD สัมพันธ์กับ carry สูงขึ้น 5.88 จุดเปอร์เซ็นต์ต่อปี (R² 0.23) บน CME 2.30 (R² 0.14) และยังมีนัยสำคัญหลังคุม signed volume และ open interest (OKEx 3.05, CME 1.94 ในคอลัมน์ 5 และ 10 ที่ R² 0.86 และ 0.60) ผลตอบแทน spot ย้อนหลัง 1 สัปดาห์ก็ยังมีนัยสำคัญในแบบเต็ม (Table 4) ผลของ ETH ไปทางเดียวกัน (Table A.4)
- **กลยุทธ์ cash and carry บน CME (ก่อนหักค่าธรรมเนียมการซื้อขายและส่วนเพิ่มของต้นทุนเงินทุน):** combined strategy 2019–2022 ได้ผลตอบแทนเฉลี่ย 0.01 ต่อเดือน SD 0.02 Sharpe 0.59 skew 2.89 max drawdown 0.08 จาก 30 เดือน (Table 5 คอลัมน์ 4) ผู้เขียนเรียก Sharpe นี้ว่า *"annualized"* และ *"before transaction costs and financing spreads"* (Section 3.3) ขา futures อย่างเดียวได้ 0.03 ต่อเดือน SD 0.25 skew −0.86 max drawdown 0.87 (Table 5 คอลัมน์ 2) ถือ spot อย่างเดียวได้ Sharpe 0.32 แต่ผลตอบแทนเฉลี่ยสูงกว่าที่ 0.10 ต่อเดือน (Table 5 คอลัมน์ 5) ผู้เขียนใช้เกณฑ์ของ Lyons (2001) ว่า Sharpe ต้องเกินราว 0.5–1.0 ต่อปีผู้ทำ arbitrage จึงจะลงทุน และเขียนว่า *"Crypto cash and carry trades hardly pass this hurdle"* (เชิงอรรถ 24)
- **ความเสี่ยงระหว่างทาง:** ขา futures ของกลยุทธ์บน CME ช่วงสิงหาคม 2020 ถึงมกราคม 2022 จะ "ล้มละลาย" ก่อนหมดอายุ 33% ของเดือนที่ leverage 5, 52% ที่ leverage 10 และ 67% ที่ leverage 20 (Figure 5)
- **carry ทำนายการบังคับปิดสถานะ short:** สัมประสิทธิ์ของ carry (standardize) ต่อการบังคับปิดฝั่งขายในเดือนถัดไปเท่ากับ 4.40 (มีนัยสำคัญที่ 5%) ขณะที่ฝั่งซื้อเป็น −0.80 ไม่มีนัยสำคัญ (Table 6 คอลัมน์ 1–2) ผู้เขียนแปลผลว่า *"a rise in carry by 10% predicts 44% increase in total sell liquidations (relative to total open interest) over the next month"* (Section 3.3) ส่วนบทนำเขียนว่า *"liquidations of short futures positions rise by 44% of total open interest"* การ์ดนี้ยังกระทบยอดหน่วยของข้อความสองแบบกับสัมประสิทธิ์ standardize 4.40 ในตารางไม่ได้ จึงบันทึกไว้ทั้งสามแบบ สำหรับ ETH สัมประสิทธิ์ฝั่งขาย 2.63 มีนัยสำคัญที่ 10% เท่านั้น (Table A.5)
- **options:** ตัวแปรจาก options อย่างเดียวอธิบาย carry ได้ R² 0.44 (OKEx) และ 0.42 (CME) carry สูงไปพร้อมกับ 25-delta skew ที่ติดลบมากขึ้นและ put-call open interest ที่สูงขึ้น (Table 7 คอลัมน์ 1 และ 4)
- **carry ทำนายการร่วง:** บน OKEx carry ที่สูงขึ้น 1 SD ทำนาย realized skew ในเดือนถัดไป −0.21 และผลตอบแทน spot −0.05 ใน 1 เดือนและ −0.14 ใน 3 เดือน (ทุกค่ามีนัยสำคัญที่ 1%, Table 8 Panel A) บน CME ผลตอบแทน 3 เดือนเป็น −0.12 มีนัยสำคัญที่ 5% แต่ realized skew 1 เดือนไม่มีนัยสำคัญ (Table 8 Panel B) ตารางไม่ได้บอกหน่วยของผลตอบแทนชัดเจน สำหรับ ETH ผลตอบแทน 1 เดือนไม่มีนัยสำคัญทั้งสอง exchange (Table A.7)

ข้อจำกัดที่ผู้เขียนบอกเองและสิ่งที่ยังไม่ได้ตรวจ:
- **ยังไม่ได้ตรวจเรื่องต้นทุนการซื้อขาย:** ผู้เขียนระบุว่า Sharpe ของกลยุทธ์เป็นตัวเลข *"before transaction costs and financing spreads"* (Section 3.3) งานไม่ได้รายงานผลหลังหักค่าธรรมเนียม และกลยุทธ์ทดสอบเฉพาะบน CME ไม่ได้ทดสอบบน exchange crypto ที่ carry ผันผวนกว่า
- **ตัวอย่างสั้น:** combined strategy มี 30 เดือน (Table 5) ข้อมูล Reddit มีราว 325 วัน (Table 4) ข้อมูล CME ETH 232 วัน (Table 1) ตัวอย่างทั้งหมดจบมกราคม 2022
- **ยังไม่ได้ตรวจเรื่อง look-ahead และการทดสอบนอกตัวอย่าง:** regression ทั้งหมดประมาณในตัวอย่างเดียว ไม่มีการทดสอบนอกตัวอย่าง (ค้นคำว่า "out-of-sample" ในฉบับเต็มไม่พบ) basis เป็นแบบ constant maturity ที่ผู้ให้บริการข้อมูลประมาณมา การ์ดนี้ยังไม่ได้ตรวจว่าการประมาณนั้นใช้ข้อมูลที่รู้ ณ เวลานั้นเท่านั้นหรือไม่
- **ความทนทานของ Fama regression:** เมื่อใช้ราคา futures ดิบแทนแบบ constant maturity ข้อมูลของ exchange crypto มีตั้งแต่เมษายน 2020 เท่านั้น β1 ของ Deribit ไม่มีนัยสำคัญ และสำหรับ ETH บน Kraken เครื่องหมายกลับทิศ ผู้เขียนเขียนว่า *"These results should be taken with a grain of salt"* (Appendix A.3, Figure A.3) ราคาดิบของ CME ให้ β1 = −16.55 และ β2 = 17.55 สำหรับ 1 เดือน (มีนัยสำคัญ) แต่ 3 เดือนไม่มีนัยสำคัญ (Table A.3) ส่วนใน Figure 3 ผู้เขียนบอกว่าค่าประมาณ 1 เดือนมีนัยสำคัญน้อยกว่า 3 เดือน และ CME เป็น exchange เดียวที่ค่า 1 เดือนไม่มีนัยสำคัญ (Section 2.4.1, เชิงอรรถ 17)
- **ยังไม่ได้ตรวจเรื่อง survivorship ของ exchange:** ตัวอย่างรวม FTX, Huobi, BitMEX และใช้ OKEx เป็นตัวแทนหลัก จากความจำ ยังไม่ได้ตรวจ: FTX ล้มละลายในปลายปี 2022 หลังช่วงตัวอย่าง ข้อมูลของ exchange ที่หยุดดำเนินการอาจหาย้อนหลังได้ยาก
- **การตีความเชิงสาเหตุ:** regression ใน Section 3.1–3.2 และ Table 7 เป็นความสัมพันธ์ในเวลาเดียวกัน ผู้เขียนใช้คำว่า "associated with" และ "correlated" สำหรับผลส่วนนี้ ส่วน COT ครอบคลุมเฉพาะ CME ซึ่งมีส่วนแบ่ง open interest 19% (Section 2.2)
- **ผลบางส่วนผู้เขียนบอกว่ามีแต่ไม่ได้แสดง:** ผลของ ETH ใน Table 3 และผลของ ETH กับ carry 3 เดือนใน Section 3.1 (Section 2.3, 3.1)

## สายที่มา
- **ต่อยอดจาก:** Fama (1984) และ Fama and French (1987) สำหรับ regression ที่แยก basis เป็นการเปลี่ยนของ spot และ futures premium · Koijen, Moskowitz, Pedersen and Vrugt (2018) "Carry" ที่ใช้เทียบระดับ carry ข้ามสินทรัพย์ · Brunnermeier and Pedersen (2009) เรื่อง margin กับสภาพคล่องของเงินทุน · Brunnermeier, Nagel and Pedersen (2008) เรื่อง carry trade กับการร่วงของค่าเงิน · Frazzini and Pedersen (2014) และ Asness, Frazzini and Pedersen (2012) เรื่องความต้องการ leverage · Makarov and Schoar (2020) เรื่องการแยกตลาดระหว่าง exchange crypto (การ์ด [Trading and Arbitrage in Cryptocurrency Markets](2019-makarov-crypto-arbitrage.md)) · Liu and Tsyvinski (2021) และ Kogan, Makarov, Niessner and Schoar (2023) เรื่องความสนใจและการไล่ราคาของรายย่อยใน crypto · Franz and Valentin (2020) เรื่อง covered interest parity ใน crypto (Section 1, 2.3, 3.4 และรายการอ้างอิง)
- **มีผู้ต่อยอดแล้ว (เท่าที่พบใน vault):** การ์ด [Fundamentals of Perpetual Futures](2022-he-perpetual-futures-fundamentals.md) อ้างงานนี้ (ฉบับ 2022) ในฐานะงานด้าน crypto carry และขยายคำถามเดียวกันไปที่ perpetual futures ซึ่งงานนี้ไม่ได้ศึกษา โดยใช้สูตร funding ของ Binance และทดสอบผลของ portfolio margin ซึ่งตรงกับแรงเสียดทานเรื่อง cross-margining ที่งานนี้บรรยายไว้ OpenAlex ระบุว่างานนี้ถูกอ้าง 10 ครั้ง ยังไม่ได้ไล่รายชื่อในรอบนี้

## แปลงเป็นการเทรดได้ไหม
- **เป็น spread ที่เทรดได้โดยตรง แต่กลไกดึงกลับเป็นวันหมดอายุ:** ขา long spot + short futures ของสินทรัพย์เดียวกัน ช่องว่างถูกบังคับให้ปิดที่วันหมดอายุตามสัญญา สิ่งที่งานนี้เพิ่มคือความเสี่ยงระหว่างทาง ช่องว่างกว้างขึ้นได้ก่อนหมดอายุ และฝั่ง short futures ถูกบังคับปิดบ่อย (Figure 5, Table 6) ขนาด leverage ของขา short จึงเป็นตัวกำหนดว่าจะได้รับการบรรจบหรือไม่
- **ใช้เป็นตัววัดสภาวะตลาด (regime) หรือตัวกรอง:** งานพบว่า carry สูงไปพร้อมกับความสนใจของรายย่อย การไล่ราคา put ที่แพงขึ้น และทำนายผลตอบแทน spot ที่ต่ำลงกับการบังคับปิดฝั่ง short ที่มากขึ้น (Table 4, 6, 7, 8) ถ้า engine อื่นจะเปิด long crypto หรือ short futures ในช่วง carry สูง ผลของงานนี้บอกว่าความเสี่ยงการร่วงและความผันผวนสูงขึ้นในเดือนถัดไป
- **เชื่อมกับคำถาม Q5 (ใครถูกบังคับซื้อขาย):** งานชี้สองกลุ่ม (1) นักลงทุนรายเล็กที่ซื้อ futures เพื่อ leverage ตามความสนใจและราคาที่ขึ้น ซึ่งผู้เขียนเรียกว่า "trend-followers" (Section 3.2) และ (2) ผู้ทำ cash and carry ที่ short futures แล้วถูกบังคับปิดเมื่อ basis กว้างขึ้นเพราะไม่มี cross-margining หรือมีเพดานขาดทุน (Section 3.3) แรงที่ทำให้ราคากลับในเรื่องเล่าของผู้เขียนคือการบังคับปิดสถานะ leverage หลังช่วงที่ carry สูง ซึ่งผู้เขียนเรียกว่า *"going up the stairs and down the elevator"* (Section 3.4)
- **เชื่อมกับคำถาม Q2 (flow หรือพื้นฐาน):** งานใช้อัตราดอกเบี้ยเป็น "พื้นฐาน" ของ basis และพบว่าอธิบายได้ราว 2% ส่วนที่เหลือผู้เขียนโยงกับ demand ของผู้ใช้ leverage และทุน arbitrage ที่จำกัด (Table 3, Section 3)
- **ส่วนต่างระหว่าง CME กับ exchange crypto:** correlation 0.66–0.74 (Table 2) และกฎ margin ที่ต่างกันมาก (initial margin ต่ำกว่า 2% บน exchange crypto เทียบกับ 50% บน CME, Section 2.2) ผู้เขียนมองว่าเป็นหลักฐานของการแยกตลาด แต่ไม่ได้ทดสอบกลยุทธ์ข้าม exchange

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลที่รายย่อยเข้าถึงได้และดึงได้จาก environment นี้:**
  - ราคา spot, USDⓈ-M futures klines, fundingRate และ metrics (open interest, สัดส่วน long/short) ของ Binance ดึงได้จาก data.binance.vision ดูโน้ต [Binance bulk data](../../notes/data/binance-vision-bulk.md) ส่วน api.binance.com ถูกบล็อก (451) จึงใช้ได้แค่ไฟล์ย้อนหลัง จากความจำ ยังไม่ได้ตรวจ: Binance มีสัญญาแบบมีวันหมดอายุ (quarterly) ด้วย แต่ยังไม่ได้ตรวจว่าไฟล์ klines ของสัญญาเหล่านั้นอยู่ใน data.binance.vision หรือไม่
  - OKX public API (ราคา funding และ open interest) และ Deribit public API (futures และ options ของ BTC และ ETH, implied vol, ราคาชำระ) ดึงได้จาก environment นี้ ดูโน้ต [OKX public API](../../notes/data/okx-public-api.md) และ [Deribit public API](../../notes/data/deribit-public-api.md) โน้ตของ Deribit บันทึกว่า open interest ตาม strike ย้อนหลังไม่มีให้ดึงฟรี ข้อมูล skew และ put-call ย้อนหลังแบบที่งานใช้จึงอาจต้องเก็บเองไปข้างหน้า
  - ข้อมูลอุปทาน stablecoin ของ DefiLlama ดึงได้ แต่งานนี้ไม่ได้ใช้ อัตรา Aave ที่งานใช้ยังไม่มีแหล่งที่ตรวจแล้ว (โน้ต [อัตรา Aave](../../notes/data/aave-stablecoin-rates.md)) แต่งานพบว่าอัตราดอกเบี้ยอธิบาย carry ได้น้อย (Table 3)
  - การบังคับปิดสถานะย้อนหลังยังไม่มีแหล่งที่ตรวจแล้ว (โน้ต [liquidation events](../../notes/data/crypto-liquidation-events.md)) ข้อมูล Skew ที่งานใช้ไม่ได้บอกว่าฟรี
  - จากความจำ ยังไม่ได้ตรวจ: รายงาน COT ของ CFTC เผยแพร่ฟรีรายสัปดาห์ แต่ยังไม่ได้ทดสอบดึงจาก environment นี้ ข้อมูลสมาชิก Reddit ย้อนหลังยังไม่ได้ตรวจแหล่ง
- **ความถี่เทียบกับค่าธรรมเนียม:** กลยุทธ์ในงานเปิดเดือนละครั้งและถือจนหมดอายุ คือ 4 ขาต่อเดือน (เปิดและปิดของ spot และ futures หรือปล่อย futures หมดอายุ) ซึ่งถี่น้อย แต่ Sharpe 0.59 เป็นตัวเลขก่อนหักต้นทุนและได้ผลตอบแทนเฉลี่ยราว 1% ต่อเดือน (Table 5) ยังไม่ได้ตรวจว่าเหลือเท่าไรหลังค่าธรรมเนียมระดับรายย่อย
- **perpetual futures ไม่อยู่ในงานนี้:** ผลทั้งหมดมาจาก futures แบบมีวันหมดอายุ คำถามว่าตัวแปรแบบเดียวกัน (premium ของ perpetual หรือ funding rate) ทำนายการบังคับปิดฝั่ง short และผลตอบแทนแบบเดียวกันหรือไม่ยังเปิดอยู่ ข้อมูล funding และ premium index ของ perpetual ดึงได้จาก data.binance.vision และ OKX
- **ช่วงหลังตัวอย่าง:** ตัวอย่างจบมกราคม 2022 ผู้เขียนเองบอกว่า Binance ลด leverage สูงสุดเหลือ 20 เท่า (จากเกิน 100 เท่า) ในกรกฎาคม 2021 (เชิงอรรถ 8) และ Huobi ลดเหลือ 5 เท่า (Table A.1) กติกา margin ที่เป็นหัวใจของกลไกจึงเปลี่ยนไปแล้วระหว่างตัวอย่าง การทดสอบซ้ำหลังปี 2022 ด้วยข้อมูลฟรียังไม่มีในงานนี้
- **สิ่งที่งานเปิดไว้:** ผู้เขียนเสนอว่าผลมีนัยต่อ *"understanding economic drivers of convenience yields and limits to arbitrage in segmented markets"* และความต่างระหว่างนักลงทุน (Section 4) แต่ไม่ได้ระบุงานต่อที่เฉพาะเจาะจง
