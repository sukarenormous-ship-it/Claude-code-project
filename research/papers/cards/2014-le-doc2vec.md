# Distributed Representations of Sentences and Documents (Paragraph Vector / Doc2Vec)

- **ผู้เขียน:** Quoc Le, Tomas Mikolov (Google Inc.)
- **ปีและที่เผยแพร่:** Proceedings of the 31st International Conference on Machine Learning (ICML 2014), Beijing, JMLR W&CP เล่ม 32 (ระบุในหน้า 1 ของไฟล์) · arXiv 1405.4053 ส่งครั้งแรก 16 พ.ค. 2014 ฉบับที่อ่านคือ v2 (22 พ.ค. 2014) หมวด cs.CL
- **ลิงก์:** https://arxiv.org/abs/1405.4053
- **ประเภท:** งานจากสาขาอื่น (การประมวลผลภาษาธรรมชาติ)
- **ตอบคำถามใน watchlist:** Q4 (เครื่องมือที่ ETNIC และ WTNIC ของ Hoberg et al. ใช้กับ 10-K และเว็บไซต์บริษัท)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, หัวข้อ 1, 2.1–2.3, 3.3, 3.4 และ 5 (Discussion) ยังไม่ได้อ่านรายละเอียดการทดลองในหัวข้อ 3.1–3.2 นอกจากคำอธิบายชุดข้อมูล ชื่อ "Doc2Vec" ไม่ปรากฏในงาน (ผู้เขียนเรียก Paragraph Vector) ชื่อนี้มาจากไลบรารีภายหลัง (จากความจำ ยังไม่ได้ตรวจ)
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
เสนอวิธีแปลงข้อความยาวเท่าไรก็ได้ (ประโยค ย่อหน้า เอกสาร) เป็น vector ขนาดคงที่ โดยไม่ต้องมีป้ายกำกับ เพื่อแก้จุดอ่อนของ bag-of-words ที่ผู้เขียนระบุไว้สองข้อ: *"they lose the ordering of the words and they also ignore semantics of the words. For example, “powerful,” “strong” and “Paris” are equally distant."* (บทคัดย่อ หน้า 1)

## ทำที่ไหน
ชุดทดสอบด้านภาษา: Stanford Sentiment Treebank (11,855 ประโยค), IMDB (รีวิวหนัง) และชุดข้อมูลการค้นคืนที่ผู้เขียนสร้างจาก snippet ผลค้นของ 1,000,000 คำค้นยอดนิยม (หัวข้อ 3.3 หน้า 6) ชุดหลังเป็นข้อมูลของ Google ไม่เปิดเผย

## ทำอย่างไร
- **ต่อยอดจาก Word2Vec:** เพิ่ม "คำพิเศษ" หนึ่งตัวต่อเอกสาร vector ของเอกสารถูกฝึกให้ช่วยทายคำในเอกสารนั้น: *"The paragraph token can be thought of as another word. It acts as a memory that remembers what is missing from the current context – or the topic of the paragraph."* (หัวข้อ 2.2 หน้า 3) ผู้เขียนเรียกแบบนี้ว่า PV-DM
- **แบบที่สอง PV-DBOW** (หัวข้อ 2.3): ไม่ใช้คำข้างเคียงเป็นข้อมูลเข้า ให้ vector ของเอกสารทายคำที่สุ่มจากเอกสารโดยตรง ผู้เขียนบอกว่าคล้าย skip-gram
- **ต้องฝึกเพิ่มเมื่อมีเอกสารใหม่:** vector ของเอกสารใหม่ได้จากการรัน gradient descent อีกรอบโดยตรึงค่าอื่นไว้ (หัวข้อ 2.2 หน้า 3, ขั้น "the inference stage")
- **ความคล้ายวัดเป็นระยะทางระหว่าง vector:** ในงานค้นคืน *"we will use paragraph vectors and compute the distances the paragraphs"* (หัวข้อ 3.3 หน้า 6) งานไม่ได้ระบุในส่วนที่อ่านว่าใช้ cosine หรือระยะแบบอื่น
- **คำแนะนำของผู้เขียน:** *"PV-DM alone usually works well for most tasks (with state-of-art performances), but its combination with PV-DBOW is usually more consistent across many tasks that we try and therefore strongly recommended."* (หัวข้อ 2.3 หน้า 4)

