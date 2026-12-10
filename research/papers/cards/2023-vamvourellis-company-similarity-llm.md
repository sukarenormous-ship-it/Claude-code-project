---
type: paper
kind: working-paper
check: full
ids:
  arxiv: 2308.08031
questions: [Q1, Q4]
markets: [us-equity]
mechanisms: []
carded: 2026-12-09
summary: >-
  เทียบว่า embedding จาก language model ที่อ่านคำอธิบายธุรกิจใน 10-K (Item 1)
  วัดความคล้ายของบริษัทได้ดีกว่า GICS หรือไม่ ใช้ 10-K ปี 2022 ของหุ้นใน Russell 3000
  เทียบกับผลตอบแทนปี 2019–2023 ผู้เขียนรายงานว่าทาย GICS sector ได้แม่นราว 90%
  และคู่ที่ใกล้ที่สุดใน embedding มี correlation ของผลตอบแทนสูงกว่าค่าเฉลี่ยใน GICS industry
  ไม่ได้ทดสอบกลยุทธ์เทรด
---
# Company Similarity using Large Language Models

- **ผู้เขียน:** Dimitrios Vamvourellis, Máté Tóth, Snigdha Bhagat, Dhruv Desai, Dhagash Mehta, Stefano Pasquali (BlackRock, Inc.)
- **ปีและที่เผยแพร่:** สิงหาคม 2023 · arXiv 2308.08031v1 (หมวด q-fin.ST) ผู้เขียนระบุว่าความเห็นในงานเป็นของผู้เขียนเอง ไม่ใช่ของ BlackRock
- **ลิงก์:** https://arxiv.org/abs/2308.08031
- **ประเภท:** working paper (งานจากทีมวิจัยในบริษัทจัดการลงทุน)
- **ตอบคำถามใน watchlist:** Q1, Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (ทุกหัวข้อ, Table 1, Table 2, Figure 1–2 และรายการอ้างอิง)
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
ถามว่า embedding ที่ได้จากการให้ language model อ่าน **คำอธิบายธุรกิจใน 10-K (Item 1)** ใช้วัดความคล้ายของบริษัทได้ดีกว่ารหัสอุตสาหกรรม GICS หรือไม่ ผลคือ embedding ทำนาย GICS sector ได้แม่นราว 90% และเมื่อหาคู่บริษัทที่ใกล้กันที่สุดใน embedding space คู่นั้นมี correlation ของผลตอบแทนรายวันสูงกว่าค่าเฉลี่ยของบริษัทใน GICS industry เดียวกัน งานนี้เป็นงานเทียบวิธีวัดความคล้าย **ไม่ได้ทดสอบกลยุทธ์เทรด**

## ทำที่ไหน
หุ้นสหรัฐฯ ในจักรวาล Russell 3000 ใช้ 10-K ปี 2022 จำนวน 2,590 ฉบับ (Section 2.1) ข้อความ Item 1 ยาวเฉลี่ย 1,500–1,800 คำ ป้ายกำกับเป้าหมายคือ GICS Sector และ Industry (66 industries, Section 3.3.1) การทดสอบความคล้ายวัดกับ correlation ของผลตอบแทนรายวันปี 2019–2022 (Section 3.6.2) และการอธิบายผลตอบแทนใช้ข้อมูลรายเดือน มกราคม 2019 ถึง พฤษภาคม 2023 (Section 3.6.3)

เรื่องความฟรีของข้อมูล: 10-K ฟรีจาก SEC EDGAR ส่วน GICS เป็นข้อมูลของ MSCI และ S&P (ต้องซื้อหรือได้ผ่านผู้ให้บริการข้อมูล) งานไม่ได้ระบุว่าดึงราคาหุ้นมาจากแหล่งใด โมเดลที่ใช้มีทั้งแบบเปิด (BERT, SBERT, Longformer) และแบบเสียค่า API (OpenAI text-embedding-ada-002, Google PaLM text-embedding-gecko@001)

