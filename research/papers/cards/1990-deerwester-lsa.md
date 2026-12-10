# Indexing by Latent Semantic Analysis

- **ผู้เขียน:** Scott Deerwester (University of Chicago), Susan T. Dumais, George W. Furnas, Thomas K. Landauer (Bell Communications Research), Richard Harshman (University of Western Ontario)
- **ปีและที่เผยแพร่:** Journal of the American Society for Information Science เล่ม 41 ฉบับที่ 6 (กันยายน 1990) หน้า 391–407 · DOI 10.1002/(SICI)1097-4571(199009)41:6<391::AID-ASI1>3.0.CO;2-9 · OpenAlex W2147152072 · ต้นฉบับระบุ "Received August 26, 1987; revised April 4, 1988"
- **ลิงก์:** ฉบับที่อ่าน (สแกนฉบับวารสาร 17 หน้า จากเว็บรายวิชาของ CMU): https://www.stat.cmu.edu/~cshalizi/350/2008/readings/Deerwester-et-al.pdf · ฉบับต้นฉบับก่อนพิมพ์ที่ Microsoft Research เก็บไว้: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/08/JASIS90.pdf
- **ประเภท:** งานจากสาขาอื่น (information retrieval)
- **ตอบคำถามใน watchlist:** Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, Introduction และ Deficiencies (หน้า 391–392), ส่วน SVD และการตอบคำค้น (หน้า 394–396), ผล MED และ CISI (หน้า 400–403 เฉพาะย่อหน้าสรุปผล), Conclusions and Discussion (หน้า 404–405) ข้อความได้จาก OCR ของฉบับสแกน ยังไม่ได้อ่านตัวอย่างเชิงตัวเลขและภาคผนวกคณิตศาสตร์
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
แก้ปัญหาที่การค้นเอกสารด้วยการจับคู่คำตรงๆ พลาด เพราะคนใช้คำต่างกันพูดถึงเรื่องเดียวกัน และคำเดียวมีหลายความหมาย:

- *"users want to retrieve on the basis of conceptual content, and individual words provide unreliable evidence about the conceptual topic or meaning of a document."* (Introduction หน้า 391)
- ตัวเลขที่ใช้จูงใจ: *"two people choose the same main key word for a single well-known object less than 20% of the time"* (หน้า 392 อ้าง Furnas et al. 1987)

## ทำที่ไหน
ชุดทดสอบมาตรฐานของงานค้นคืน ได้แก่ MED (เมทริกซ์ 5,823 คำ × 1,033 เอกสาร กับคำค้น 30 ข้อ, หน้า 400) และ CISI (1,460 เอกสาร, หน้า 403) เทียบกับการจับคู่คำตรง (term matching), ระบบ SMART และระบบของ Voorhees

## ทำอย่างไร
1. สร้างเมทริกซ์คำ × เอกสาร
2. แยกเมทริกซ์ด้วย singular-value decomposition แล้วเก็บไว้แค่ราว 100 มิติ: *"The particular technique used is singular-value decomposition, in which a large term by document matrix is decomposed into a set of ca. 100 orthogonal factors from which the original matrix can be approximated by linear combination."* (บทคัดย่อ หน้า 391)
3. คำและเอกสารอยู่ในพื้นที่เดียวกัน ความคล้ายคือ cosine: *"The result can still be represented geometrically by a spatial configuration in which the dot product or cosine between vectors representing two objects corresponds to their estimated similarity."* (หน้า 395)
4. คำค้นถูกแปลงเป็น "เอกสารเทียม" แล้วคืนเอกสารที่ cosine สูง: *"Queries are represented as pseudo-document vectors formed from weighted combinations of terms, and documents with supra-threshold cosine values are returned."* (บทคัดย่อ)

สมมติฐานสำคัญคือการทิ้งข้อมูลบางส่วนเป็นเรื่องตั้งใจ: *"It is important for the method that the derived k-dimensional factor space not reconstruct the original term space perfectly, because we believe the original term space to be unreliable."* (หน้า 395) ผลคือเอกสารที่ไม่มีคำตรงกันเลยก็ใกล้กันได้ ถ้ารูปแบบการใช้คำโดยรวมคล้ายกัน

