# Text-Based Network Industries and Endogenous Product Differentiation

- **ผู้เขียน:** Gerard Hoberg (University of Southern California), Gordon M. Phillips (Dartmouth College)
- **ปีและที่เผยแพร่:** Journal of Political Economy เล่ม 124 ฉบับที่ 5 (ตุลาคม 2016) หน้า 1423–1465 · DOI 10.1086/688176 · OpenAlex W3123123374 · ฉบับ working paper: NBER Working Paper 15991 (พฤษภาคม 2010, DOI 10.3386/w15991, OpenAlex W2889990150) และ SSRN 1520062 จากผลค้นเว็บ ฉบับ working paper เคยใช้ชื่อ "Dynamic Text-Based Industry Classifications and Endogenous Product Differentiation" (ยังไม่ได้ตรวจกับต้นฉบับ)
- **ลิงก์:** https://doi.org/10.1086/688176 · https://www.nber.org/papers/w15991 · ข้อมูล: https://hobergphillips.tuck.dartmouth.edu/
- **ประเภท:** เปเปอร์วิชาการ
- **ตอบคำถามใน watchlist:** Q1 (เครือข่ายคู่แข่งจากข้อความ ไม่ได้มาจากราคา)
- **สถานะการตรวจ:** อ่านบทคัดย่อ (ฉบับวารสารและฉบับ NBER 2010 จาก OpenAlex) ร่วมกับแหล่งทุติยภูมิสามแหล่ง: (ก) Readme ของ TNIC-3 และหน้าเว็บ Hoberg-Phillips Data Library ซึ่งผู้เขียนเขียนเอง (ข) สไลด์สอน "Python Exercise" ของ Gordon Phillips (Fall 2024) ในไฟล์ computational_linguistics_exercise.zip จากเว็บเดียวกัน ซึ่งเขียนว่าทำซ้ำ TNIC ปีหนึ่งจากงานนี้ (ค) คำอธิบายงานนี้ใน Hoberg et al. 2026 และ Vamvourellis et al. 2023 ซึ่งอ่านฉบับเต็มแล้ว ฉบับเต็มของงานนี้เข้าไม่ได้: nber.org อยู่ในสถานะ maintenance, core.ac.uk และ Dartmouth Digital Commons ตอบด้วยหน้า Cloudflare challenge (403) ไม่ได้พยายามผ่าน
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
สร้างการจัดอุตสาหกรรมแบบใหม่จากคำอธิบายผลิตภัณฑ์ใน 10-K ที่ให้แต่ละบริษัทมีกลุ่มคู่แข่งของตัวเอง และเปลี่ยนได้ทุกปี:

- *"We study how firms differ from their competitors using new time-varying measures of product similarity based on text-based analysis of firm 10-K product descriptions."* (บทคัดย่อฉบับวารสาร)
- *"This year-by-year set of product similarity measures allows us to generate a new set of industries in which firms can have their own distinct set of competitors."* (บทคัดย่อฉบับวารสาร)
- ข้อค้นพบด้านเศรษฐศาสตร์: *"firm R&D and advertising are associated with subsequent differentiation from competitors, consistent with theories of endogenous product differentiation."* (บทคัดย่อฉบับวารสาร)

## ทำที่ไหน
- บริษัทจดทะเบียนสหรัฐฯ (NYSE, AMEX, NASDAQ) ที่มีข้อมูลทั้ง CRSP และ Compustat (Readme TNIC-3)
- บทคัดย่อฉบับ NBER 2010: *"product descriptions from 50,673 firm 10-K statements filed yearly with the Securities and Exchange Commission"* ฉบับวารสารไม่ระบุจำนวน ยังไม่ได้ตรวจตัวเลขในฉบับวารสาร
- ช่วงเวลาของข้อมูลที่เผยแพร่: Readme บอกว่าใช้ 10-K *"from 1996 to present"* ส่วนหน้าแรกของเว็บข้อมูลบอก *"overall coverage now 1989 to 2023"* (สองแหล่งไม่ตรงกัน อาจเพราะหน้าแรกนับรวมชุดข้อมูลอื่น ยังไม่ได้ตรวจ) ช่วงตัวอย่างในตัวงาน: ยังไม่ได้ตรวจ
- 10-K ฟรีจาก EDGAR ข้อมูล TNIC ดาวน์โหลดได้จากเว็บของผู้เขียน ส่วน CRSP และ Compustat ต้องซื้อ

