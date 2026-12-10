---
type: paper
kind: other-field
check: partial
ids:
  arxiv: 1606.07154
questions: [Q4]
markets: []
mechanisms: []
carded: 2026-12-10
summary: >-
  สร้างระบบแนะนำสินค้าให้ผู้ใช้ Yahoo Mail ด้วยโมเดล prod2vec
  ที่มองลำดับการซื้อเป็นประโยคและสินค้าเป็นคำ แล้วเรียน vector ด้วย skip-gram
  ใช้ข้อมูลใบเสร็จในอีเมลของผู้ใช้กว่า 29 ล้านคนจาก 172 เว็บ e-commerce (ข้อมูลปิด)
  ใช้งานจริงปลายปี 2014 บทคัดย่อรายงานว่า click-through rate เพิ่มราว 9%
  เทียบโฆษณารูปแบบอื่น ส่วนตารางเทียบ baseline ยังไม่ได้ตรวจ
---
# E-commerce in Your Inbox: Product Recommendations at Scale

- **ผู้เขียน:** Mihajlo Grbovic, Vladan Radosavljevic, Nemanja Djuric, Narayan Bhamidipati, Jaikit Savla, Varun Bhagwan, Doug Sharp (Yahoo Labs)
- **ปีและที่เผยแพร่:** KDD 2015 (Proceedings of the 21th ACM SIGKDD, Sydney) · ฉบับ arXiv 1606.07154 ลงเมื่อ 23 มิ.ย. 2016
- **ลิงก์:** https://arxiv.org/abs/1606.07154
- **ประเภท:** งานจากสาขาอื่น (ระบบแนะนำสินค้าและโฆษณา)
- **ตอบคำถามใน watchlist:** Q4 (ขั้นกลางของสาย Word2Vec: ใช้กับของที่ไม่ใช่คำ)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ และหัวข้อ 3.1 ยังไม่ได้อ่านส่วนการทดลอง
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
สร้างระบบแนะนำสินค้าให้ผู้ใช้ Yahoo Mail จากประวัติการซื้อที่อ่านได้จากใบเสร็จในอีเมล โดยเสนอโมเดล prod2vec ซึ่งเรียน vector ของสินค้าด้วย skip-gram

## ทำที่ไหน
ข้อมูลการซื้อจากใบเสร็จในอีเมล บทคัดย่อ: *"covering purchases of more than 29 million users from 172 e-commerce websites"* ระบบถูกนำขึ้นใช้งานจริงในช่วงเทศกาลปลายปี 2014 ข้อมูลเป็นของบริษัท ไม่เปิดเผย

## ทำอย่างไร
หัวข้อ 3.1: *"The prod2vec model involves learning vector representations of products from e-mail receipt logs by using a notion of a purchase sequence as a “sentence” and products within the sequence as “words”, borrowing the terminology from the NLP domain"* สินค้าที่มีบริบทคล้ายกัน คือมีการซื้อข้างเคียงคล้ายกัน จะได้ vector ใกล้กัน

ผู้เขียนเสนอรุ่น bagged-prod2vec เพิ่ม เพราะ prod2vec *"does not explicitly take into account that e-mail receipt may contain multiple products purchased at the same time"*

## ต่างจากวิธีทั่วไปตรงไหน
ยืมโมเดลภาษามาใช้กับลำดับการซื้อ และเทียบกับ baseline ที่แนะนำสินค้ายอดนิยมและสินค้าที่ซื้อร่วมกันบ่อย (co-occurrence)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-078](../../ideas/I-078.md) wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
บทคัดย่อ (ผู้เขียนรายงานเอง): *"a steady 9% lift in click-through rates over other ad formats in mail, as well as comparable lift in conversion rates"* ยังไม่ได้ตรวจตารางเปรียบเทียบกับ baseline แบบ co-purchase ในส่วนการทดลอง

## สายที่มา
- ต่อยอดจาก: [Word2Vec](2013-mikolov-word2vec.md)
- ยังไม่ได้ตรวจว่าเป็นงานแรกที่ใช้ skip-gram กับของที่ไม่ใช่คำหรือไม่ และยังไม่ได้ตรวจว่า Asset Embeddings อ้างงานนี้หรือไม่

## แปลงเป็นการเทรดได้ไหม
ไม่เกี่ยวกับตลาดโดยตรง สิ่งที่ยกไปใช้ได้คือการมอง "ลำดับการตัดสินใจของคนหนึ่งคน" เป็นประโยค ในตลาดสิ่งที่ใกล้เคียงคือ ลำดับการซื้อขายของ wallet หนึ่งใบตามเวลา ซึ่งมีลำดับจริง ต่างจากรายการถือครอง ณ วันหนึ่ง

## ช่องว่างสำหรับรายย่อย
งานนี้มีลำดับเวลาของการซื้อ ซึ่ง 13F ไม่มี แต่ข้อมูล on-chain มี จึงเป็นจุดที่ crypto อาจใช้โมเดลได้ตรงกับสมมติฐานเดิมมากกว่าหุ้น (ข้อสังเกตของผู้ช่วย ยังไม่ได้ทดสอบ)