## ทำอย่างไร
1. **เตรียมข้อความ** ตัด URL และตัวอักษรที่ไม่ใช่ ASCII แปลงเป็นตัวพิมพ์เล็ก (Section 2.2)
2. **สร้าง embedding** จากเจ็ดแบบ (Section 3.3): BERT ที่ finetune ให้ทาย GICS industry, SBERT (all-mpnet-base-v2) ทั้งแบบไม่ finetune และแบบ finetune ด้วยคู่ข้อความที่ติดป้าย 1 ถ้าอยู่ industry เดียวกันและ 0 ถ้าไม่ใช่, Longformer ที่ finetune, GPT ada-002 และ PaLM gecko ข้อความที่ยาวเกินหน้าต่างของโมเดลถูกตัดเป็นท่อนแล้วเฉลี่ย embedding ของแต่ละท่อน (Section 3.2) และทดลองที่ความยาว 512, 1024 และ 1536 tokens แรกของ Item 1
3. **ประเมินสามโจทย์** (Section 3.6):
   - ใช้ embedding เป็น feature ของ logistic regression ทาย GICS (แบ่ง train-test 80-20 แบบ stratified)
   - หาเพื่อนบ้าน k ตัวที่ใกล้ที่สุดด้วย cosine similarity แล้ววัด correlation เฉลี่ยของผลตอบแทนรายวันกับเพื่อนบ้านเหล่านั้น เทียบกับการใช้ทุกบริษัทใน GICS sector หรือ industry เดียวกัน (เรียกว่า "dynamic k")
   - ลด embedding ด้วย UMAP แล้วจัดกลุ่มด้วย spectral clustering ใช้กลุ่มเป็นตัวแปรหุ่นใน cross-sectional regression ของผลตอบแทนรายเดือน แล้วเฉลี่ยค่า R² รายเดือน

ข้อเสนอเสริมใน Section 5: ใช้ความน่าจะเป็นจาก classifier แทนป้ายเดียว เพื่อให้บริษัทหนึ่งมี "soft GICS" กระจายหลาย sector ตัวอย่างใน Figure 1 คือ Amazon ได้ Consumer Discretionary 35.7%, Information Technology 20.7%, Industrials 19.3% และใช้ระยะจากแกนกลางของ sector หาบริษัทที่ถูกจัดกลุ่มผิดที่ เช่น MASS (908 Devices) ที่ GICS จัดเป็น IT แต่ embedding อยู่ใกล้กลุ่ม Healthcare (Figure 2)

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ **ข้อความที่บริษัทเขียนบรรยายธุรกิจตัวเอง** เป็นวัตถุดิบของความคล้าย ไม่ใช้ราคาหรือรหัสอุตสาหกรรมสำเร็จรูป
- ให้ความคล้ายเป็น **ระยะต่อเนื่อง** จัดอันดับเพื่อนบ้านได้ แทนที่จะเป็นกลุ่มแบบอยู่หรือไม่อยู่
- เทียบโมเดลเล็ก (SBERT ราว 400 ล้านพารามิเตอร์) กับโมเดลใหญ่ (GPT, PaLM) ในโจทย์การเงินโดยตรง และพบว่าโมเดลเล็กไม่แพ้ (Section 4, "Effect of model size")
- พบว่าการ finetune ด้วยป้าย GICS ทำให้ embedding ดีขึ้นเฉพาะโจทย์ทาย GICS แต่แย่ลงในโจทย์ความคล้ายและการอธิบายผลตอบแทน ข้อความในงาน (Section 4): *"Finetuning using GICS labels resulted in better embeddings only when the downstream task was aligned with the objective on which the model was finetuned"*

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-002](../../ideas/I-002.md) เทรดเฉพาะคู่ที่ตัวหาเส้นเชื่อมแบบใหม่เชื่อม แต่กลุ่มอุตสาหกรรมไม่เชื่อม · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-006](../../ideas/I-006.md) ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน · ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-031](../../ideas/I-031.md) Soft GICS: ราคาตามข่าวของ sector แฝงช้ากว่าข่าวของ sector ตามป้าย · ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-032](../../ideas/I-032.md) บริษัทที่อยู่ผิดกลุ่ม: ถูก sector ETF ตามป้ายลากไป และการย้ายกลุ่มที่ทายล่วงหน้าได้ · ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-033](../../ideas/I-033.md) ความคล้ายส่วนที่การ finetune ด้วยป้ายอุตสาหกรรมลบทิ้ง คือเส้นทางที่ข่าวเดินช้า · รวมสองงาน, ข้อขัดแย้งเป็นการทดสอบ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-034](../../ideas/I-034.md) เครื่องอ่านที่ตัดข้อความที่ 512 tokens: เพื่อนบ้านปลอมที่เกิดจากการตัด · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-041](../../ideas/I-041.md) สองแผนที่ไม่ตรงกัน: ใกล้กันในพอร์ตแต่ไกลกันในธุรกิจ และกลับกัน · รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขที่ผู้เขียนรายงาน:
- **ทาย GICS:** SBERT-FT ได้ accuracy ราว 0.90 ในระดับ sector และ SBERT-FT-512 ได้ F1 (micro) 0.793 ในระดับ industry (Table 2) โมเดลอื่นส่วนใหญ่อยู่ในช่วง 0.78–0.84 ในระดับ sector
- **ความคล้าย (Table 1, ใช้ 1,536 tokens):** correlation เฉลี่ยของผลตอบแทนรายวันภายใน GICS sector = 0.362 ภายใน GICS industry = 0.409 ส่วนเพื่อนบ้านที่ใกล้ที่สุดหนึ่งตัว (k=1) ของ SBERT-PT และ PaLM-gecko ได้ 0.471 ที่ k=5 ได้ราว 0.44 ใน Conclusion ผู้เขียนสรุปว่าเพื่อนบ้านที่ใกล้ที่สุด *"has 10% greater returns correlation compared to the sector average and 6% greater returns correlation compared to the industry average"* ตัวเลขนี้ตรงกับผลต่างแบบจุดเปอร์เซ็นต์ใน Table 1 (0.471 − 0.362 และ 0.471 − 0.409)
- **อธิบายผลตอบแทน (Table 1, คอลัมน์ R²):** กลุ่มจาก PaLM-gecko ได้ R² เฉลี่ย 0.119 เทียบกับ 0.052 ของ GICS sector และ 0.106 ของ GICS industry ผู้เขียนเรียกว่า *"12% percentage improvement compared to traditional industry factors"* (Section 4)
- ข้อจำกัดที่ผู้เขียนเขียนเอง (Section 6): *"A limitation of company embeddings generated by language models compared to traditional sector/industry classifications is the lack of interpretability."*