## ทำอย่างไร
จาก Readme ของ TNIC-3 (ผู้เขียนเขียนเอง):
1. **ใช้ส่วนอธิบายธุรกิจ (Item 1) ของ 10-K** เพราะเป็นข้อความที่กฎหมายบังคับ: *"Item 101 of Regulation S-K legally requires that firms describe the significant products they offer to the market"*
2. **เลือกเฉพาะคำนาม:** *"The words used to construct TNIC industries only include nouns or proper nouns (see paper for details) and we exclude geographic terms."* สไลด์สอนของ Phillips (สไลด์ 24) เขียนว่า "Keep only nouns" หลังตัด stopword
3. **วัดความคล้ายด้วย cosine:** *"This is done using the cosine similarity method, which is applied after basic screens to eliminate common words are applied"* ได้ค่าระหว่าง 0 ถึง 1 ต่อทุกคู่บริษัททุกปี สไลด์สอน (สไลด์ 26) เขียนขั้นตอนว่า "Document all firms’ word presence 0,1 in a matrix" แล้ว "Compute pairwise cosine similarity score" แปลว่าใช้ว่ามีคำหรือไม่มี (0/1) ไม่ใช่จำนวนครั้ง (ข้อสรุปจากสไลด์ ยังไม่ได้ตรวจกับตัวงาน)
4. **ตัดเกณฑ์ให้หยาบเท่า SIC:** *"the likelihood of two randomly drawn firms being deemed related in their TNIC-3 is also 2.05%"* เท่ากับโอกาสที่สองบริษัทสุ่มจะอยู่ใน SIC 3 หลักเดียวกัน
5. **ตัดความสัมพันธ์แนวดิ่ง:** *"TNIC industries are also purged for vertical relationships from the input/output tables (see paper for details)."*

ผลคือเครือข่าย ไม่ใช่กลุ่ม: A ใกล้ B และ B ใกล้ C ไม่ได้แปลว่า A ใกล้ C (ข้อนี้จากความจำ ยังไม่ได้ตรวจกับตัวงาน แต่ตรงกับคำอธิบายในหน้าเว็บว่าคู่แข่ง *"analogous to networks or a "Facebook" circle of friends"*)

