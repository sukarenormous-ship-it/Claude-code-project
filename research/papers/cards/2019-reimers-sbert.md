# Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks

- **ผู้เขียน:** Nils Reimers, Iryna Gurevych (UKP Lab, Technische Universität Darmstadt)
- **ปีและที่เผยแพร่:** arXiv 1908.10084v1 (27 ส.ค. 2019) หมวด cs.CL · ตีพิมพ์ใน EMNLP-IJCNLP 2019 หน้า 3980–3990 (ตาม OpenAlex W2970641574, DOI 10.18653/v1/D19-1410)
- **ลิงก์:** https://arxiv.org/abs/1908.10084 · โค้ด https://github.com/UKPLab/sentence-transformers (เชิงอรรถ 1 หน้า 1)
- **ประเภท:** งานจากสาขาอื่น (การประมวลผลภาษาธรรมชาติ)
- **ตอบคำถามใน watchlist:** Q4 (เครื่องมือที่ Vamvourellis et al. 2023 พบว่าดีที่สุดในการหาบริษัทคล้ายจาก 10-K)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, หัวข้อ 1, 2, 3, 3.1, 4.3 (Argument Facet Similarity) และ 8 (Conclusion) ยังไม่ได้อ่านตารางผล STS, SentEval และ ablation
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
ทำให้ BERT ใช้หาข้อความที่คล้ายกันในคลังขนาดใหญ่ได้ BERT เทียบสองประโยคได้แม่น แต่ต้องรันโมเดลทุกคู่: *"it requires that both sentences are fed into the network, which causes a massive computational overhead: Finding the most similar pair in a collection of 10,000 sentences requires about 50 million inference computations (~65 hours) with BERT. The construction of BERT makes it unsuitable for semantic similarity search as well as for unsupervised tasks like clustering."* (บทคัดย่อ หน้า 1)

## ทำที่ไหน
ฝึกบน SNLI (570,000 คู่ประโยค) และ MultiNLI (430,000 คู่) (หัวข้อ 3.1 หน้า 3–4) ทดสอบกับชุด Semantic Textual Similarity, SentEval, Argument Facet Similarity และ Wikipedia sections ไม่เกี่ยวกับการเงิน

## ทำอย่างไร
- **เข้ารหัสแต่ละข้อความแยกกัน แล้วเทียบด้วย cosine:** *"SBERT adds a pooling operation to the output of BERT / RoBERTa to derive a fixed sized sentence embedding."* ค่าเริ่มต้นคือเฉลี่ย vector ของทุก token (MEAN) (หัวข้อ 3 หน้า 3)
- **ฝึกให้ cosine มีความหมาย:** ใช้โครงข่าย siamese (สองแขนที่ใช้น้ำหนักร่วมกัน) *"to update the weights such that the produced sentence embeddings are semantically meaningful and can be compared with cosine-similarity."* (หัวข้อ 3 หน้า 3) ฟังก์ชันเป้าหมายมีสามแบบ: classification, regression บน cosine และ triplet
- **ผลด้านความเร็ว:** คลัง 10,000 ประโยคลดจากราว 65 ชั่วโมงเหลือราว 5 วินาทีสำหรับสร้าง embedding และราว 0.01 วินาทีสำหรับคำนวณ cosine (หัวข้อ 1 หน้า 1–2)

