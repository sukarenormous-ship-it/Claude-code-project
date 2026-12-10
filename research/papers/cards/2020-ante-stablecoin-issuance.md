---
type: paper
kind: academic
check: full
ids:
  doi: 10.1016/j.frl.2020.101867
  openalex: W3042175550
questions: [Q5]
markets: [crypto]
mechanisms: [issuer-flow-pressure]
carded: 2026-12-10
summary: >-
  ใช้ event study รายชั่วโมงดูผลตอบแทนของ Bitcoin, Ethereum, Ripple และ Litecoin บน Bitstamp รอบการออก stablecoin 565 ครั้ง
  (ครั้งละอย่างน้อย 1 ล้านดอลลาร์ จาก 7 stablecoin บน 4 blockchain ช่วงเมษายน 2019 ถึงมีนาคม 2020)
  ผู้เขียนรายงานว่าราคาลงในสัปดาห์ก่อนการออก แล้วมี abnormal return เป็นบวกใน 24 ชั่วโมงก่อนและหลังการออก
  โดยผลต่างกันตาม stablecoin และขนาดการออกไม่มีผลอย่างมีนัยสำคัญ การ์ดนี้อ่านจาก BRL Working Paper No. 11
---
# The Influence of Stablecoin Issuances on Cryptocurrency Markets

- **ผู้เขียน:** Lennart Ante, Ingo Fiedler, Elias Strehle (Blockchain Research Lab และ University of Hamburg)
- **ปีและที่เผยแพร่:** working paper ลงวันที่ 15 มิถุนายน 2020 ในชุด BRL Working Paper Series No. 11 ของ Blockchain Research Lab ฉบับตีพิมพ์อยู่ใน Finance Research Letters (OpenAlex ลงปี 2020 ส่วน URL ของ IDEAS/RePEc ระบุเล่ม 41 ปี 2021 ยังไม่ได้ตรวจกับหน้าสำนักพิมพ์) มีฉบับ SSRN ด้วย (doi 10.2139/ssrn.3626969, OpenAlex W3122244354)
- **ลิงก์:** https://doi.org/10.1016/j.frl.2020.101867 · ฉบับที่อ่าน: https://www.blockchainresearchlab.org/wp-content/uploads/2020/05/The_Influence_of_Stablecoin_Issuances_on_Cryptocurrency_Markets_BRL_Working_Paper_No_11.pdf
- **ประเภท:** เปเปอร์วิชาการ (ฉบับสั้นแบบ letter)
- **ตอบคำถามใน watchlist:** Q5
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว แต่เป็น **ฉบับ working paper ของ Blockchain Research Lab (BRL Working Paper No. 11, 15 มิถุนายน 2020, 15 หน้า)** ครบทุกส่วน คือ บทคัดย่อ Section 1–4, Table 1–3, Figure 2 และรูปรายเหรียญ (ในไฟล์ตั้งชื่อซ้ำว่า "Figure 2" แต่ข้อความเรียก Figure 3), ภาคผนวก Table A.1–A.4 และ Declarations ได้จากเว็บของ Blockchain Research Lab ซึ่งเป็นสถาบันของผู้เขียน **ยังไม่ได้อ่านฉบับตีพิมพ์ใน Finance Research Letters** เพราะ OpenAlex ระบุว่าปิด (oa_status: closed) ตัวเลขทั้งหมดในการ์ดนี้มาจากฉบับ working paper และอ้างหัวข้อ ตาราง หรือหน้าของฉบับนั้น
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
งานนี้ถามว่าการออก (mint) stablecoin ใหม่สัมพันธ์กับผลตอบแทนของ crypto หลักในชั่วโมงก่อนและหลังการออกอย่างไร โดยตั้งสมมติฐานห้าข้อ ได้แก่ มี abnormal return เป็นบวกก่อนการออก มี abnormal return เป็นบวกพร้อมหรือหลังการออก ผลเพิ่มตามขนาดการออก ผลเหมือนกันทุก stablecoin และผลเหมือนกันทุก crypto (Section 1 หน้า 3) ข้อค้นพบหลักคือราคาของ crypto ลงอย่างมีนัยสำคัญในช่วงก่อนการออก แล้วมี abnormal return เป็นบวกใน 24 ชั่วโมงก่อนและหลังการออก ผลต่างกันตาม stablecoin และขนาดการออกไม่ได้อธิบาย abnormal return ผู้เขียนสรุปว่า *"stablecoin issuances contribute to price discovery and market efficiency of cryptocurrencies"* (บทคัดย่อ)

