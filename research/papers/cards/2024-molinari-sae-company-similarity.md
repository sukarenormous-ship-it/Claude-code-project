---
type: paper
kind: other-field
check: full
ids:
  arxiv: 2412.02605
questions: [Q1, Q4, Q3]
markets: [us-equity]
mechanisms: []
carded: 2026-12-09
summary: >-
  ใช้ feature ภายในของ Llama 3.1 8B ที่ Sparse Autoencoder (SAE)
  แยกออกจากการอ่านคำอธิบายบริษัทใน 10-K มาจัดกลุ่มบริษัทที่คล้ายกัน ใช้รายงาน 27,888
  ฉบับของหุ้นสหรัฐฯ ปี 1996–2020 และราคาจาก Yahoo Finance ผู้เขียนรายงานว่ากลุ่มจาก SAE มี
  correlation ภายในกลุ่มสูงกว่า embedding และรหัส SIC และให้ Sharpe สูงกว่าใน backtest pairs
  trading ที่ไม่หักต้นทุน
---
# Interpretable Company Similarity with Sparse Autoencoders

- **ผู้เขียน:** Marco Molinari, Victor Shao, Luca Imeneo, Mateusz Mikolajczak, Vladimir Tregubiak, Abhimanyu Pandey, Sebastião Kuznetsov Ryder Torres Pereira (LSE.AI, London School of Economics; Luca Imeneo สังกัด Tower Research Capital)
- **ปีและที่เผยแพร่:** ฉบับแรกธันวาคม 2024 · ฉบับที่อ่านคือ arXiv 2412.02605v3 (24 พฤษภาคม 2025, หมวด cs.CL)
- **ลิงก์:** https://arxiv.org/abs/2412.02605 · โค้ดและข้อมูล https://github.com/FlexCode29/company_similarity_sae (ตามที่ระบุในหน้า 1)
- **ประเภท:** งานจากสาขาอื่น (mechanistic interpretability ของ LLM นำมาใช้กับการเงิน) · preprint
- **ตอบคำถามใน watchlist:** Q1, Q4 (และ Q3 บางส่วน เพราะมี backtest pairs trading แต่ไม่หักต้นทุน)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (Section 1–5, Table 1–4, Appendix A–H, รายการอ้างอิง) ภาพ Figure 1–8 เห็นเฉพาะคำบรรยายใต้ภาพเพราะอ่านจากข้อความที่ดึงจาก PDF
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
ถามว่าถ้าไม่ใช้ embedding ของข้อความ แต่ใช้ **feature ภายในของ LLM ที่ Sparse Autoencoder (SAE) แยกออกมา** จากการอ่านคำอธิบายบริษัทใน 10-K จะจัดกลุ่มบริษัทที่คล้ายกันได้ดีกว่าหรือไม่ และอธิบายได้หรือไม่ว่าทำไมบริษัทเหล่านั้นอยู่กลุ่มเดียวกัน ผู้เขียนรายงานว่ากลุ่มจาก SAE features มี correlation ภายในกลุ่มสูงกว่า embedding และรหัส SIC และให้ Sharpe สูงกว่าใน backtest pairs trading แบบ cointegration (ไม่หักต้นทุน) และแต่ละกลุ่มอธิบายได้ด้วย feature จำนวนน้อยที่ตีความได้

## ทำที่ไหน
หุ้นสหรัฐฯ ที่ยื่นรายงานประจำปีกับ SEC เริ่มจากรายงาน 220,275 ฉบับ ปี 1993–2020 คัดเหลือ 27,888 ฉบับ ปี 1996–2020 (Section 3.1 และ Appendix A) ผลตอบแทนรายเดือนดึงจาก **Yahoo Finance** (Appendix A) ป้ายกำกับใช้ SIC และ BISC (SIC 3 หลักแรกแบ่งเป็น 12 กลุ่ม) แทน GICS เพราะ GICS เป็นข้อมูลปิด (Section 3.1) Backtest pairs trading ใช้ in-sample มกราคม 2002 ถึง ธันวาคม 2013 และ out-of-sample มกราคม 2014 ถึง ธันวาคม 2020 (Section 3.4)

