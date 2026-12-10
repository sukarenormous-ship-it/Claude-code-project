# When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks

- **ผู้เขียน:** Tim Loughran, Bill McDonald (University of Notre Dame)
- **ปีและที่เผยแพร่:** The Journal of Finance เล่ม 66 ฉบับที่ 1 (กุมภาพันธ์ 2011) หน้า 35–65 · DOI 10.1111/j.1540-6261.2010.01625.x · OpenAlex W2152136804 · working paper SSRN 1331573
- **ลิงก์:** https://doi.org/10.1111/j.1540-6261.2010.01625.x · ฉบับที่อ่าน (PDF ฉบับวารสาร 31 หน้า ที่ University of Technology Sydney เก็บไว้เป็นเอกสารประกอบการสอน): https://www.uts.edu.au/globalassets/sites/default/files/adg_cons2015_loughran-mcdonald-je-2011.pdf · รายการคำ: https://sraf.nd.edu/textual-analysis/
- **ประเภท:** เปเปอร์วิชาการ
- **ตอบคำถามใน watchlist:** Q4 (การอ่านข้อความการเงินด้วยเครื่อง) และ Q1 ทางอ้อม (คำบางคำกลายเป็นตัวแทนของอุตสาหกรรม)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อและบทนำ (หน้า 35–37), Section I (หน้า 37–38), Table I (หน้า 39), Section II.E Term Weighting (หน้า 42–43), Section III (หน้า 43–44), ย่อหน้ากลยุทธ์การเทรดใน Section IV.C (หน้า 55) และ Section V Conclusions (หน้า 61–62) ยังไม่ได้อ่านตารางผลหลัก (Table III–VIII) และส่วนตัวอย่างนอก 10-K
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
ทดสอบว่าพจนานุกรมคำลบที่สร้างมาเพื่อจิตวิทยาและสังคมวิทยา (Harvard-IV-4 TagNeg, H4N) ใช้วัดน้ำเสียงของเอกสารการเงินได้หรือไม่ และพบว่าจัดคำผิดเป็นส่วนใหญ่:

- *"We show that word lists developed for other disciplines misclassify common words in financial text."* (บทคัดย่อ หน้า 35)
- *"almost three-fourths (73.8%) of the negative word counts according to the Harvard list are attributable to words that are typically not negative in a financial context. Words such as tax, cost, capital, board, liability, foreign, and vice are on the Harvard list."* (บทนำ หน้า 36)

ผู้เขียนสร้างรายการคำใหม่หกชุด: negative (Fin-Neg), positive, uncertainty, litigious, strong modal, weak modal (หน้า 37 และ 44)

## ทำที่ไหน
- 10-K และ 10-K405 ของบริษัทสหรัฐฯ ปี 1994–2008 เริ่มจาก 121,217 ฉบับใน EDGAR แล้วกรองเหลือ 50,115 firm-year (Table I หน้า 39) เงื่อนไขกรองรวมถึงราคา ≥ $3, จดทะเบียนใน NYSE/AMEX/Nasdaq และมีอย่างน้อย 2,000 คำ
- 10-K ฟรีจาก EDGAR ราคาและข้อมูลบัญชีจาก CRSP และ Compustat (ต้องซื้อ) รายการคำแจกฟรีที่เว็บของ McDonald

## ทำอย่างไร
- **นับคำแบบ bag of words:** *"Most textual analysis uses a “bag of words” method where a document is summarized in a vector of word counts, and then combined across documents into a term-document matrix."* (หน้า 36–37)
- **สร้างรายการคำจากการอ่านจริง:** ผู้เขียนตรวจทุกคำที่ปรากฏในอย่างน้อย 5% ของ 10-K ปี 1994–2008 แล้วตัดสินว่ามักใช้ในความหมายลบทางการเงินหรือไม่ (หน้า 44) ได้ Fin-Neg 2,337 คำ รวมรูปผันแล้ว (หน้า 36) และใส่รูปผันเองแทนการตัดรากศัพท์ (stemming) เพราะความหมายเปลี่ยนได้ เช่น odd กับ odds (เชิงอรรถ 15 หน้า 43)
- **เลือกรายการยาวโดยตั้งใจ:** ถ้าให้ข้อมูลเลือกคำที่ทำนายผลตอบแทน *"The limitation of this approach is the endogeneity problem that would arise going forward. If, for example, managers know there is a list of words that have a significant negative impact on returns, then they will systematically avoid those words."* (หน้า 44)
- **ถ่วงน้ำหนักคำ (tf.idf):** ผู้เขียนยกแนวคิดจาก information retrieval: *"In the information retrieval literature, a critical first step in the vector space (bag of words) model is the selection of a term weighting scheme."* (Section II.E หน้า 42) ใช้ log ของความถี่คำ ปรับด้วยความยาวเอกสาร และคูณ log(N/df) ตัวอย่างของผู้เขียน: คำว่า loss พบ 1.79 ล้านครั้งและอยู่ในกว่า 90% ของเอกสาร *"It is unlikely that the collective impact of the word loss is more than 179,000 times that of aggravates."* (หน้า 42)