## ต่างจากวิธีทั่วไปตรงไหน
ผู้เขียนทดสอบวิธีที่คนใช้กันในขณะนั้นแล้วพบว่าไม่ดี: การเฉลี่ย output ของ BERT หรือใช้ [CLS] *"yields rather bad sentence embeddings, often worse than averaging GloVe embeddings"* (หัวข้อ 1 หน้า 1) และสรุปว่า *"BERT out-of-the-box maps sentences to a vector space that is rather unsuitable to be used with common similarity measures like cosine-similarity."* (Conclusion หน้า 8)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-081](../../ideas.md#i-081) ข่าวเป็นคำค้น เหรียญเป็นเอกสาร: เหรียญที่เอกสารใกล้ข่าวแต่ไม่ถูกเอ่ยชื่อ ขยับตามช้า · กลไกเดิม ข้อมูลใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-087](../../ideas.md#i-087) ข้อเสนอ governance ที่ไม่เหมือนข้อเสนอเก่า: แรงขายจาก treasury ที่มาตามเวลาทำงานจริงของข้อเสนอ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-088](../../ideas.md#i-088) การเปลี่ยนที่ bag of words มองไม่เห็น: ประโยคที่คำเกือบเหมือนเดิมแต่ความหมายเปลี่ยน ใน 10-K ปีต่อปี · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-094](../../ideas.md#i-094) ให้โมเดลภาษาทายว่าสองบริษัทจะถูกกองทุนถือร่วมแค่ไหน: ส่วนที่ทายไม่ได้คือการถือร่วมที่ไม่มีเหตุผลทางธุรกิจ ซึ่งกลับตัว · รวมสองงาน, ข้อมูลเดิม กลไกใหม่, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-096](../../ideas.md#i-096) เหรียญสองแบบ: ถือร่วมแต่เอกสารไม่เหมือนกัน กลับตัว ส่วนเอกสารเหมือนกันแต่ไม่ถือร่วม ตามกัน (ต่อจาก I-078) · รวมสองงาน, สลับตลาด, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-097](../../ideas.md#i-097) ข้อเสนอ buyback และ fee switch ที่ความหมายใกล้ข้อเสนอที่เคยผ่านใน DAO อื่น: แรงซื้อตามกำหนดจาก treasury · ใครถูกบังคับ ใครรู้ช้า, กลับทิศ, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-098](../../ideas.md#i-098) ตลาดไทย: บริษัทที่เพิ่มประโยคเรื่องธีมร้อนในประกาศหรือ 56-1 One Report ราคาขึ้นตามเงินรายย่อยไล่ธีม แล้วกลับถ้ารายได้ไม่ตาม · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-099](../../ideas.md#i-099) เหรียญที่ exchange เกาหลีเพิ่งรับเข้าซื้อขาย ลากเพื่อนบ้านที่เอกสารคล้ายกันขึ้นในวันเดียว แล้วเพื่อนบ้านกลับ · สลับตลาด, สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-103](../../ideas.md#i-103) การรวมเหรียญด้วยอัตราแลกตายตัว: merger arbitrage ของ crypto ที่ส่วนต่างถูกดึงกลับในวัน migration · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, สลับเครื่องมือ · สถานะ: เปิด
- [I-110](../../ideas.md#i-110) ผู้บริหารเลี่ยงคำในรายการ: ช่องว่างระหว่างน้ำเสียงจากรายการคำกับน้ำเสียงจาก embedding กว้างขึ้นหลังรายการถูกเผยแพร่ · ข้อจำกัดเป็นไอเดีย, รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด

## ผลและข้อจำกัด
- หัวข้อ 1 หน้า 2 (ผู้เขียนรายงาน): บน STS เจ็ดชุด SBERT ดีกว่า InferSent 11.7 จุด และดีกว่า Universal Sentence Encoder 5.5 จุด
- ข้อจำกัดที่ผู้เขียนระบุเอง (หัวข้อ 4.3 หน้า 5): ในการทดสอบข้ามหัวข้อ *"we observe a performance drop of SBERT by about 7 points Spearman correlation"* เพราะ BERT เทียบสองประโยคคำต่อคำได้ ส่วน SBERT ต้องวางประโยคจากหัวข้อที่ไม่เคยเห็นลงในพื้นที่เดียว ซึ่งผู้เขียนเรียกว่า *"a much more challenging task"*
- ข้อสังเกตของผู้ช่วย: ความหมายของ "คล้าย" ถูกกำหนดด้วยข้อมูลที่ใช้ฝึก (ที่นี่คือ NLI) ไม่ได้ฝึกกับเอกสารการเงิน
- Conclusion (หน้า 8): เปลี่ยน BERT เป็น RoBERTa *"did not yield a significant improvement"*

## สายที่มา
- ต่อยอดจาก: [BERT](2018-devlin-bert.md) และ [Transformer](2017-vaswani-transformer.md) (อ้างทั้งสองในหัวข้อ 2 หน้า 2), InferSent และ Universal Sentence Encoder เป็นคู่เทียบ
- ผู้อ้างงานนี้ที่ตรวจแล้ว: [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) อ้างเป็น [36] (หน้า 3 และรายการอ้างอิง หน้า 8) และใช้ SBERT (all-mpnet-base-v2) เป็นหนึ่งในโมเดลหลัก ตามการ์ดนั้น SBERT ที่ไม่ได้ finetune ได้ correlation ของผลตอบแทนกับเพื่อนบ้านใกล้สุดสูงสุดร่วมกับ PaLM-gecko

## แปลงเป็นการเทรดได้ไหม
ตัวงานไม่เกี่ยวกับตลาด สิ่งที่ทำให้งานนี้สำคัญกับบทคือมันทำให้การหา "เพื่อนบ้านทางความหมาย" ของบริษัทหลายพันแห่งทำได้ในเวลาสั้น ใช้เป็น **ตัวหาความสัมพันธ์** แบบเดียวกับ TNIC แต่เปลี่ยนตัววัดจากคำร่วมเป็นความหมาย

## ช่องว่างสำหรับรายย่อย
- ไลบรารี sentence-transformers ฟรีและรันบนเครื่องได้
- ข้อจำกัดข้ามหัวข้อ (หัวข้อ 4.3) ชี้ว่าควรทดสอบก่อนใช้ว่า embedding แยกบริษัทในอุตสาหกรรมที่ข้อมูลฝึกไม่ค่อยมีได้ดีแค่ไหน
