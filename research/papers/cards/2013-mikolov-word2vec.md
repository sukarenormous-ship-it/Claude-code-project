---
type: paper
kind: other-field
check: partial
ids:
  arxiv: 1301.3781
questions: [Q4]
markets: []
mechanisms: []
same_as: [oa:W1614298861, oa:W2153579005]   # การ์ดนี้รวมสองงานของ Mikolov et al. (2013)
carded: 2026-12-10
summary: >-
  สองงานต้นทางของ Word2Vec เสนอวิธีแทนคำด้วย vector ที่ฝึกได้เร็ว ให้คำในบริบทคล้ายกันได้
  vector ใกล้กัน ผ่านโมเดล CBOW และ skip-gram แล้วปรับปรุงด้วย negative sampling
  และการสุ่มทิ้งคำที่พบบ่อย ใช้ข้อความภาษาอังกฤษ ไม่เกี่ยวกับการเงิน บทคัดย่อรายงานว่าเรียน
  vector จากข้อมูล 1.6 พันล้านคำได้ในไม่ถึงหนึ่งวัน ส่วนตัวเลขความแม่นในตารางผลยังไม่ได้ตรวจ
---
# Word2Vec (สองงานต้นทาง)

การ์ดนี้รวมสองงานที่ออกในปีเดียวกันและใช้คู่กันเสมอ:

1. Efficient Estimation of Word Representations in Vector Space
2. Distributed Representations of Words and Phrases and their Compositionality

- **ผู้เขียน:** (1) Tomas Mikolov, Kai Chen, Greg Corrado, Jeffrey Dean · (2) Tomas Mikolov, Ilya Sutskever, Kai Chen, Greg Corrado, Jeffrey Dean (ทั้งหมดระบุสังกัด Google Inc. ในงานที่ 1)
- **ปีและที่เผยแพร่:** (1) arXiv 1301.3781 ส่งครั้งแรก 16 ม.ค. 2013 ฉบับที่อ่านคือ v3 (7 ก.ย. 2013) หมวด cs.CL · (2) arXiv 1310.4546 ส่ง 16 ต.ค. 2013
- **ลิงก์:** https://arxiv.org/abs/1301.3781 · https://arxiv.org/abs/1310.4546
- **ประเภท:** งานจากสาขาอื่น (การประมวลผลภาษาธรรมชาติ)
- **ตอบคำถามใน watchlist:** Q4 (ในฐานะต้นทางของเครื่องมือที่สาย Asset Embeddings และ Strategy 3 ยืมมา)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน งานที่ 1: บทคัดย่อ หัวข้อ 1.1 และ 3.2 · งานที่ 2: บทคัดย่อ หัวข้อ 2, 2.2 และ 2.3 ยังไม่ได้อ่านส่วนผลการทดลองของทั้งสองงาน
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
เสนอวิธีแทนคำด้วย vector ที่ฝึกได้เร็วกับข้อความขนาดใหญ่มาก โดยให้คำที่ปรากฏในบริบทคล้ายกันได้ vector ใกล้กัน งานที่ 1 เสนอโมเดลสองแบบคือ CBOW และ skip-gram งานที่ 2 ปรับปรุง skip-gram ด้วย negative sampling และการสุ่มทิ้งคำที่พบบ่อย งานทั้งสองไม่เกี่ยวกับการเงิน

## ทำที่ไหน
ข้อความภาษาอังกฤษ บทคัดย่อของงานที่ 1 รายงานว่าใช้เวลา *"less than a day to learn high quality word vectors from a 1.6 billion words data set"* หัวข้อ 4.4 ของงานที่ 1 พูดถึงข้อมูล Google News (เห็นจากการค้นคำ ยังไม่ได้อ่านทั้งหัวข้อ)

