# Attention Is All You Need (Transformer)

- **ผู้เขียน:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin (Google Brain, Google Research, University of Toronto; ผู้เขียนระบุว่ามีส่วนเท่ากันและเรียงชื่อแบบสุ่ม)
- **ปีและที่เผยแพร่:** NIPS 2017 (31st Conference on Neural Information Processing Systems, Long Beach) · arXiv 1706.03762 ส่งครั้งแรก 12 มิ.ย. 2017 ฉบับที่อ่านคือ v7 (2 ส.ค. 2023) หมวด cs.CL
- **ลิงก์:** https://arxiv.org/abs/1706.03762
- **ประเภท:** งานจากสาขาอื่น (การแปลภาษาด้วยเครื่อง)
- **ตอบคำถามใน watchlist:** Q4 (โครงสร้างพื้นฐานของ BERT, SBERT และ LLM ที่การ์ดการเงินรุ่นใหม่ใช้)
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, หัวข้อ 1, 2, 3.2 (ต้นหัวข้อและ 3.2.1), 3.5, 4 และ 7 (Conclusion) ยังไม่ได้อ่านส่วนการฝึกและผลการทดลอง เนื้อหาตั้งใจให้สั้นตามที่บทต้องการ
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
แก้ปัญหาว่าโมเดลแบบ recurrent (RNN, LSTM) ต้องอ่านข้อความทีละตำแหน่ง จึงคำนวณขนานไม่ได้: *"This inherently sequential nature precludes parallelization within training examples, which becomes critical at longer sequence lengths"* (หัวข้อ 1 หน้า 2) งานนี้ตัด recurrence ทิ้งทั้งหมด เหลือแต่กลไก attention: *"a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output."* (หัวข้อ 1 หน้า 2)

## ทำที่ไหน
งานแปลภาษา WMT 2014 อังกฤษ–เยอรมัน และอังกฤษ–ฝรั่งเศส (บทคัดย่อ) ไม่เกี่ยวกับการเงิน

## ทำอย่างไร
- **Attention ในภาษาง่าย:** แต่ละคำ "ถาม" (query) ทุกคำในประโยค (key) ว่าเกี่ยวกับตนแค่ไหน แล้วรวมข้อมูลของคำเหล่านั้น (value) ตามน้ำหนักที่ได้: *"An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors."* (หัวข้อ 3.2 หน้า 3) น้ำหนักได้จาก dot product ของ query กับ key หารด้วยรากของมิติ แล้วผ่าน softmax (หัวข้อ 3.2.1 สมการ 1)
- **ทุกคำเชื่อมถึงกันในขั้นเดียว:** *"a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations."* (หัวข้อ 4 หน้า 6)
- **ลำดับคำต้องใส่เพิ่มเอง:** เพราะไม่มี recurrence *"we must inject some information about the relative or absolute position of the tokens in the sequence"* (หัวข้อ 3.5 หน้า 6)

## ต่างจากวิธีทั่วไปตรงไหน
เครื่องมือรุ่นก่อนในสายนี้ (bag-of-words, LSA, Doc2Vec) ให้ความหมายของคำหนึ่งค่าตายตัว Transformer คำนวณตัวแทนของคำใหม่ทุกครั้งตามคำรอบข้างในประโยคนั้น (ข้อสรุปของผู้ช่วย งานนี้ไม่ได้เทียบกับเครื่องมือเหล่านั้นโดยตรง) นี่คือกลไกที่ต่อมาแก้ปัญหาคำหลายความหมายที่ [LSA](1990-deerwester-lsa.md) ยอมรับว่าแก้ได้ไม่ครบ

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-088](../../ideas.md#i-088) การเปลี่ยนที่ bag of words มองไม่เห็น: ประโยคที่คำเกือบเหมือนเดิมแต่ความหมายเปลี่ยน ใน 10-K ปีต่อปี · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-089](../../ideas.md#i-089) ความเสี่ยงที่ขยับขึ้นอันดับ: ลำดับของหัวข้อใน Risk Factors ที่ตัววัดแบบนับคำมองไม่เห็น · ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-090](../../ideas.md#i-090) ตลาดไทย: อ่านลำดับประกาศเพิ่มทุนแบบ PP เพื่อหาวันที่หุ้นเพิ่มทุนราคาต่ำเริ่มซื้อขาย และแรงขายของผู้ได้รับจัดสรร · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-091](../../ideas.md#i-091) ตารางปลดล็อกที่อยู่แค่ใน docs: ให้ LLM อ่าน tokenomics ของเหรียญเล็กที่ปฏิทินปลดล็อกไม่ครอบคลุม แล้วดูแรงขายวันปลดล็อก · ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่, สลับตลาด · สถานะ: เปิด

## ผลและข้อจำกัด
- บทคัดย่อ (ผู้เขียนรายงาน): 28.4 BLEU ในงานอังกฤษ–เยอรมัน และ 41.8 BLEU ในงานอังกฤษ–ฝรั่งเศส *"after training for 3.5 days on eight GPUs"*
- ต้นทุนโตตามกำลังสองของความยาวข้อความ: Table 1 (หน้า 6) ให้ความซับซ้อนต่อชั้นของ self-attention เป็น O(n²·d) ผู้เขียนบอกว่าเร็วกว่า recurrent *"when the sequence length n is smaller than the representation dimensionality d"* (หัวข้อ 4 หน้า 7) และเสนอว่าสำหรับข้อความยาวมาก *"self-attention could be restricted to considering only a neighborhood of size r"* ซึ่งยังเป็นงานในอนาคต (หน้า 7)
- Conclusion (หน้า 10) ระบุแผนศึกษา *"local, restricted attention mechanisms to efficiently handle large inputs and outputs"*

## สายที่มา
- งานนี้ไม่ได้อ้างเครื่องมือรุ่นก่อนในการ์ดชุดนี้ (Salton, LSA, Doc2Vec) ในส่วนที่อ่าน
- ผู้อ้างงานนี้ที่ตรวจแล้ว: [BERT](2018-devlin-bert.md) (หน้า 1 และ 3), [SBERT](2019-reimers-sbert.md) (หน้า 2), [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) (รายการอ้างอิง [44])

## แปลงเป็นการเทรดได้ไหม
ตัวงานไม่เกี่ยวกับตลาด สิ่งที่สำคัญกับบทนี้คือข้อจำกัดเรื่องความยาว 10-K ยาวเฉลี่ยหลายหมื่นคำ ([Lazy Prices](2020-cohen-lazy-prices.md) รายงาน 44,430 คำ) โมเดลตระกูลนี้จึงต้องตัดหรือหั่นข้อความ ซึ่ง [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) ทำด้วยการหั่นเป็นท่อนแล้วเฉลี่ย

## ช่องว่างสำหรับรายย่อย
ไม่มีสิ่งที่ต้องทำเองจากงานนี้โดยตรง ผู้ใช้จะเจอผ่านโมเดลสำเร็จรูป (BERT, SBERT) คำถามที่ควรตั้งเมื่อใช้กับ 10-K คือข้อความส่วนไหนถูกตัดทิ้ง