ข้อมูลทั้งหมดฟรี: 10-K จาก SEC, ราคา Yahoo Finance, LLM คือ Llama 3.1 8B (โมเดลเปิด) และ SAE สำเร็จรูปของ EleutherAI (sae-llama-3-8b-32x บน Hugging Face) ผู้เขียนปล่อยชุดข้อมูลคำอธิบายบริษัท feature ที่สกัดแล้ว และผลตอบแทนไว้ด้วย (Section 1) ส่วน baseline PaLM-gecko ใช้ API ของ Google ที่เสียเงิน

## ทำอย่างไร
1. **อ่านข้อความด้วย LLM แล้วแยก feature** ป้อนคำอธิบายบริษัทเข้า Llama 3.1 8B แล้วนำ activation ที่ layer 30 (ราว 90% ของความลึก) ผ่าน SAE ที่มี 131,072 features และเก็บเฉพาะ 128 features ที่แรงที่สุดต่อ token (TopK) (Section 2.1, 3.2, 3.3.1, 3.5) เหตุผลที่เลือก layer นี้คือได้ข้อมูลสะสมจาก layer ก่อนหน้าผ่าน residual stream แต่ยังไม่ถึง feature ที่เกี่ยวกับการทายคำถัดไปใน layer ท้ายๆ
2. **รวม feature ทั้งเอกสาร** ด้วยการบวก activation ของแต่ละ feature ข้ามทุก token (feature summing, Section 3.2) ได้เวกเตอร์ยาวเท่ากันทุกบริษัทไม่ว่าเอกสารจะยาวแค่ไหน ผู้เขียนเทียบว่าคล้ายการนับคำแบบ Loughran & McDonald
3. **ลดมิติด้วย PCA** เหลือ 4,000 components (อธิบายความแปรปรวน 89.92%) โดย fit ครั้งเดียวบนข้อมูลทั้งปี 1996–2020 (เชิงอรรถที่ 6)
4. **จัดกลุ่มด้วย Minimum Spanning Tree** แบบ Bonanno et al. (2004) ใช้ normalized cosine distance เป็นน้ำหนักเส้น ตัดเส้นที่ยาวกว่า θ แล้วส่วนที่ยังเชื่อมกันคือหนึ่งกลุ่ม ทำแยกทุกปี (Section 3.3, 3.3.1)
   - **G_CD:** เลือก θ ที่ทำให้ correlation ภายในกลุ่มสูงสุดจาก temporal cross-validation สองช่วงที่ครอบคลุม 25% และ 50% ของข้อมูล (ค่าที่ได้คือ −3.130 ตาม Figure 5)
   - **G_CDR:** เลือก θ ใหม่ทุกปีจากหน้าต่างย้อนหลัง 5 ปี ประเมินปี 2001–2020 (Section 3.3.1 และ Appendix D)
5. **Baseline** ทำซ้ำวิธีของ Vamvourellis et al. (2023): BERT, SBERT (all-MiniLM-L6-v2), PaLM-gecko + UMAP + spectral clustering โดยจูนจำนวนกลุ่มด้วย Optuna ให้ correlation ภายในกลุ่มสูงสุด (Appendix B, Table 3–4) และเทียบกับกลุ่มตาม SIC และ BISC
6. **ตัววัดหลัก** คือ MC = ค่าเฉลี่ยของ Pearson correlation ของผลตอบแทนรายเดือน (log) ระหว่างทุกคู่ในกลุ่ม เฉลี่ยทุกกลุ่ม แล้วเฉลี่ยทุกปี (Section 3.3)
7. **Pairs trading** (Section 3.4, Appendix E): ในแต่ละกลุ่ม คัดคู่ที่ correlation ของผลตอบแทนรายเดือนช่วง in-sample เกิน 0.95 ทดสอบ Engle-Granger บนราคาปี 2002–2013 เก็บคู่ที่ p < 0.01 แล้วเทรดช่วง 2014–2020: เปิดเมื่อ spread ห่างค่าเฉลี่ยเกิน ±1σ ปิดเมื่อกลับมาที่ค่าเฉลี่ย ตัดขาดทุนที่ ±2σ
8. **ความตีความได้** หา feature ชุดเล็กที่สุดที่ถ้าตั้งเป็นศูนย์แล้วเปลี่ยนระยะห่างในกลุ่มได้มากกว่า feature ที่เหลือทั้งหมด (activation patching, Section 3.5) แล้วให้ Gemini 2 Flash เขียนคำอธิบาย feature และทดสอบว่าคำอธิบายทายการ activate ในประโยคใหม่ได้แม่นเท่าไร (fuzzing)