## ต่างจากวิธีทั่วไปตรงไหน
- รหัสอุตสาหกรรมเดิม (SIC, NAICS) จัดบริษัทลงกล่องตายตัว TNIC ให้แต่ละบริษัทมีเพื่อนบ้านของตัวเองและเปลี่ยนรายปี
- เป็นการยกเครื่องมือจาก information retrieval (vector ของคำ + cosine) มาใช้ตอบคำถามเศรษฐศาสตร์อุตสาหกรรม

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-079](../../ideas.md#i-079) ความหนาแน่นของพื้นที่ข้อความในธีม crypto: ธีมที่เหรียญเขียนเอกสารเหมือนกันมากขึ้น ขยับพร้อมกันแล้วกลับตัวพร้อมกัน · ข้อมูลเดิม กลไกใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-082](../../ideas.md#i-082) คู่ที่ LSA เชื่อมแต่คำนามตรงไม่เชื่อม: บริษัทที่ขายของเดียวกันด้วยศัพท์ต่างกัน ข่าวเดินช้าระหว่างกัน · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-086](../../ideas.md#i-086) สองโมเดลให้เพื่อนบ้านไม่ตรงกัน: บริษัทที่ตัวตนกำกวมถูก flow ของสองกลุ่มลากสลับกัน · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-094](../../ideas.md#i-094) ให้โมเดลภาษาทายว่าสองบริษัทจะถูกกองทุนถือร่วมแค่ไหน: ส่วนที่ทายไม่ได้คือการถือร่วมที่ไม่มีเหตุผลทางธุรกิจ ซึ่งกลับตัว · รวมสองงาน, ข้อมูลเดิม กลไกใหม่, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-096](../../ideas.md#i-096) เหรียญสองแบบ: ถือร่วมแต่เอกสารไม่เหมือนกัน กลับตัว ส่วนเอกสารเหมือนกันแต่ไม่ถือร่วม ตามกัน (ต่อจาก I-078) · รวมสองงาน, สลับตลาด, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-100](../../ideas.md#i-100) ใครจะถูกซื้อ: บริษัทเล็กที่คำอธิบายผลิตภัณฑ์ใกล้บริษัทใหญ่ที่มีเงินสดมาก · ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-101](../../ideas.md#i-101) คู่แข่งของเป้าหมายหลังประกาศควบรวม: ตัวถัดไปที่จะถูกซื้อ หรือผู้แพ้ที่เจอคู่แข่งแข็งขึ้น · ข้อขัดแย้งเป็นการทดสอบ, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-104](../../ideas.md#i-104) TNIC ไทยจาก 56-1 One Report: หุ้นที่ธุรกิจจริงอยู่คนละกลุ่มกับหมวดของ SET ถูกเงินตามหมวดลากแล้วกลับ และตามข่าวของเพื่อนบ้านจริงช้า · สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-105](../../ideas.md#i-105) TNIC ของเหรียญ: เพื่อนบ้านจากคำนามในเอกสารโปรเจกต์ เทียบกับ category ที่เทรดเดอร์ใช้เป็นตะกร้า · สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-106](../../ideas.md#i-106) เส้นที่ TNIC ตัดทิ้ง: คู่ที่ข้อความคล้ายแต่สัมพันธ์แนวดิ่ง คือแผนที่ลูกค้า–ซัพพลายเออร์ที่ได้ฟรี · ข้อจำกัดเป็นไอเดีย, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-107](../../ideas.md#i-107) ความเร็วที่บริษัทแยกตัวจากคู่แข่ง: ตัวเลขที่ Hoberg & Phillips ใช้ตอบคำถามเศรษฐศาสตร์ แต่ยังไม่ได้เทียบกับราคา · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา, กลับทิศ · สถานะ: เปิด
- [I-116](../../ideas.md#i-116) วันที่ข่าวร้ายของ changer ถูกเปิดเผย: หุ้นที่กองทุนถือร่วมโดนขายตามแล้วกลับ ส่วนคู่แข่งที่ข้อความคล้ายลงแล้วไม่กลับ · รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด

## ผลและข้อจำกัด
- ผู้เขียนรายงาน (บทคัดย่อฉบับวารสาร): คู่แข่งชุดใหม่ *"explain specific discussion of high competition, rivals identified by managers as peer firms, and changes to industry competitors following exogenous industry shocks."* ฉบับ NBER 2010 เขียนว่าอธิบาย *"firm characteristics such as profitability and leverage than do existing classifications"* ได้ดีกว่า
- คำอธิบายจากงานอื่นที่อ่านฉบับเต็มแล้ว: Vamvourellis et al. 2023 (หน้า 2) เขียนว่างานนี้ *"demonstrated that their classification outperformed SIC and NAICS in terms of similar profitability, sales growth, and market risk."* ส่วน Hoberg et al. 2026 (หน้า 15 ของ PDF) รายงาน recall ของคู่แข่งที่บริษัทระบุเอง 31.39% สำหรับ TNIC เทียบ 47.94% สำหรับ ETNIC (Doc2Vec) ในปี 2016
- **ความไม่ตรงกันเรื่องตัววัด:** Readme และสไลด์ของผู้เขียนบอกว่าใช้ cosine แต่ Hoberg et al. 2026 (หน้า 15 ของ PDF) เขียนว่า *"TNIC uses a bag-of-words approach and Jaccard similarity without any sophisticated techniques for filtering and normalizing data."* และหน้า 7 เขียนว่างานนี้ *"represented companies by the words that occurred in the business description section"* ถ้าใช้ vector แบบ 0/1 ตามสไลด์ cosine กับ Jaccard จะเรียงลำดับคู่ใกล้เคียงกันมากแต่ไม่เท่ากัน ต้องอ่านฉบับเต็มก่อนเขียนบทว่าใช้ตัวไหน
- **ยังไม่ได้ตรวจเรื่อง look-ahead:** Readme Technical Note 3 เขียนว่า *"The data contained here is not lagged."* ปีในฐานข้อมูลคือปีสิ้นงวดบัญชี ไม่ใช่วันที่ 10-K เผยแพร่ ผู้ใช้ต้องเลื่อนเวลาเอง
- ยังไม่ได้ตรวจเรื่อง: ช่วงตัวอย่าง ตารางผล การทดสอบ R&D และโฆษณา และข้อจำกัดที่ผู้เขียนระบุเองในตัวงาน
- งานนี้ไม่ได้เป็นงานเรื่องผลตอบแทนหุ้นหรือกลยุทธ์ (ตามบทคัดย่อ) ต้นทุนการเทรดจึงไม่เกี่ยว

## สายที่มา
- **ต่อยอดจาก:** [Hoberg & Phillips (2010)](2010-hoberg-mergers-text.md) ซึ่ง Readme ระบุว่าเป็นหนึ่งในสองงานที่สร้างข้อมูลนี้ OpenAlex บันทึกว่างานนี้อ้าง RFS 2010 และ [Loughran & McDonald (2011)](2011-loughran-liability-dictionary.md) (metadata ยังไม่ได้เห็นรายการอ้างอิงจริง) ไม่พบ Salton (1975) ในรายการอ้างอิงตาม OpenAlex
- **ผู้ต่อยอดที่ตรวจแล้วในข้อความจริง:**
  - [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) อ้างงานนี้เป็น [19] (หน้า 2 และรายการอ้างอิง หน้า 8)
  - [Hoberg et al. 2026 (WTNIC)](2026-hoberg-website-competitor-networks.md) อ้างงานนี้หลายจุด (หน้า 5, 7, 13, 15 และรายการอ้างอิง หน้า 25 ของ PDF) ใช้ TNIC เป็น benchmark และเก็บ 10-K ตาม protocol ของงานนี้
  - ETNIC (Hoberg & Phillips 2025, Journal of Finance) เป็นรุ่น Doc2Vec ของ TNIC ตามหน้าเว็บข้อมูลและ Hoberg et al. 2026 (ไม่มีการ์ด)
- [Lazy Prices](2020-cohen-lazy-prices.md) **ไม่ได้อ้างงานนี้** (Gerard Hoberg อยู่ในรายชื่อ discussant ในเชิงอรรถขอบคุณเท่านั้น)

## แปลงเป็นการเทรดได้ไหม
ใช้เป็น **ตัวหาความสัมพันธ์** โดยตรง: คู่บริษัทที่ใกล้กันใน TNIC แต่ต่างรหัส SIC เป็นความสัมพันธ์ที่ตลาดอาจมองเห็นน้อยกว่า Hoberg & Phillips มีงานต่อ "Text-Based Industry Momentum" (JFQA 2018) ที่บทคัดย่อใน OpenAlex บอกว่า *"Shocks to less visible peers generate economically large momentum profits"* (บทคัดย่อเท่านั้น ไม่มีการ์ด) กลไกที่ดึงราคาคือข้อมูลของบริษัทเพื่อนบ้านไหลมาถึงราคาช้า ไม่ใช่การกลับสู่ค่าเฉลี่ยของ spread

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลฟรี:** TNIC-3, TNIC-2 และ ETNIC มีลิงก์ดาวน์โหลดในหน้าเว็บข้อมูล (ยังไม่ได้ดาวน์โหลดไฟล์ข้อมูล) รหัสบริษัทเป็น gvkey ของ Compustat ซึ่งรายย่อยต้องหาตารางแปลงเป็น ticker เอง
- **ทำซ้ำได้เอง:** ไฟล์ computational_linguistics_exercise.zip (ราว 757 MB) มี notebook Python ดึง 10-K จาก EDGAR ตัด Item 1 เก็บคำนาม แล้วคำนวณ cosine กับตัวอย่าง 61 บริษัท (สไลด์ 18–26) ยังไม่ได้รันโค้ด
- **ความถี่:** 10-K ออกปีละครั้ง เพื่อนบ้านจึงเปลี่ยนปีละครั้ง เหมาะกับสัญญาณที่ถือนาน ต้องเลื่อนเวลาเองเพราะข้อมูลไม่ได้ lag