## ทำที่ไหน
- **ตลาด:** crypto สี่ตัว คือ Bitcoin, Ethereum, Ripple และ Litecoin ใช้ราคาปิดรายชั่วโมงจาก exchange Bitstamp ซึ่งดึงจาก cryptodatadownload.com (Section 2 หน้า 4) แหล่งนี้ดาวน์โหลดได้ฟรี
- **ช่วงเวลา:** เมษายน 2019 ถึงมีนาคม 2020 (Section 2)
- **เหตุการณ์:** การออก stablecoin ครั้งละอย่างน้อย 1 ล้านดอลลาร์ ข้อความ Section 2 เขียนว่าพบ 566 ครั้ง และตัดออกหนึ่งครั้ง คือการออก USDT 5 พันล้านบน TRON เมื่อ 13 กรกฎาคม 2019 ที่ออกผิดและเผาทิ้งทันที (เชิงอรรถ 3) เหลือ 565 ครั้ง (Table 1)
- **stablecoin เจ็ดตัว (Table 1):** USDC 191 ครั้ง, HUSD 110 ครั้ง, USDT 104 ครั้ง, PAX 83 ครั้ง, BUSD 51 ครั้ง, DAI 11 ครั้ง, GUSD 6 ครั้ง ขนาดเฉลี่ยต่อครั้งรวมทุกตัว 11.01 ล้านดอลลาร์ (มัธยฐาน 2.02 ล้าน) USDT ใหญ่ที่สุด เฉลี่ย 41.45 ล้าน (สูงสุด 302.28 ล้าน) ส่วน HUSD เฉลี่ยเพียง 1.52 ล้าน ผู้เขียนเขียนว่าเจ็ดตัวนี้มีส่วนแบ่งมูลค่าตลาด 98% ของ stablecoin ในเดือนมิถุนายน 2020 โดย Tether ตัวเดียว 85% (Section 2)
- **blockchain สี่สาย:** Bitcoin/Omni (omniexplorer.info), Ethereum (etherscan.io), TRON (tronscan.org) และ EOS (bloks.com) เก็บข้อมูลการออกจาก block explorer ซึ่งเปิดให้ดูฟรี (Section 2) การออก USDT 60% อยู่บน TRON (เฉลี่ยครั้งละ 18 ล้าน) 38% บน Ethereum (เฉลี่ยครั้งละ 72 ล้าน) และราว 1% ต่อสายบน Omni และ EOS ส่วน stablecoin อื่นออกบน Ethereum อย่างเดียว (Section 2 หน้า 4)
- **ข้อมูล peg:** Table A.4 ใช้ราคา stablecoin ณ นาทีที่ออก 446 ครั้ง (ไม่มี HUSD เพราะ *"lack of data"*) งานไม่ได้ระบุแหล่งราคาของ stablecoin ในส่วนนี้
- **ความพร้อมของข้อมูลจากผู้เขียน:** *"The datasets used and/or analyzed during the current study are available from the corresponding author on request."* (Declarations หน้า 15)

## ทำอย่างไร
**เหตุผลที่ผู้เขียนอ้าง:** stablecoin ใช้ซื้อขายบน exchange เป็นหลัก ผู้เขียนจึงตั้งว่า *"demand for stablecoins is driven by demand for cryptocurrencies – be it regular investments or arbitrage opportunities – and/or the market regards the issuance of stablecoins as a positive signal regarding the demand for cryptocurrency"* (Section 1 หน้า 2–3) และเชิงอรรถ 1 เสริมว่าตลาดแลก fiat กับ stablecoin โดยตรงมีสภาพคล่องต่ำ arbitrage ข้ามตลาดจึงน่าจะผ่านตลาด Bitcoin

**กลไกการออกที่งานอธิบาย:** stablecoin แบบมีเงินดอลลาร์หนุนจะฝากเงินหนึ่งดอลลาร์ต่อเหรียญที่ออก และเผาเหรียญเมื่อมีการไถ่ถอน (Section 1) Tether มักสร้าง USDT ก้อนใหญ่เข้า treasury ของตัวเองล่วงหน้าเพื่อให้บริการลูกค้าได้ทันที เหรียญเหล่านี้ *"are created but do not immediately come into circulation"* และในหน้า transparency ของ Tether แสดงเป็น "authorized but not issued" (Section 2 และเชิงอรรถ 4)