## ต่างจากวิธีทั่วไปตรงไหน
- ยืมเครื่องมือจาก **mechanistic interpretability** (SAE ที่ใช้เปิดดูภายใน LLM) มาใช้วัดความคล้ายของบริษัท ผู้เขียนอ้างว่า *"To the best of our knowledge, we are the first to compute company similarity using SAEs on SEC filings"* (Section 1, หน้า 2)
- ใช้ **การแทนภายในของโมเดล** แทน embedding ผู้เขียนให้เหตุผลว่า SAE features *"capture more abstract and cross-token concepts than raw embeddings"* (Section 1)
- จัดกลุ่มด้วย MST ซึ่งมาจากสาย econophysics (Bonanno et al. 2004) แทน k-means หรือ spectral clustering
- กลุ่มที่ได้ **อธิบายได้ด้วยคำ** ว่าบริษัทในกลุ่มมีลักษณะร่วมอะไร ซึ่ง embedding ทำไม่ได้
- ประเมินด้วย pairs trading โดยตรง ไม่ได้หยุดที่ correlation

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-006](../../ideas/I-006.md) ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน · ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-035](../../ideas/I-035.md) ใช้ feature ที่ผูกคู่ไว้เป็นสัญญาณเตือนว่าคู่กำลังจะแตก · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-036](../../ideas/I-036.md) บริษัทสะพานใน MST: ราคาควรเป็นค่าผสมของสองกลุ่ม · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-037](../../ideas/I-037.md) แนวคิดฮิตที่โผล่ใหม่ใน 10-K: ราคากระโดดแล้วกลับตัว · เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-038](../../ideas/I-038.md) นับความลึกของโหวตเป็นจำนวนเหตุผลที่ไม่ซ้ำกัน ไม่ใช่จำนวนคู่ · รวมสองงาน, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้ · สถานะ: เปิด
- [I-065](../../ideas/I-065.md) แยกโหวตตาม feature ที่ทำให้คู่เชื่อมกัน: แยกการขยับทั้งธีมออกจากการขยับรายตัว · รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขที่ผู้เขียนรายงาน (Table 1, หน้า 6, เฉลี่ยปี 1996–2020):

| กลุ่ม | MC (correlation ภายในกลุ่ม) | Sharpe ของ pairs trading |
|---|---|---|
| G_CD (SAE, θ จาก CV) | 0.359 | 12.18 |
| G_CDR (SAE, θ แบบ rolling) | 0.385 | 9.69 |
| PaLM-gecko | 0.219 | 10.57 |
| SBERT | 0.219 | 7.69 |
| BERT | 0.198 | 7.58 |
| SIC | 0.231 | 9.70 |
| BISC | 0.187 | 7.58 |
| ทั้งตลาด (Population) | 0.161 | – |

- ความตีความได้ (Table 2, หน้า 6): feature ที่สำคัญต่อหลายกลุ่มที่สุด 1% แรกตีความได้ 80% (G_CD) และ 77% (G_CDR) feature เฉลี่ย 62% เทียบกับ benchmark ของ Gemma 2 9B ที่ 76% และ baseline สุ่ม 51% กลุ่มมัธยฐานใช้ feature สำคัญเพียง 5% (G_CD) หรือ 1% (G_CDR) (Section 4.3)
- Appendix D รายงานว่า correlation ภายในกลุ่มของ G_CDR อยู่ระหว่าง 0.30–0.46 ในเกือบทุกปี สูงสุดปี 2020 ช่วง COVID-19

ข้อจำกัดที่ผู้เขียนเขียนเอง (Section 4.4, หน้า 7): *"We do not fine tune embedders, SAEs, or LLMs."* และ *"Reported Sharpe ratios should be interpreted cautiously as they may be sensitive to the choice of θ, slippage, regime shifts, and finite-sample bias (Lo, 2003; Bailey and López de Prado, 2012)."*