## ทำอย่างไร
- **Skip-gram** (งานที่ 1 หัวข้อ 3.2): *"we use each current word as an input to a log-linear classifier with continuous projection layer, and predict words within a certain range before and after the current word."*
- **คำที่อยู่ไกลได้น้ำหนักน้อยกว่า** (งานที่ 1 หัวข้อ 3.2): *"Since the more distant words are usually less related to the current word than those close to it, we give less weight to the distant words by sampling less from those words in our training examples."*
- **เป้าหมายของการฝึก** (งานที่ 2 หัวข้อ 2): *"The training objective of the Skip-gram model is to find word representations that are useful for predicting the surrounding words in a sentence or a document."* สมการ (1) คือค่าเฉลี่ยของ log p(w_{t+j} | w_t) สำหรับ j ในช่วง −c ถึง c โดย c คือขนาดของบริบท ผู้เขียนบอกว่า c ที่ใหญ่ขึ้นให้ตัวอย่างฝึกมากขึ้นและอาจแม่นขึ้น แลกกับเวลาฝึก
- **Negative sampling** (งานที่ 2 หัวข้อ 2.2): ฝึกให้แยกคำข้างเคียงจริงออกจากคำที่สุ่มมา k คำ *"values of k in the range 5–20 are useful for small training datasets, while for large datasets the k can be as small as 2–5"* คำที่สุ่มเลือกตามความถี่ยกกำลัง 3/4 ซึ่งผู้เขียนพบว่าดีกว่าการสุ่มตามความถี่ตรงๆ และการสุ่มเท่ากัน
- **การสุ่มทิ้งคำที่พบบ่อย** (งานที่ 2 หัวข้อ 2.3): ใช้แก้ความไม่สมดุลระหว่างคำที่พบบ่อยกับคำหายาก

## ต่างจากวิธีทั่วไปตรงไหน
เทียบกับโมเดลภาษาแบบโครงข่ายประสาทที่มีก่อนหน้า งานนี้ตัดชั้นซ่อนที่ไม่เป็นเชิงเส้นออก เพื่อแลกความซับซ้อนของโมเดลกับปริมาณข้อมูลที่ฝึกได้ (สรุปจากบทคัดย่อและหัวข้อ 3 ของงานที่ 1)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-078](../../ideas/I-078.md) wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
- ตัวอย่างที่งานที่ 1 ยกในหัวข้อ 1.1 โดยอ้างว่าเป็นผลที่มีผู้พบไว้ก่อน: vector("King") − vector("Man") + vector("Woman") ให้ผลใกล้ vector ของคำว่า Queen ที่สุด
- ข้อจำกัดที่ผู้เขียนระบุเอง (บทคัดย่อของงานที่ 2): *"An inherent limitation of word representations is their indifference to word order and their inability to represent idiomatic phrases."*
- ยังไม่ได้ตรวจ: ตัวเลขความแม่นในตารางผลของทั้งสองงาน

## สายที่มา
- มีผู้ต่อยอดแล้ว (เฉพาะที่มีการ์ด): [prod2vec](2015-grbovic-prod2vec.md), [item2vec](2016-barkan-item2vec.md), [Stock Embeddings](2022-dolphin-stock-embeddings.md), [Asset Embeddings](2025-gabaix-asset-embeddings.md)
- งานก่อนหน้าที่ผู้เขียนอ้าง: ยังไม่ได้ไล่

## แปลงเป็นการเทรดได้ไหม
ตัวงานไม่เกี่ยวกับตลาด สิ่งที่ยกไปใช้ได้คือโครงสร้างของโจทย์: ของที่มีชื่อ กับกลุ่มของของเหล่านั้นที่มีคนเลือกมาอยู่ด้วยกัน ใช้เป็น **ตัวหาความสัมพันธ์** ได้เท่านั้น ไม่ได้บอกทิศของการเทรด

## ช่องว่างสำหรับรายย่อย
สมมติฐานของงานที่ไม่ตรงกับข้อมูลตลาด และควรตั้งเป็นคำถามตอนทดสอบ:
- ประโยคมีลำดับ และงานให้น้ำหนักตามระยะห่าง ส่วนพอร์ตหรือ wallet ไม่มีลำดับ
- งานฝึกกับข้อความพันล้านคำ ส่วนจำนวนพอร์ตหรือ wallet ที่ใช้ได้มีน้อยกว่ามาก
- คำที่พบบ่อยถูกสุ่มทิ้ง ต้องตัดสินใจว่าจะทำอย่างไรกับสินทรัพย์ที่เกือบทุกตะกร้าถือ