**วิธีวัด (event study รายชั่วโมง, Section 2):**
1. ใช้ราคาปิดรายชั่วโมงและ log return เพราะผลตอบแทนธรรมดาเบ้ (skewness 1.17 เทียบกับ 0.09 ของ log return)
2. event window คือ 24 ชั่วโมงก่อนถึง 24 ชั่วโมงหลังการออก (49 ชั่วโมง) ชั่วโมงที่ 0 คือราคาปิดของชั่วโมงเต็มแรกหลังการออก (Section 3.1 หน้า 7)
3. estimation window คือชั่วโมงที่ −150 ถึง −30 (121 ชั่วโมง) ใช้ผลตอบแทนเฉลี่ยในช่วงนี้เป็นผลตอบแทนที่คาดไว้ (constant mean model)
4. abnormal return = ผลตอบแทนจริง − ผลตอบแทนเฉลี่ยของ estimation window แล้วรวมเป็น AAR รายชั่วโมงและ CAAR ตามช่วงเวลา
5. ทดสอบความทนทานด้วย estimation window −120 ถึง −30 และ −90 ถึง −30 (Table A.2)
6. แยกผลราย stablecoin (Table 3, Table A.3) regress abnormal return ของ Bitcoin บนขนาดการออก (Section 3.2 หน้า 10 ไม่มีตาราง) และดูว่า stablecoin ซื้อขายเหนือหรือใต้ peg ณ นาทีที่ออก (Table A.4)

งานไม่ได้บอกรายละเอียดว่าสถิติทดสอบคำนวณอย่างไร และไม่ได้บอกว่าจัดการเหตุการณ์ที่ window ซ้อนกันอย่างไร

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ **เหตุการณ์ on-chain ที่ทุกคนเห็นได้** (ธุรกรรม mint บน block explorer) เป็นตัวกำหนดเวลา แทนข่าวหรือประกาศของบริษัท
- ดู **stablecoin เจ็ดตัวพร้อมกัน** แทนการดู Tether ตัวเดียวแบบงานก่อนหน้า และใช้ **ข้อมูลรายชั่วโมง** แทนรายวัน ผู้เขียนระบุว่านี่คือส่วนที่งานเพิ่มเข้าไปในวรรณกรรม (Section 1 หน้า 2)
- ผลที่สำคัญมาจากการเทียบกับ benchmark ที่ติดลบ ผลตอบแทนดิบหลังการออกไม่มีนัยสำคัญ แต่ abnormal return เป็นบวกเพราะช่วงก่อนหน้าราคาลงแรง ผู้เขียนเขียนว่า *"stablecoin issuances do not coincide with significant market returns of cryptocurrencies ... Yet they may still be associated with positive abnormal returns, as issuances are preceded by strongly negative returns."* (Section 3.1 หน้า 4)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-104](../../ideas/I-104.md) mint เข้าคลังกับการโอนออกจากคลัง: แยกเหตุการณ์ของ Ante เป็นสองจังหวะ แล้วดูว่าราคา BTC ตอบสนองจังหวะไหน · ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-105](../../ideas/I-105.md) วัน burn และวันที่ราคาลงเท่ากันแต่ไม่มีการ mint: แยกผลของการ mint ออกจาก benchmark ที่ติดลบใน event study ของ Ante · กลับทิศ, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-106](../../ideas/I-106.md) mint ที่เกิดตอนระบบโอนดอลลาร์ปิด: ใช้วันหยุด Fedwire แยกการ mint ที่มีเงินดอลลาร์เข้าจริงออกจากการ mint ล่วงหน้า · สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-109](../../ideas/I-109.md) ราคา USDT ก่อนการ mint บอกว่าใครดึง: mint ที่ตามหลังราคาเหนือ peg คือ arbitrage ที่ตอบความต้องการ ส่วน mint ที่ peg คือการเตรียมสต็อก · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-118](../../ideas/I-118.md) stablecoin ที่ mint ใหม่คือทุนของ arbitrageur: การ mint ก้อนใหญ่ตามหลัง carry สูง แล้ว carry หดลงโดยราคา spot ไม่ขึ้นตาม · รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
งานนี้เป็น event study ไม่ได้สร้างกลยุทธ์การเทรด จึงไม่มีการหักต้นทุน ตัวเลขทั้งหมดเป็นของผู้เขียน