สิ่งที่ยังไม่ได้ตรวจหรืองานไม่ได้ระบุ:
- **ไม่หักต้นทุน** Appendix E: *"Following Miao (2014), we assumed zero transaction costs"* งานไม่ได้รายงานจำนวนคู่ที่เทรด จำนวนไม้ ระยะถือ หรือ turnover และไม่ได้อธิบายวิธีคำนวณ Sharpe ให้เป็นรายปี
- **ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคต** หลายจุด: (1) PCA ถูก fit บนข้อมูลทั้งปี 1996–2020 (เชิงอรรถที่ 6) รวมช่วง out-of-sample ของ backtest (2) Llama 3.1 8B ถูกฝึกด้วยข้อมูลที่ตัดในปี 2023 (จากความจำ ยังไม่ได้ตรวจ) ซึ่งหลังช่วงทดสอบทั้งหมด และงานไม่ได้ปิดชื่อบริษัทในข้อความ (3) θ ของ G_CD เลือกโดยให้ตัววัดเดียวกับที่รายงานสูงสุด ส่วน G_CDR ที่เป็นแบบ walk-forward ได้ Sharpe ต่ำกว่า (9.69) ซึ่งต่ำกว่า PaLM-gecko (10.57) และใกล้ SIC (9.70)
- **ยังไม่ได้ตรวจเรื่อง survivorship bias** Appendix A ระบุว่า *"ignoring any de-lists"* และ *"We only retain companies that are consistently available for at least five years"* ราคาจาก Yahoo Finance ก็มักไม่มีหุ้นที่ถูกถอดออกจากตลาด
- **ขนาดกลุ่มไม่ได้รายงาน** กลุ่มจาก MST ที่ตัดแน่นอาจเล็กมาก ซึ่งทำให้ correlation ภายในกลุ่มสูงขึ้นได้เอง งานไม่ได้แสดงจำนวนกลุ่มหรือจำนวนบริษัทที่ไม่ได้อยู่ในกลุ่มใด ทำให้เทียบ MC กับ baseline ที่มี 10–49 กลุ่ม (Table 4) ได้ยาก
- **ตัวเลขไม่ตรงกันในงาน:** MC ของ G_CDR เป็น 0.385 ใน Table 1 แต่ 0.391 ใน Appendix D และ Section 2.1 บอกว่าใช้ Llama 3.1 8B ขณะที่ model card ของ SAE ที่อ้างระบุว่าฝึกบน Llama 3 8B ส่วน Appendix E เขียนแหล่งราคาว่า *"We obtained stock price data via finance."* (ข้อความขาด)
- คู่ที่ผ่านเกณฑ์ correlation > 0.95 ของผลตอบแทนรายเดือน คือคู่ที่ราคาเคลื่อนไหวเหมือนกันมากอยู่แล้ว กลุ่มจากข้อความทำหน้าที่จำกัดคู่ที่ถูกทดสอบเท่านั้น

## สายที่มา
- ต่อยอดโดยตรงจาก [Vamvourellis et al. "Company Similarity using Large Language Models" (2023)](2023-vamvourellis-company-similarity-llm.md) ซึ่งงานนี้ทำซ้ำเป็น baseline ข้อสังเกต: รายการอ้างอิงของงานนี้สะกดชื่อผู้เขียนร่วมของ Vamvourellis et al. ผิด (เช่น "Michael Toth", "Shubham Bhagat", "Sara Pasquali") แต่เลข arXiv 2308.08031 ถูกต้อง
- เครื่องมือ SAE มาจาก Bricken et al. (2023) "Towards monosemanticity", Templeton et al. (2024) "Scaling monosemanticity", Gao et al. (2024) TopK SAE และวิธีอธิบาย feature อัตโนมัติของ Paulo et al. (2024) การจัดกลุ่มด้วย MST มาจาก Bonanno et al. (2004) "Networks of equities in financial markets"
- ด้าน pairs trading อ้าง Hong & Hwang (2023) "In search of pairs using firm fundamentals" ว่าคู่ที่คล้ายทางพื้นฐานลดความเสี่ยงที่ spread ไม่กลับ, Miao (2014) สำหรับกติกาการเข้าออก, Buchner et al. (2024) สำหรับ embedding เพื่อจัดอุตสาหกรรม, และรายงานของ Winton (2018) เรื่องการจัดกลุ่มหุ้นอย่างเป็นระบบ
- ไม่ได้อ้าง Hoberg & Phillips, Asset Embeddings หรือ Gatev et al. (2006)
- งานที่อ้างถึงประเด็นที่ SAE อาจไม่ได้ดีกว่าวิธีง่ายเสมอไป: Kantamneni et al. (2025) "Are sparse autoencoders useful?" ผู้เขียนยกมาเองใน Section 1