สิ่งที่ยังไม่ได้ตรวจหรืองานไม่ได้ระบุ:
- **ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคต** งานใช้ 10-K ปี 2022 ชุดเดียว (Section 2.1) แต่วัด correlation ของผลตอบแทนปี 2019–2022 และ R² ตั้งแต่มกราคม 2019 แปลว่าข้อความที่ใช้หาเพื่อนบ้านเขียนขึ้นหลังช่วงผลตอบแทนบางส่วนที่ใช้ประเมิน นอกจากนี้ GPT ada-002 (ออกธันวาคม 2022 ตาม Section 3.3.4) และ PaLM ถูกฝึกด้วยข้อมูลเว็บที่อาจครอบคลุมช่วงเดียวกัน
- งานไม่ได้ระบุชัดว่าข้อมูลที่ใช้ finetune BERT, SBERT และ Longformer แยกจากชุดทดสอบ 20% ของโจทย์ทาย GICS หรือไม่
- งานไม่ได้ทดสอบว่าความคล้ายนี้ **ทำนาย** correlation ในอนาคตได้หรือไม่ ทั้งหมดเป็นการวัดในช่วงเวลาเดียวกันหรือย้อนหลัง
- ไม่มีการเทรด จึงไม่มีเรื่องต้นทุน
- ผลส่วนใหญ่ต่างกันน้อยระหว่างโมเดล (เช่น k=1 อยู่ระหว่าง 0.449–0.471 ยกเว้น LF-FT-1024 ที่ 0.319) งานไม่ได้รายงานช่วงความเชื่อมั่นหรือการทดสอบนัยสำคัญ