ตัวเลขหลัก:
- **ราคาลงก่อนการออก:** ผลตอบแทนเฉลี่ยรายชั่วโมงของ Bitcoin ใน estimation window (−150 ถึง −30) เท่ากับ −0.0184% (t = −7.28) ผู้เขียนเขียนว่าเทียบเท่า −2.2% ตลอด 121 ชั่วโมง ส่วน Litecoin ลงแรงที่สุด สะสม −3.4% ทั้งสี่เหรียญติดลบที่ระดับนัยสำคัญ 1% (Table 2, Section 3.1 หน้า 4) ขณะที่ผลตอบแทนเฉลี่ยทั้งปีของทั้งสี่เหรียญไม่ต่างจากศูนย์ (Table 2 แถว Overall returns)
- **ผลตอบแทนดิบรอบการออกไม่มีนัยสำคัญ:** Bitcoin ช่วง 0 ถึง 24 ชั่วโมง เฉลี่ย +0.0047% ต่อชั่วโมง (t = 0.97) ชั่วโมงที่ 0 เฉลี่ย +0.0002% (t = 0.10) (Table 2)
- **CAAR ก่อนการออก (ทั้งตัวอย่าง 565 ครั้ง, Table A.2 main panel):** ช่วง −12 ถึง −1 ชั่วโมง Bitcoin 0.305%, Ethereum 0.394%, Ripple 0.356%, Litecoin 0.473% (ทั้งหมดนัยสำคัญที่ 1%) ช่วง −6 ถึง −1 อยู่ที่ 0.246–0.338% ส่วนช่วง −24 ถึง −1 ของ Bitcoin เท่ากับ 0.227% ไม่มีนัยสำคัญ และของเหรียญอื่นมีนัยสำคัญที่ 10% หรือ 5% เท่านั้น ชั่วโมงที่ −1 ติดลบเล็กน้อยและไม่มีนัยสำคัญทุกเหรียญ
- **CAAR หลังการออก (Table A.2 main panel):** ช่วง 0 ถึง 2 ชั่วโมงไม่มีนัยสำคัญ ช่วง 0 ถึง 12 ชั่วโมงอยู่ที่ 0.331–0.441% และช่วง 0 ถึง 24 ชั่วโมงอยู่ที่ 0.474–0.694% (Bitcoin 0.570%) นัยสำคัญที่ 1% ทุกเหรียญ ผู้เขียนเขียนว่าทั้ง event window สะสมได้ระหว่าง 0.72% (Ripple) ถึง 1.1% (Litecoin) (Section 3.1 หน้า 7)
- **robustness:** เมื่อเปลี่ยน estimation window เป็น −120 ถึง −30 หรือ −90 ถึง −30 CAAR ลดลงเล็กน้อยแต่นัยสำคัญคล้ายเดิม เช่น Bitcoin 0 ถึง 24 ชั่วโมงเป็น 0.540% และ 0.510% (Table A.2)
- **ราย stablecoin (Table A.3, ใช้ Bitcoin):** ก่อนการออก USDT มี CAAR −24 ถึง −1 เท่ากับ 0.878% (นัยสำคัญที่ 1%) และ −12 ถึง −1 เท่ากับ 0.429% (10%) PAX −12 ถึง −1 เท่ากับ 0.541% (1%) BUSD 0.472% (10%) หลังการออก HUSD 0 ถึง 12 ชั่วโมง 1.061% และ 0 ถึง 24 ชั่วโมง 1.476% BUSD 0.680% และ 0.973% (ทั้งหมดนัยสำคัญที่ 1%) USDT 0 ถึง 24 ชั่วโมง 0.627% (10%) DAI และ GUSD มีนัยสำคัญที่ 5% ในช่วง 0 ถึง 12 ชั่วโมง (0.337% และ 2.300%) จากตัวอย่างเพียง 11 และ 6 ครั้ง USDC ซึ่งมีเหตุการณ์มากที่สุด (191 ครั้ง) ไม่มีนัยสำคัญในช่วงใดเลย
- **ผลตอบแทนดิบก่อนการออกต่างกันตาม stablecoin:** 24 ชั่วโมงก่อนการออก HUSD ผลตอบแทนดิบของ Bitcoin ติดลบอย่างมีนัยสำคัญ (ข้อความเขียน −1.4% รวม) ขณะที่ก่อนการออก USDT เป็นบวก (ข้อความเขียน 0.5% รวม, t = 1.78) (Section 3.2 หน้า 7, Table 3)
- **ขนาดการออกไม่มีผล:** *"we do not find any significant effects when regressing abnormal Bitcoin returns on issuance size, neither before nor after the issuance event"* (Section 3.2 หน้า 10) งานไม่ได้แสดงตารางของ regression นี้
- **peg ณ นาทีที่ออก:** ใน 446 ครั้งที่มีข้อมูล stablecoin ซื้อขายเหนือ peg 57% ของครั้ง ต่ำกว่า peg 27% ค่าเฉลี่ยส่วนต่างจาก peg +0.187% USDT เหนือ peg 70% ของครั้ง (เฉลี่ย +0.245%) DAI 91% (เฉลี่ย +0.613%) (Table A.4) ผู้เขียนตีความว่าการออกบางส่วน *"could be triggered by demand from arbitrageurs who step in to exploit a deviation from the price peg"* (Section 3.2 หน้า 10)