## แปลงเป็นการเทรดได้ไหม
ใช้เป็น **ตัวหาความสัมพันธ์และตัวกรองคู่ก่อนเข้า** ได้: กลุ่มจาก SAE จำกัดว่าคู่ไหนควรถูกทดสอบ cointegration ซึ่งตรงกับ z-score spread engine ที่มีอยู่ (งานใช้ ±1σ เข้า, กลับค่าเฉลี่ยออก, ±2σ ตัดขาดทุน) กลไกดึงราคากลับที่ผู้เขียนอ้างคือคู่ที่คล้ายกันทางพื้นฐานมีโอกาส spread ไม่กลับน้อยกว่า โดยอ้าง Hong & Hwang (2023) แต่งานนี้ไม่ได้ทดสอบกลไกนั้นแยกออกมา

จุดที่ต่างจาก embedding ธรรมดาคือ **อ่านได้ว่าทำไมคู่นี้อยู่ด้วยกัน** (feature ที่ทำให้กลุ่มเกาะกัน) ซึ่งใช้เป็นตัวกรองเชิงคุณภาพได้ เช่น ถ้า feature หลักของกลุ่มเป็นเรื่องที่ไม่ใช่ธุรกิจจริง (ภาษากฎหมาย ความเสี่ยงทั่วไป) ก็ไม่ควรเชื่อคู่นั้น งานไม่ได้ทดสอบการกรองแบบนี้

## ช่องว่างสำหรับรายย่อย
- **ทุกอย่างฟรีและผู้เขียนปล่อยโค้ดกับข้อมูล:** Llama 3.1 8B และ SAE ของ EleutherAI เปิดให้ใช้ ชุดข้อมูล feature ที่สกัดแล้วอยู่ใน GitHub ของผู้เขียน (หน้า 1) รายย่อยไม่ต้องรัน LLM เองถ้าใช้ปีที่มีในชุดข้อมูล (ถึงปี 2020) แต่ถ้าจะใช้ปีล่าสุดต้องรัน Llama 8B กับ 10-K เอง ซึ่งต้องใช้ GPU (ผู้เขียนใช้ AMD Mi250x 8 ตัว ตามหัวข้อ Acknowledgments แต่ไม่ได้บอกเวลาที่ใช้)
- **สิ่งที่ผู้เขียนเสนอแต่ไม่ได้ทำ (Section 5):** ใช้กับ portfolio diversification และ hedging, จูน θ และจำลองการเปลี่ยน regime, เปลี่ยน MST เป็น k-means, และ (Section 4.4) finetune SAE หรือ LLM
- **สิ่งที่ยังไม่มีใครทำในงานนี้:** backtest แบบหักต้นทุน, fit PCA แบบ walk-forward, รวมหุ้นที่ถูกถอดออกจากตลาด, รายงานจำนวนคู่และจำนวนไม้ต่อปี ทั้งหมดทำได้ด้วยข้อมูลฟรี
- **ความถี่และค่าธรรมเนียม:** กลุ่มเปลี่ยนปีละครั้งตาม 10-K แต่การเทรดใช้ราคารายวัน (Appendix E บันทึกมูลค่าพอร์ตทุกวันทำการ) กติกา ±1σ เข้าและออกที่ค่าเฉลี่ยมักทำให้เทรดบ่อยและกำไรต่อไม้บาง งานไม่ได้รายงานกำไรต่อไม้ จึงยังบอกไม่ได้ว่าชนะค่าธรรมเนียมของรายย่อยหรือไม่ (Q3)
- **ความถี่ข้อมูลผลตอบแทน:** งานใช้ผลตอบแทนรายเดือนในการวัด correlation และคัดคู่ ซึ่งรายย่อยทำซ้ำได้ง่ายด้วยข้อมูลฟรี