## ต่างจากวิธีทั่วไปตรงไหน
ได้ vector ของทั้งเอกสารในขั้นเดียวจากข้อความที่ไม่มีป้าย ต่างจากการเฉลี่ย vector ของคำ ซึ่งผู้เขียนบอกว่า *"loses the word order in the same way as the standard bag-of-words models do"* (หัวข้อ 1 หน้า 2) และต่างจากวิธีที่ต้อง parse ประโยค ซึ่งใช้ได้แค่ระดับประโยค

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-085](../../ideas.md#i-085) เหรียญที่เขียนเอกสารใหม่เข้าหาธีมร้อน: การถูกเพิ่มเข้า category ดันราคา แล้วกลับถ้าโค้ดไม่ได้เปลี่ยนตาม · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, รวมสองงาน · สถานะ: เปิด
- [I-086](../../ideas.md#i-086) สองโมเดลให้เพื่อนบ้านไม่ตรงกัน: บริษัทที่ตัวตนกำกวมถูก flow ของสองกลุ่มลากสลับกัน · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-087](../../ideas.md#i-087) ข้อเสนอ governance ที่ไม่เหมือนข้อเสนอเก่า: แรงขายจาก treasury ที่มาตามเวลาทำงานจริงของข้อเสนอ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-097](../../ideas.md#i-097) ข้อเสนอ buyback และ fee switch ที่ความหมายใกล้ข้อเสนอที่เคยผ่านใน DAO อื่น: แรงซื้อตามกำหนดจาก treasury · ใครถูกบังคับ ใครรู้ช้า, กลับทิศ, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
- งานค้นคืน (Table 3 หน้า 7): error rate ของ Paragraph Vector 3.82% เทียบ bag-of-words 8.10%, bag-of-bigrams 7.28% และ weighted bag-of-bigrams 5.67% และการเฉลี่ย vector ของคำ 10.25% (error คือสัดส่วนชุดสามย่อหน้าที่วิธีวัดระยะผิด)
- IMDB (หัวข้อ 3.4 หน้า 7): PV-DM อย่างเดียว error 7.63% รวมกับ PV-DBOW ได้ 7.42%
- ข้อจำกัดที่ผู้เขียนระบุเอง (หัวข้อ 3.4 หน้า 7): *"Paragraph Vector can be expensive, but it can be done in parallel at test time."* ใช้เวลาราว 30 นาทีสำหรับเอกสาร 25,000 ฉบับบนเครื่อง 16 core และต้องเลือกขนาดหน้าต่าง (window size) ด้วย cross validation ซึ่งทำให้ error ใน IMDB แกว่ง 0.7%
- จากความจำ ยังไม่ได้ตรวจ: มีงานภายหลัง (Mesnil et al.) รายงานว่าทำซ้ำผล IMDB 7.42% ไม่ได้
- ยังไม่ได้ตรวจ: Table 1–2 ของผลด้าน sentiment

## สายที่มา
- ต่อยอดจาก: [Word2Vec](2013-mikolov-word2vec.md) (ผู้เขียนอ้าง Mikolov et al. 2013 หลายครั้งในหัวข้อ 1 และ 2 และบอกว่า PV-DBOW คล้าย skip-gram) งานนี้ไม่ได้อ้าง LSA หรือ Salton ในส่วนที่อ่าน
- ผู้อ้างงานนี้ที่ตรวจแล้วในข้อความจริง:
  - [BERT](2018-devlin-bert.md) อ้าง "paragraph embeddings (Le and Mikolov, 2014)" ใน Related Work (หน้า 2)
  - [Hoberg et al. 2026 (WTNIC)](2026-hoberg-website-competitor-networks.md) อ้าง "Doc2Vec (Le and Mikolov (2014))" (หน้า 8 ของ PDF) และใส่ในรายการอ้างอิง (หน้า 25) งานเดียวกันบอกว่า ETNIC ของ Hoberg & Phillips (2025) ก็สร้างจาก Doc2Vec บน 10-K (หน้า 5)
  - [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) พูดถึงงานที่ใช้ Doc2Vec กับ 10-K แต่ไม่ได้อ้าง Le & Mikolov ในรายการอ้างอิง (ค้นแล้วไม่พบ)

## แปลงเป็นการเทรดได้ไหม
ตัวงานไม่เกี่ยวกับตลาด ในสายการเงินถูกใช้เป็น **ตัวหาความสัมพันธ์** ระหว่างบริษัทจากข้อความ (ETNIC, WTNIC) โดยเฉพาะเมื่อฝึกบนคลังข้อความของโดเมนเอง ซึ่ง [Hoberg et al. 2026](2026-hoberg-website-competitor-networks.md) รายงานว่าชนะ RoBERTa ในข้อมูลเว็บไซต์

## ช่องว่างสำหรับรายย่อย
- ฝึกบน CPU ได้ ใช้ไลบรารีฟรี
- เพราะ vector ของเอกสารใหม่ต้อง "ฝึกเพิ่ม" ผลจึงขึ้นกับ random seed และจำนวนรอบ การวัดว่าเพื่อนบ้านของบริษัทเปลี่ยนเพราะธุรกิจเปลี่ยนหรือเพราะสุ่มต่างกันจึงเป็นการทดสอบที่ต้องทำก่อนใช้ (ข้อสังเกตของผู้ช่วย ยังไม่ได้ทดสอบ)
- ถ้าฝึกโมเดลด้วยข้อความทุกปีพร้อมกัน จะมี look-ahead Hoberg et al. (2026) เขียนถึง ETNIC ว่า *"The network is trained for each year so as to ensure the absence of any look-ahead bias."* (หน้า 5 ของ PDF)