## ต่างจากวิธีทั่วไปตรงไหน
วิธีก่อนหน้าถือว่าแต่ละคำเป็นแกนอิสระ: *"In such systems each word type is treated as independent of any other"* (หน้า 392) LSA ให้คำที่มักอยู่ด้วยกันรวมเป็น "แนวคิดเทียม" (artificial concepts) ซึ่งเป็นก้าวแรกจากการนับคำไปสู่การวัดความหมาย

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-081](../../ideas.md#i-081) ข่าวเป็นคำค้น เหรียญเป็นเอกสาร: เหรียญที่เอกสารใกล้ข่าวแต่ไม่ถูกเอ่ยชื่อ ขยับตามช้า · กลไกเดิม ข้อมูลใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-082](../../ideas.md#i-082) คู่ที่ LSA เชื่อมแต่คำนามตรงไม่เชื่อม: บริษัทที่ขายของเดียวกันด้วยศัพท์ต่างกัน ข่าวเดินช้าระหว่างกัน · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-083](../../ideas.md#i-083) ส่วนที่ LSA สร้างกลับไม่ได้คือความเฉพาะตัว: สมาชิก sector ETF ที่ข้อความไม่เหมือนกลุ่ม กลับตัวแรงหลังวันเงินไหลออก · ข้อจำกัดเป็นไอเดีย, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-084](../../ideas.md#i-084) LSA บนเมทริกซ์ wallet × เหรียญ: แทนการนับถือร่วมดิบและ PPMI ของ I-078 ด้วยปัจจัยแฝงไม่กี่มิติ · กลไกเดิม ข้อมูลใหม่, สลับตลาด, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-104](../../ideas.md#i-104) TNIC ไทยจาก 56-1 One Report: หุ้นที่ธุรกิจจริงอยู่คนละกลุ่มกับหมวดของ SET ถูกเงินตามหมวดลากแล้วกลับ และตามข่าวของเพื่อนบ้านจริงช้า · สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
- MED: precision เฉลี่ย .51 เทียบ .45 ของการจับคู่คำตรง *"which represents a 13% improvement over raw term matching"* (หน้า 400) แต่ผู้เขียนเตือนเองว่าชุด MED *"was specially constructed in a way that may have resulted in unrealistically good results"* (หน้า 402)
- CISI: precision เฉลี่ย .11 ทั้ง LSI และการจับคู่คำตรง ผู้เขียนสรุปว่า latent structure *"is no more useful than raw term overlap"* ในชุดนี้ (หน้า 403) และ SMART *"results in reliably better performance than LSI"* (หน้า 403) ซึ่งผู้เขียนโยงกับการตัดคำและ stemming ที่ต่างกัน
- ข้อจำกัดที่ผู้เขียนระบุเอง (Conclusions หน้า 405):
  - *"While the LSI method deals nicely with the synonymy problem, it offers only a partial solution to the polysemy problem."* คำที่มีหลายความหมาย เช่น "bank" *"is represented as a weighted average of the different meanings."*
  - *"The initial SVD analysis is time consuming, so we would like a more efficient method of adding new terms and documents."*
  - การค้นต้องเทียบคำค้นกับเอกสารทุกฉบับ (*"the only way documents can be retrieved is by an exhaustive comparison"*)
  - ยังไม่ได้ทดสอบว่า cosine เป็นตัววัดที่ดีที่สุดหรือไม่: *"we have not yet systematically explored any alternatives"* (หน้า 396)

## สายที่มา
- งานก่อนหน้าที่อ้าง (เห็นในรายการอ้างอิง): Salton (1968), Salton & McGill (1983), งาน factor analysis ของ Borko & Bernick (1963) และ Koll (1979) **ไม่ได้อ้าง** Salton, Wong & Yang (1975) ดู [การ์ด Salton](1975-salton-vector-space.md)
- ผู้ต่อยอดในสายเดียวกัน (เชิงแนวคิด ยังไม่ได้ตรวจการอ้างตรง): [Doc2Vec](2014-le-doc2vec.md) ไม่ได้อ้าง LSA ในข้อความที่อ่าน
- งานการเงินที่ใช้ LSA หรือ topic model กับ 10-K: [Hoberg et al. 2026](2026-hoberg-website-competitor-networks.md) ทดลอง LDA เป็นหนึ่งในสี่ตัวเลือก (ตามการ์ดนั้น) ไม่ได้ตรวจว่ามีงานการเงินในชุดนี้ที่ใช้ LSA โดยตรง

## แปลงเป็นการเทรดได้ไหม
ไม่เกี่ยวกับตลาดโดยตรง สิ่งที่ยกไปใช้ได้คือ **ตัวหาความสัมพันธ์** ระหว่างบริษัทที่เขียนถึงธุรกิจด้วยคำต่างกันแต่ทำธุรกิจคล้ายกัน ซึ่ง cosine บนคำดิบมองไม่เห็น

## ช่องว่างสำหรับรายย่อย
- SVD บนเมทริกซ์คำ × 10-K ขนาดไม่กี่พันบริษัททำได้บนเครื่องธรรมดาด้วยไลบรารีฟรี
- ข้อจำกัดเรื่องการเพิ่มเอกสารใหม่ (หน้า 405) สำคัญกับการใช้งานจริง ถ้าแยกเมทริกซ์ใหม่ทุกปีด้วยข้อมูลทั้งชุด แกนของปีก่อนจะถูกกำหนดด้วยข้อมูลที่ยังไม่เกิด (ข้อสังเกตของผู้ช่วยเรื่อง look-ahead ยังไม่ได้ทดสอบ)