ข้อที่ผู้เขียนเขียนไว้เองและการตีความ:
- ผู้เขียนเสนอคำอธิบายสองทางที่งานไม่ได้แยกออกจากกัน คือเงินที่ออกใหม่ถูกใช้ซื้อ crypto หรือความต้องการซื้อ crypto เป็นตัวกระตุ้นให้ออก (Section 3.1 หน้า 7) และอาจมาจาก arbitrage ของ peg (Section 3.2) หรือการใช้ stablecoin เป็นที่พักเงิน (safe haven) (Section 4)
- ผู้เขียนอธิบายว่าขนาดการออกไม่มีผลอาจเป็นเพราะการออกเข้า treasury ก้อนใหญ่ของ Tether ทำให้ผลเบลอ และขนาดของ stablecoin อื่นต่างกันไม่มากพอ (Section 3.2 หน้า 10)

ความไม่ตรงกันภายในเอกสาร (ฉบับ working paper):
- Table 1 ให้ HUSD 110 ครั้ง (รูปราย stablecoin ก็เขียน n = 110) แต่ Table A.3 ให้ 119 ครั้ง สคริปต์บวกจำนวนใน Table 1 ได้ 556 ไม่ใช่ 565 ถ้าใช้ HUSD 119 จะได้ 565 พอดี
- Table 1 ให้สัดส่วน USDC 21.1% แต่ 191 ÷ 565 = 33.8% (สคริปต์คำนวณ) ขณะที่สัดส่วนของตัวอื่นตรงกับจำนวนครั้ง ÷ 565
- Section 3.2 หน้า 10 เขียนว่า *"The lack of significant effects for USDC and GUSD"* แต่ Table A.3 แสดงว่า GUSD มีนัยสำคัญที่ 5% ในช่วง 0 ถึง 12 ชั่วโมง ตัวที่ไม่มีนัยสำคัญหลังการออกเลยคือ USDC และ PAX
- Table A.2 robustness A ให้ Ripple −12 ถึง −1 เท่ากับ 0.03402 (3.4%) ซึ่งต่างจากค่าข้างเคียงราว 0.0034 สิบเท่า น่าจะพิมพ์ผิด
- ข้อความเขียน HUSD −1.4% รวมใน 24 ชั่วโมงก่อนการออก แต่ค่าเฉลี่ยรายชั่วโมงใน Table 3 (−0.000641) × 24 = −1.54% (สคริปต์คำนวณ)
- ยังไม่ได้ตรวจว่าฉบับตีพิมพ์ใน Finance Research Letters แก้จุดเหล่านี้หรือเปลี่ยนตัวเลขหรือไม่