## สายที่มา
- ต่อยอดจาก: Hoberg & Phillips "Text-based network industries and endogenous product differentiation" (2016) ซึ่งงานนี้อ้างเป็น [19] ว่าเป็นต้นแบบของการจัดอุตสาหกรรมจาก 10-K, งานหา peer จากการค้นหาร่วมบน EDGAR ของ Lee, Ma & Wang (2015), งาน AI peer grouping ของ Bonne et al. (2022) ที่รวม TF-IDF/Doc2Vec ของ 10-K กับข้อมูลอื่น, งาน stock embeddings จากผลตอบแทนของ Dolphin et al. (2022–2023), SBERT (Reimers & Gurevych 2019)
- ไม่ได้อ้าง Asset Embeddings ของ Gabaix et al. (งานนั้นออกทีหลัง) ดู [การ์ด Asset Embeddings](2025-gabaix-asset-embeddings.md) ซึ่งใช้การถือครองแทนข้อความ
- มีผู้ต่อยอดแล้ว: [Molinari et al. "Interpretable Company Similarity with Sparse Autoencoders"](2024-molinari-sae-company-similarity.md) ทำซ้ำวิธีของงานนี้ (BERT, SBERT, PaLM-gecko + UMAP + spectral clustering) เป็น baseline แล้วเสนอ SAE features แทน ส่วน [Huang et al. "Cross-Stock Predictability via LLM-Augmented Semantic Networks"](2026-huang-llm-semantic-networks.md) ใช้แนวคิด embedding จาก 10-K เหมือนกันแต่ **ไม่ได้อ้างงานนี้** ในรายการอ้างอิง

## แปลงเป็นการเทรดได้ไหม
ใช้เป็น **ตัวหาความสัมพันธ์** ได้โดยตรง: เพื่อนบ้าน k ตัวที่ใกล้ที่สุดใน embedding space ของแต่ละหุ้นคือรายการคู่หรือกลุ่ม peer ที่ไม่ได้มาจากราคา ป้อนเข้า z-score spread engine หรือใช้เป็นกลุ่ม peer สำหรับสัญญาณรายเดือนแบบ "ตามเพื่อน" ได้ งานนี้ **ไม่ได้ทดสอบ** ทั้งสองทาง และไม่ได้เสนอกลไกดึงราคากลับ สิ่งที่งานแสดงคือคู่ที่คล้ายตามข้อความมี correlation สูงกว่าคู่ใน GICS industry เดียวกัน ซึ่งเป็นเงื่อนไขจำเป็นแต่ยังไม่พอสำหรับ spread ที่กลับตัว

อีกการใช้ที่งานเสนอคือ **ตัวกรอง**: บริษัทที่อยู่ไกลจากแกนกลางของ sector ตัวเอง (outlier ใน Section 5) อาจไม่ควรถูกจับคู่กับเพื่อนใน GICS เดียวกัน ผู้เขียนบอกไว้ว่า *"While we do not explore outlier detection methods in this paper"*

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลฟรีทั้งหมดถ้าไม่ใช้ GICS:** 10-K Item 1 ดึงจาก SEC EDGAR ได้ฟรี (ผ่าน full-text หรือ XBRL/filing index) โมเดลที่ทำได้ดีที่สุดในโจทย์ความคล้ายอย่าง SBERT-PT (all-mpnet-base-v2) เป็นโมเดลเปิดที่รันบนเครื่องได้ ไม่ต้องจ่ายค่า API และไม่ต้อง finetune ด้วย GICS ซึ่งงานพบว่าทำให้โจทย์ความคล้ายแย่ลง
- **การทดสอบแบบไม่รั่ว:** ใช้ 10-K ของปี y−1 หาเพื่อนบ้าน แล้ววัด correlation หรือผล spread ในปี y เป็นสิ่งที่งานนี้ไม่ได้ทำ และรายย่อยทำเองได้ด้วยข้อมูลฟรี
- **สิ่งที่ผู้เขียนเสนอแต่ไม่ได้ทำ (Section 5–6):** outlier detection, soft GICS เป็น feature, และ *"supervised company similarity models using both tabular data as well as the embeddings extracted from text data"*
- **ความถี่:** 10-K ออกปีละครั้ง รายการ peer จึงเปลี่ยนปีละครั้ง เข้ากับการเทรดไม่บ่อย เช่นสัญญาณรายเดือน ต้นทุนการสร้าง embedding ต่ำ (งานรายงานว่า finetune ทั้งหมดใช้เวลา 16–60 นาทีบน GPU T4 สี่ตัว, Section 3.4 ส่วนแบบไม่ finetune ใช้เวลาน้อยกว่านั้น)
- **ความยาวข้อความ:** งานพบว่าใช้ 1,536 tokens ดีกว่า 512 เล็กน้อยในโจทย์ความคล้าย (Section 4, "Effect of context window") ยังไม่มีการทดสอบกับ Item 1 ทั้งฉบับ หรือกับส่วนอื่นของ 10-K เช่น Risk Factors หรือรายชื่อลูกค้าและคู่แข่ง