## ต่างจากวิธีทั่วไปตรงไหน
งานก่อนหน้า (Tetlock 2007 และอื่นๆ) ยืมพจนานุกรมจากสาขาอื่นมาใช้ตรงๆ งานนี้ชี้ว่า "ความหมาย" ขึ้นกับโดเมน และคำที่ดูเป็นลบบางคำจริงๆ เป็นชื่ออุตสาหกรรม: *"Other words on the Harvard list, such as mine, cancer, crude (oil), tire, or capital, are more likely to identify a specific industry segment than reveal a negative financial event."* (หน้า 36)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-080](../../ideas.md#i-080) ดัชนีธีมที่คัดหุ้นด้วยการนับคำ: หุ้นที่ข้อความเพิ่งข้ามเกณฑ์ถูกซื้อบังคับในวันปรับดัชนี แล้วกลับตัว · ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-092](../../ideas.md#i-092) ประกาศถอนเหรียญและป้าย monitoring ของ exchange: แรงขายบังคับจนถึงวันถอน แล้วฟื้นหลังวันถอน · ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-093](../../ideas.md#i-093) ตลาดไทย: หุ้นที่ผู้ถือหุ้นใหญ่นำไปค้ำประกันเงินกู้ ถูกบังคับขายเป็นทอดเมื่อราคาลง แล้วฟื้นเมื่อการบังคับขายจบ · ใครถูกบังคับ ใครรู้ช้า, สลับตลาด, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-095](../../ideas.md#i-095) ประโยคที่ถูกแทรกแบบไม่เข้ากับเรื่อง: ใช้ Next Sentence Prediction หาประโยคที่ทนายเติมเข้ามาใน MD&A · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-108](../../ideas.md#i-108) พจนานุกรมการเงินของ crypto: คำที่ตัววัดความรู้สึกทั่วไปอ่านว่าลบแต่ในบริบทของเหรียญไม่ลบ เช่น burn, liquidation, slashing · กลไกเดิม ข้อมูลใหม่, สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-109](../../ideas.md#i-109) ตลาดไทย: น้ำเสียงของคำอธิบายและการวิเคราะห์ของฝ่ายจัดการรายไตรมาส ใช้แทน earnings surprise ของหุ้นที่ไม่มีนักวิเคราะห์ · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-110](../../ideas.md#i-110) ผู้บริหารเลี่ยงคำในรายการ: ช่องว่างระหว่างน้ำเสียงจากรายการคำกับน้ำเสียงจาก embedding กว้างขึ้นหลังรายการถูกเผยแพร่ · ข้อจำกัดเป็นไอเดีย, รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-111](../../ideas.md#i-111) บริษัทที่ชื่ออุตสาหกรรมเป็นคำลบในพจนานุกรมทั่วไป: เหมือง น้ำมันดิบ มะเร็ง ยางรถ ถูกตัวอ่านข่าวที่ใช้พจนานุกรมผิดโดเมนขายผิดทาง แล้วราคากลับ · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา · สถานะ: เปิด

## ผลและข้อจำกัด
- ผู้เขียนรายงาน (บทนำ หน้า 36): แบ่งบริษัทเป็นห้ากลุ่มตามสัดส่วนคำ H4N แล้ว *"produces no discernable pattern"* กับผลตอบแทนช่วงยื่น 10-K ขณะที่ Fin-Neg ให้รูปแบบชัด
- ผู้เขียนรายงาน (หน้า 36–37 และ 62): เมื่อใช้ tf.idf ทั้ง H4N และ Fin-Neg ให้ผลใกล้กัน ผู้เขียนจึงแนะนำให้ถ่วงน้ำหนักเสมอ และแนะนำ Fin-Neg เพื่อเลี่ยงคำที่เป็นตัวแทนอุตสาหกรรม
- **กลยุทธ์การเทรดไม่ผ่าน** (Section IV.C หน้า 55): ซื้อหุ้นคำลบน้อย ขายหุ้นคำลบมาก จัดทุกเดือนมิถุนายนตั้งแต่ 1997 ถือ 12 เดือน *"Although the alphas across the four regressions are positive, none of the values are statistically significant."*
- ข้อจำกัดที่ผู้เขียนระบุเอง:
  - *"The prevalence of polysemes in English—words that have multiple meanings—makes an absolute mapping of specific words into financial sentiment impossible."* (หน้า 36)
  - *"Tone could simply proxy for other contemporaneous information—such as the accounting numbers revealed in the 10-K—that drives returns."* (Conclusions หน้า 62)
  - คำลบไม่ได้จัดการการปฏิเสธ (negation) จัดการเฉพาะคำบวก (หน้า 44)
- ยังไม่ได้ตรวจเรื่อง: รายการคำสร้างจาก 10-K ทั้งช่วง 1994–2008 แล้วใช้ทดสอบกับช่วงเดียวกัน จึงมีข้อมูลอนาคตอยู่ในการเลือกคำ (ข้อสังเกตของผู้ช่วย ยังไม่ได้ตรวจว่าผู้เขียนทดสอบนอกช่วงหรือไม่) และต้นทุนการเทรดของกลยุทธ์ใน IV.C ซึ่งไม่มีนัยสำคัญอยู่แล้วก่อนหักต้นทุน

## สายที่มา
- **ต่อยอดจาก:** Tetlock (2007), Tetlock, Saar-Tsechansky & Macskassy (2008), Engelberg (2008), Li (2008) (บทนำหน้า 35) และแนวคิด vector space กับ tf.idf จาก information retrieval โดยอ้าง Manning & Schütze (2003), Jurafsky & Martin (2009), Singhal (2009) (เชิงอรรถ 1 หน้า 37 และเชิงอรรถ 13 หน้า 42) **ไม่ได้อ้าง** Salton (ค้นในข้อความแล้วไม่พบ) ดู [การ์ด Salton](1975-salton-vector-space.md)
- อ้าง Hanley & Hoberg (2010) เรื่องข้อความในหนังสือชี้ชวน IPO (เชิงอรรถ 3 หน้า 38) ไม่ได้อ้าง Hoberg & Phillips
- **ผู้ต่อยอดที่ตรวจแล้ว:** [Lazy Prices](2020-cohen-lazy-prices.md) อ้างงานนี้หลายจุด: ใช้ Master Dictionary ของงานนี้สำหรับคำลบ ความไม่แน่นอน และคำด้านคดีความ (หน้า 12 และ 15 ของฉบับร่าง) ทำความสะอาด 10-K ตามแนวของงานนี้ (หน้า 11) และแสดงว่าตัววัดความคล้ายของตนต่างจากตัววัดน้ำเสียงของงานนี้ (เชิงอรรถ 9 หน้า 9)
- ตาม metadata ของ OpenAlex [Hoberg & Phillips (2016)](2016-hoberg-tnic.md) อ้างงานนี้ (ยังไม่ได้เห็นรายการอ้างอิงจริง)

## แปลงเป็นการเทรดได้ไหม
- ผู้เขียนทดสอบเองแล้วว่าการจัดพอร์ตตามคำลบรายปีไม่ให้ alpha ที่มีนัยสำคัญ (หน้า 55) งานนี้จึงเป็น **เครื่องมือวัด** มากกว่าสัญญาณ
- สำหรับบทนี้ งานนี้ให้บทเรียนเรื่องเครื่องอ่าน: เครื่องมือที่ฝึกหรือสร้างจากข้อความทั่วไปอาจอ่านข้อความการเงินผิด และคำบางคำจับอุตสาหกรรมแทนความหมายที่ตั้งใจวัด ซึ่งเป็นคำถามเดียวกันที่ต้องถามกับ embedding จากโมเดลภาษาทั่วไป (ข้อสังเกตของผู้ช่วย)

## ช่องว่างสำหรับรายย่อย
- รายการคำและ 10-K ที่ทำความสะอาดแล้วแจกฟรีที่ sraf.nd.edu ([Lazy Prices](2020-cohen-lazy-prices.md) หน้า 28 บอกว่าใช้ชุดนี้แล้วผลยิ่งแรงขึ้น)
- ข้อค้นพบว่าคำบางคำเป็นตัวแทนอุตสาหกรรม (หน้า 36, 62) กลับด้านได้: ถ้าต้องการหาบริษัทคล้ายกัน คำเหล่านั้นคือสัญญาณ ไม่ใช่สัญญาณรบกวน