สิ่งที่ยังไม่ได้ตรวจ:
- **ยังไม่ได้ตรวจเรื่อง window ซ้อนกัน:** 565 เหตุการณ์ในราว 12 เดือน (ราว 8,800 ชั่วโมง) เฉลี่ยหนึ่งเหตุการณ์ทุก 15–16 ชั่วโมง (สคริปต์คำนวณ) ขณะที่ event window ยาว 49 ชั่วโมงและ estimation window 121 ชั่วโมง ชั่วโมงเดียวกันจึงถูกนับในหลายเหตุการณ์ และ estimation window ของเหตุการณ์หนึ่งอาจมี event window ของเหตุการณ์อื่นอยู่ งานไม่ได้บอกว่าสถิติทดสอบปรับเรื่องนี้หรือไม่ ซึ่งอาจทำให้ t-statistic สูงเกินจริง
- **ยังไม่ได้ตรวจเรื่อง benchmark:** abnormal return ที่เป็นบวกมาจากการเทียบกับค่าเฉลี่ยที่ติดลบแรงของ 150 ถึง 30 ชั่วโมงก่อนหน้า ผลจึงอ่านได้อีกแบบว่าเป็นการกลับตัวหลังราคาลง (reversal) งานไม่ได้เทียบกับ benchmark แบบอื่น เช่น market model หรือผลตอบแทนศูนย์
- **ยังไม่ได้ตรวจเรื่องเวลาที่ข้อมูลเป็นที่รู้:** CAAR ก่อนการออกเกิดก่อนธุรกรรม mint จะปรากฏบน blockchain จึงใช้เทรดไม่ได้โดยตรงถ้าไม่มีทางรู้ล่วงหน้า และการออกเข้า treasury ของ Tether ไม่ได้แปลว่าเหรียญเข้าตลาดทันที (เชิงอรรถ 4)
- **ยังไม่ได้ตรวจเรื่องต้นทุนและสภาพคล่อง:** ราคามาจาก Bitstamp exchange เดียว งานไม่ได้ดู spread หรือค่าธรรมเนียม
- **ช่วงตัวอย่างสั้น:** 12 เดือน และจบเดือนมีนาคม 2020 ซึ่งรวมช่วงตลาดร่วงแรงต้นปี 2020

## สายที่มา
- **ต่อยอดจาก (ตามที่งานอ้างใน Section 1):** Wei (2018, Economic Letters) พบว่าการออก Tether กระทบปริมาณการซื้อขายแต่ไม่กระทบผลตอบแทนของ Bitcoin, Griffin and Shams (2018 ฉบับ working paper) พบว่าการออก Tether ตามด้วยการซื้อ Bitcoin ก้อนใหญ่ ดูการ์ด [Is Bitcoin Really Untethered?](2020-griffin-tether-bitcoin.md), Lyons and Viswanath-Natraj (2020a บทความ VoxEU และ 2020b "What Keeps Stablecoins Stable?") ไม่พบหลักฐานเป็นระบบว่าการออก Tether กระทบราคา Bitcoin และ Ethereum แต่พบว่าการออกสัมพันธ์กับโอกาส arbitrage เมื่อ stablecoin ซื้อขายเหนือ peg (ยังไม่ได้ทำการ์ด) และงานเรื่อง stablecoin เป็น safe haven (Baur and Hoang 2020; Wang et al. 2020)
- **วิธี event study:** อ้าง Armitage (1995) เรื่องความยาว estimation window (Section 2)
- **ความสัมพันธ์กับ Griffin and Shams:** ผู้เขียนเขียนว่าการที่ราคาลงก่อนการออกแล้วทรงตัวหลังการออกเป็น *"a finding similar to Griffin and Shams (2018)"* (Section 4)
- **มีผู้ต่อยอดแล้ว:** ยังไม่ได้ไล่ในรอบนี้ OpenAlex นับการอ้างอิงฉบับ FRL ได้ 205 ครั้ง ณ วันที่ทำการ์ด งาน stablecoin อื่นที่รอทำการ์ดอยู่ใน `research/papers/updates/2026-12-10-q5-backfill.md` หัวข้อ "stablecoin issuance"

## แปลงเป็นการเทรดได้ไหม
งานนี้ไม่ได้ทดสอบกลยุทธ์ แต่ผลอ่านได้สามแบบ:
- **เป็นตัวกรองหรือสัญญาณหลังเหตุการณ์ on-chain:** ส่วนที่รู้ได้ทันเวลาคือหลังธุรกรรม mint ปรากฏ CAAR ช่วง 0 ถึง 2 ชั่วโมงไม่มีนัยสำคัญ แต่ช่วง 0 ถึง 24 ชั่วโมงเป็นบวก 0.47–0.69% (Table A.2) แปลว่าถ้าผลนี้ยังอยู่ หน้าต่างที่สนใจคือหลายชั่วโมงหลังการออก ไม่ใช่ทันที อย่างไรก็ตามผลตอบแทนดิบใน 0 ถึง 24 ชั่วโมงไม่มีนัยสำคัญ (Table 2) ส่วนที่ "เป็นบวก" จึงขึ้นกับว่าเทียบกับอะไร
- **เป็นสัญญาณ reversal ที่มีเงื่อนไข:** อ่านอีกแบบได้ว่าเมื่อราคาลงต่อเนื่องหลายวันแล้วมีการ mint stablecoin ราคามักหยุดลง ผู้เขียนเขียนว่า *"The negative price trend stops on the day before the issuance"* (Section 4) กลไกที่งานเสนอคือแรงซื้อจากเงินใหม่ที่เข้ามา หรือ arbitrage ของ peg ที่ทำให้ต้องออกเหรียญแล้วขายเหรียญในตลาดรอง (Section 3.2)
- **แยกตาม stablecoin:** ผลไม่เหมือนกันระหว่าง stablecoin (ผู้เขียนปฏิเสธสมมติฐานที่ 4, Section 3.2) ผู้เขียนตีความว่า stablecoin *"are not perfect substitutes to each other"* (Section 4) ถ้าจะใช้เป็นสัญญาณจึงต้องดูแยกตัว
- **เชื่อมกับ Q5:** การออกเพราะ peg อยู่เหนือหนึ่งดอลลาร์เป็นแรงที่เกิดจากกลไกของ stablecoin เอง ไม่ได้มาจากมุมมองต่อราคา crypto งานนี้วัดส่วนต่างจาก peg ณ นาทีที่ออก (Table A.4) แต่ไม่ได้แยกผลตอบแทนตามว่าการออกครั้งนั้นเกิดเหนือหรือใต้ peg

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลที่รายย่อยเข้าถึงได้:**
  - **เหตุการณ์ mint:** block explorer สาธารณะ (etherscan, tronscan) แบบที่งานใช้ ดูได้ฟรีแต่ต้องเขียนตัวดึงเอง ส่วน DefiLlama stablecoins ดาวน์โหลดได้จาก environment นี้ ให้ circulating supply แยกตาม chain ในระดับรายวัน ใช้ประมาณการเพิ่ม supply ได้แต่ไม่ได้ให้เวลาระดับชั่วโมงของธุรกรรม mint
  - **ราคารายชั่วโมง:** งานใช้ Bitstamp จาก cryptodatadownload.com ซึ่งฟรี ใน environment นี้ดาวน์โหลด `data.binance.vision` (klines ทุก timeframe, funding, metrics) และ public API ของ OKX และ Deribit ได้ ส่วน `api.binance.com` ถูกบล็อก (451)
  - **ราคา stablecoin เทียบ peg:** งานไม่ได้บอกแหล่ง คู่ stablecoin กับ stablecoin บน `data.binance.vision` อาจใช้แทนได้บางส่วน แต่ยังไม่ได้ตรวจว่ามีคู่ใดบ้างในช่วงที่ต้องการ
- **ความถี่เทียบกับค่าธรรมเนียม:** ขนาดผลที่รายงานอยู่ราว 30–70 basis points ต่อเหตุการณ์ในหน้าต่าง 12–24 ชั่วโมง (Table A.2) ก่อนหักต้นทุน และเหตุการณ์เกิดเฉลี่ยราววันละหนึ่งถึงสองครั้งในช่วงตัวอย่าง งานไม่ได้หักค่าธรรมเนียมหรือ spread จึงยังไม่ได้ตรวจว่าเหลือพอสำหรับรายย่อยหรือไม่
- **สิ่งที่งานเปิดไว้:** งานไม่ได้แยกเหตุการณ์ตาม peg ณ เวลาออก ไม่ได้แยกการออกเข้า treasury ของ Tether ออกจากการออกที่เข้าตลาดจริง ไม่ได้ดูการไถ่ถอน (burn) และไม่ได้ดูช่วงหลังมีนาคม 2020 เมื่อ supply ของ stablecoin ขยายตัวมาก ผู้เขียนเองชี้ว่าความต่างระหว่าง stablecoin *"may be due to arbitrage opportunities or the use of stablecoins as a safe haven"* (Section 4) แต่ไม่ได้ทดสอบแยก
