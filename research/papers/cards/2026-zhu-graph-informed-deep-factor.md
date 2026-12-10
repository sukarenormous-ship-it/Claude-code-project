---
type: paper
kind: working-paper
check: full
ids:
  arxiv: 2611.34209
questions: [Q4, Q3, Q1]
markets: [us-equity]
mechanisms: []
carded: 2026-12-09
summary: >-
  เสนอ factor model ปัจจัยเดียวแบบไม่เชิงเส้นที่ loading ของหุ้นขึ้นกับเพื่อนบ้านในกราฟ FADE
  ซึ่งสร้างจากสหสัมพันธ์ของผลตอบแทนหลังตัดปัจจัยหลัก เพื่อทำ stat arb รายวันแบบ
  Avellaneda–Lee ใช้หุ้นที่เคยอยู่ใน S&P 500 จาก CRSP ช่วง 2000–2024 ทดสอบนอกตัวอย่าง
  2015–2024 ผู้เขียนรายงาน Sharpe 1.78 ก่อนหักต้นทุน สูงกว่าทุก baseline และเหลือ 0.90
  ที่ต้นทุน 2 bps
---
# Graph-Informed Deep Factor Model for Statistical Arbitrage

- **ผู้เขียน:** Evelyn Zhu, Mucheng Zhu, Brendan Martin, Mihai Cucuringu (UCLA Mathematics; Cucuringu สังกัด Oxford Statistics และ Oxford-Man Institute ด้วย)
- **ปีและที่เผยแพร่:** พฤศจิกายน 2026 · arXiv 2611.34209 (ฉบับ v2 ลงวันที่ 28 พ.ย. 2026, หมวด q-fin.ST)
- **ลิงก์:** https://arxiv.org/abs/2611.34209
- **ประเภท:** working paper
- **ตอบคำถามใน watchlist:** Q4, Q3 (Q1 ในฐานะตัวเทียบ เพราะกราฟในงานนี้มาจากราคา)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (ทุกหัวข้อ ตาราง 1–7 และรายการอ้างอิง) เลขหน้าในการ์ดนี้คือเลขที่พิมพ์ไว้ท้ายหน้าของงาน
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
เสนอ factor model แบบปัจจัยเดียวที่ไม่เป็นเชิงเส้น ซึ่ง loading ของหุ้นแต่ละตัวขึ้นกับ "เพื่อนบ้าน" ในกราฟความสัมพันธ์ที่เหลือหลังตัดปัจจัยหลักของตลาดออก เป้าหมายคือได้ residual ที่กลับสู่ค่าเฉลี่ยชัดขึ้นสำหรับ stat arb รายวันแบบ Avellaneda–Lee ผู้เขียนรายงาน Sharpe นอกตัวอย่าง 1.78 ก่อนหักต้นทุน สูงกว่าทุก baseline และการเพิ่มกราฟเข้าไปยก Sharpe จาก 1.59 เป็น 1.78

**ความสัมพันธ์ในงานนี้มาจากข้อมูลราคาล้วน** กราฟสร้างจากสหสัมพันธ์ของผลตอบแทนรายวันหลังตัดปัจจัยหลัก ไม่ได้ใช้ข้อมูลนอกราคาในการสร้างเส้นเชื่อม

## ทำที่ไหน
หุ้นสหรัฐฯ ที่เคยเป็นสมาชิก S&P 500 จาก CRSP (ต้องซื้อ) มกราคม 2000 ถึง ธันวาคม 2024 รวม 6,289 วันทำการ สมาชิกเป็นแบบตามเวลาจริง เข้าและออกตามวันที่เข้าดัชนีหรือถูกถอด รวมผลตอบแทนวันที่ถูก delist ด้วย มี PERMNO ไม่ซ้ำ 1,069 ตัว และมัธยฐาน 500 ตัวต่อวัน (Section 4.1, หน้า 10) ช่วงทดสอบนอกตัวอย่างคือ 2015–2024 แบ่งเป็นห้าหน้าต่างแบบขยาย แต่ละหน้าต่างฝึกจนถึงปีก่อน validation ใช้ปีถัดไป validate แล้วทดสอบสองปี (Section 4.2, หน้า 11)

ข้อมูลประกอบ: ลักษณะบริษัท 28 ตัวที่คำนวณจากราคาและปริมาณซื้อขายทั้งหมด (Table 1, หน้า 11) และตัวแปรมหภาค 178 ตัวจาก FRED-MD (ฟรี) (Section 4.1)

## ทำอย่างไร
**1. สร้างกราฟ FADE (Factor-Adjusted Dynamic EWMA)** ทุกวัน จากหน้าต่าง 252 วัน (Section 3.2, หน้า 5–7):
- คำนวณ Spearman correlation ถ่วงน้ำหนักแบบ EWMA ครึ่งชีวิต 60 วัน แล้ว shrink ด้วย Ledoit–Wolf
- ตัด eigenmode ใหญ่ออก K ตัว เลือกด้วย Ahn–Horenstein eigenvalue-ratio test แต่ไม่ต่ำกว่า 5 (สมการ 1) ส่วนที่เหลือคือความสัมพันธ์ที่ปัจจัยหลักอธิบายไม่ได้
- เก็บเพื่อนบ้าน 20 ตัวที่ค่าสัมบูรณ์สูงสุดต่อแถว **เก็บเครื่องหมายไว้** แล้วทำให้สมมาตร (สมการ 2)

ผู้เขียนเตือนเองว่า *"These associations describe the direction of historical co-movement and do not, by themselves, imply convergence, divergence, cointegration, or predictive lead–lag relationships."* (หน้า 7)

**2. โมเดล GIDF** (Section 3.3, หน้า 7–8) ลักษณะบริษัทต่อกับสถานะมหภาคที่บีบด้วย LSTM เหลือ 4 มิติ เข้า graph attention ที่มีเทอม bias จากน้ำหนักเส้นเชื่อม FADE แล้วผ่าน dense layer ได้ loading w ของหุ้นแต่ละตัว ปัจจัย f คือ projection ของผลตอบแทนบน w และ residual คือ R − f·w

**3. Loss** (Section 3.4, หน้า 9–10) รวมสามส่วน: เงื่อนไข no-arbitrage แบบ Hansen–Jagannathan, สัดส่วนความแปรปรวนที่ปัจจัยเดียวอธิบายไม่ได้, และ KL ที่ดึง attention ให้เข้าใกล้น้ำหนักเส้นเชื่อม ผู้เขียนบอกชัดว่า loss ไม่ได้บังคับให้ residual กลับสู่ค่าเฉลี่ย การกลับตัวจึงเป็นสมมติฐานที่ทดสอบนอกตัวอย่าง (หน้า 10)

**4. เทรด** (Section 4.2, หน้า 11–12) ใช้ s-score แบบ Avellaneda–Lee: residual ล่าสุดหารด้วยส่วนเบี่ยงเบนมาตรฐาน 60 วัน เข้าและออกด้วยเกณฑ์ที่มี hysteresis เข้าสถานะที่ราคาปิดของวัน t และรับผลตอบแทนปิดถึงปิดของวันถัดไป ผู้เขียนเขียนว่าเทียบเท่ากับการส่งคำสั่งใน closing auction หรือราว 15:50 ET ใช้กติกาเดียวกันกับทุกโมเดล

## ต่างจากวิธีทั่วไปตรงไหน
- ใส่กราฟเข้าไปที่ **ขั้นสร้าง loading ของ factor model** ไม่ใช่ที่ขั้นเทรดหรือจัดกลุ่ม ผู้เขียนแยกตัวเองจาก Attention Factors (Epstein et al., 2025) ว่าโมเดลนั้นใช้แค่ลักษณะบริษัทเป็น input ของ attention (Section 1, หน้า 2)
- กราฟสร้างจาก **residual correlation หลังตัด eigenmode หลัก** และเก็บเครื่องหมายบวกลบ แทน correlation ดิบ
- แยกการสร้าง residual ออกจากกติกาเทรดอย่างตั้งใจ เพื่อวัดคุณภาพ residual อย่างเดียว
- ข้อมูลที่ใช้เป็นแบบแผนเดิม (ราคา ปริมาณ มหภาค) ความต่างอยู่ที่เครื่องมือ ไม่ใช่วัตถุดิบ

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-004](../../ideas/I-004.md) ใช้กราฟ residual ของ Zhu กับการถือที่นานขึ้น หรือเป็นตัวกรองของคู่ · เปลี่ยนกรอบเวลา, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-071](../../ideas/I-071.md) เส้นลบในกราฟ residual ของ Zhu: คู่แข่งจริงหรือผลข้างเคียงของการตัด eigenmode และใช้เทรดข่าวงบที่ส่งไปหาเพื่อนขั้วลบ · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-072](../../ideas/I-072.md) ความหนาแน่นของกราฟ residual ภายในธีม เป็นตัววัดความแออัดของเงินที่ไล่ธีม และทำนายการกลับตัวรายเดือนของทั้งธีม · ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-073](../../ideas/I-073.md) อย่าให้ factor กินแหล่งกำไร: กราฟแบบไหนควรอยู่ใน loading ระหว่างกราฟราคา กราฟการถือร่วม และกราฟนักวิเคราะห์ร่วม · กลไกเดิม ข้อมูลใหม่, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน · สถานะ: เปิด
- [I-074](../../ideas/I-074.md) เพื่อนบ้านในกราฟ residual ขยับก่อน: residual ของเพื่อนทำนายแบบตามกัน ขณะที่ residual ของตัวเองทำนายแบบกลับตัว · ข้อจำกัดเป็นไอเดีย, กลับทิศ, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขที่ผู้เขียนรายงานเอง ช่วงนอกตัวอย่าง 2015–2024 ต่อกันจากห้าหน้าต่าง:
- **Table 2 (หน้า 12) ก่อนหักต้นทุน:** GIDF Sharpe 1.781, Sortino 1.999, MaxDD −7.8%, ผลตอบแทน 15.6% ต่อปี, ความผันผวน 8.7% ส่วน GIDF ที่ใช้กราฟ identity (ไม่มีเพื่อนบ้าน) ได้ 1.593 baseline ได้ 0.524 ถึง 1.032 (Avellaneda–Lee PCA K = 40 ได้ 0.550, Fama–French six-factor ได้ 0.930, conditional autoencoder ได้ 1.032)
- **ส่วนที่มาจากกราฟ:** Sharpe ต่างกัน +0.165 ถึง +0.264 ข้ามเกณฑ์เข้า |s| = 1.00 ถึง 2.00 มีนัยสำคัญที่ p < 0.05 สามในห้าเกณฑ์ และ p < 0.10 ทั้งห้า (Table 4, หน้า 15) แต่ PnL รายวันของ GIDF กับแบบ identity มีสหสัมพันธ์ราว 0.96 ผู้เขียนตีความว่า *"FADE primarily improving the performance of an existing signal rather than necessarily generating an independent source of trading returns"* (หน้า 18)
- **ต้นทุน (Table 7, หน้า 19):** turnover รายวันเฉลี่ย 154% Sharpe สุทธิ 1.341 ที่ 1 bp, 0.900 ที่ 2 bps และ −0.426 ที่ 5 bps ต่อหน่วยที่เทรด ทุกโมเดลขาดทุนที่ 5 bps
- **Long-short decile รายวัน (Table 5, หน้า 16):** ผลตอบแทน 22.9% ต่อปี Sharpe 1.28 alpha ราว 1.80% ต่อเดือนเทียบ FF6 (NW t = 3.71) R² ต่ำกว่า 1%
- **SPONGE cluster σ (Table 6, หน้า 18):** ใช้ σ ของกลุ่มแทน σ ของหุ้นตัวเองใน s-score ยก Sharpe ของ GIDF เป็น 1.875 และยกทุกโมเดลในตาราง
- **ความไวของพารามิเตอร์ (Table 3, หน้า 14):** ทุกแบบอยู่ภายใน −0.174 Sharpe ของค่าหลัก ครึ่งชีวิต 120 วันแย่สุด (1.607)

ข้อจำกัดที่ผู้เขียนเขียนเอง: ความต่างจาก baseline ภายนอก *"reflects the combined effects of differences in model architecture, training objective, macroeconomic conditioning, and graph information"* (หน้า 12), baseline เชิงลึกสองตัวสร้างมาสำหรับข้อมูลรายเดือนแล้วถูกฝึกใหม่ที่รายวัน (หน้า 12), alpha *"does not exclude exposure to omitted, nonlinear, conditional, or time-varying sources of systematic risk"* (หน้า 17), และการประมาณ R_f ≈ 0 อาจไม่เล็กพอในช่วงดอกเบี้ยสูง (หน้า 9)

สิ่งที่ยังไม่ได้ตรวจ:
- ยังไม่ได้ตรวจเรื่องข้อมูลมหภาค: loading ใช้ *"the contemporaneous macroeconomic state m_t"* (หน้า 12) จาก FRED-MD ซึ่งเป็นข้อมูลรายเดือนที่ประกาศช้าและถูกแก้ย้อนหลัง งานไม่ได้บอกว่าใช้ vintage ตามเวลาจริงหรือเลื่อนวันประกาศ
- ยังไม่ได้ตรวจเรื่องลักษณะ `rank` ที่ Table 1 เขียนว่า *"Same-day return rank in universe"* เทียบกับข้อความว่าใช้ข้อมูลถึงวัน t − 1 (หน้า 10) และ loading ใช้ x ของวัน t − 1 (หน้า 12)
- ยังไม่ได้ตรวจเรื่องการเลือก hyperparameter: เลือกจาก validation ของหน้าต่างแรกแล้วตรึงไว้ (หน้า 10) แต่ค่าของ FADE (K_nn, K_min, ครึ่งชีวิต) ถูกรายงานความไวบนช่วงทดสอบใน Table 3
- ยังไม่ได้ตรวจเรื่องต้นทุนจริงของรายย่อย: Table 7 คิดต้นทุนเป็น bps ต่อหน่วยที่เทรดแบบคงที่ ไม่รวม short borrow และ slippage ที่ราคาปิด
- งานไม่ได้บอกว่าจะเปิดโค้ดของ GIDF มีเพียงลิงก์ของ AlphaMark ที่ใช้ประเมิน

## สายที่มา
- ต่อยอดจาก: Avellaneda and Lee (2010) "Statistical arbitrage in the US equities market" (s-score), Chen, Pelger, and Zhu (2024) "Deep learning in asset pricing" (SDF แบบ no-arbitrage), Gu, Kelly, and Xiu (2021) conditional autoencoder, Kelly, Pruitt, and Su (2019) IPCA, Guijarro-Ordonez, Pelger, and Zanotti (2025) "Deep learning statistical arbitrage", Epstein, Wang, Choi, and Pelger (2025) "Attention factors for statistical arbitrage" (state of the art ที่เทียบ)
- สาย graph ของกลุ่ม Cucuringu: SPONGE (Cucuringu et al., 2019), Jin, Cucuringu, and Cartea (2023) "Correlation matrix clustering for statistical arbitrage portfolios", Bennett, Cucuringu, and Reinert (2022) lead–lag network clustering
- สาย GNN ที่ใช้ความสัมพันธ์บริษัทจากข้อมูลนอกราคา: Chen, Wei, and Huang (2018) "Incorporating corporation relationship via graph convolutional neural networks" ซึ่งงานนี้อ้างแต่ไม่ได้ใช้วิธีนั้น
- **ไม่ได้อ้าง** Gabaix et al. "Asset Embeddings" ([การ์ด](2025-gabaix-asset-embeddings.md)), Hoberg–Phillips หรือ Cohen–Frazzini
- ยังไม่ได้ตรวจว่ามีงานใดต่อยอดงานนี้แล้ว

## แปลงเป็นการเทรดได้ไหม
- งานนี้ **เป็น spread ที่เทรดได้โดยตรง** ในรูปแบบ residual ของหุ้นเทียบกับพอร์ตเลียนแบบ กลไกดึงกลับที่สมมติคือ residual กลับสู่ค่าเฉลี่ยในหนึ่งถึงไม่กี่วัน ไม่ใช่การรับรู้ข้อมูลช้า
- ชิ้นส่วนที่ยกไปใช้กับ z-score spread engine ได้โดยไม่ต้องใช้ deep learning:
  - ตัด eigenmode หลัก 5 ตัวขึ้นไปก่อนหาเพื่อนบ้าน แทนการจับคู่จาก correlation ดิบ (Section 3.2)
  - หารด้วย σ ของกลุ่มที่ได้จาก SPONGE แทน σ ของหุ้นตัวเอง ซึ่งยก Sharpe ของ **ทุก** โมเดลในตาราง รวม PCA แบบเดิม (Table 6)
- ส่วนที่เป็นกราฟยังเป็นความสัมพันธ์จากราคา ซึ่งอยู่ในพื้นที่ที่ผู้ใช้มองว่าแออัด

## ช่องว่างสำหรับรายย่อย
- **สิ่งที่ผู้เขียนเสนอแต่ยังไม่ได้ทำ** (Section 5, หน้า 19–20): *"The framework also admits alternative graph constructions based on economically specified factor residuals, directed lead–lag relationships, order-flow dependencies, and multiple observation frequencies. Such extensions could help distinguish persistent economic relationships from transient cross-sectional trading pressure."* ช่องนี้เปิดให้ใส่กราฟจากข้อมูลนอกราคา (ลูกค้า-ซัพพลายเออร์, การถือครองร่วมจาก 13F, ความคล้ายของ 10-K) เข้าไปแทน FADE โดยใช้ ablation แบบ identity ของงานนี้เป็นตัวเทียบ ยังไม่มีใครในงานนี้ทำ นอกจากนี้ยังเสนอโมเดลหลายปัจจัยและนโยบายเทรดแบบ end-to-end ไว้เป็นงานต่อ
- **ข้อมูล:** ผลตอบแทนรายวันหาได้ฟรีจาก Yahoo Finance แต่รายชื่อสมาชิก S&P 500 ตามเวลาจริงและผลตอบแทนวัน delist อยู่ใน CRSP ที่ต้องซื้อ FRED-MD ฟรี
- **ความถี่เทียบค่าธรรมเนียม:** เทรดรายวันที่ราคาปิด turnover ราว 154% ต่อวัน ผลกลายเป็นลบที่ 5 bps (Table 7) จุดคุ้มทุนตามตารางอยู่ระหว่าง 2 ถึง 5 bps ต่อหน่วยที่เทรด ซึ่งรายย่อยที่จ่าย spread และ slippage เองแทบไม่มีทางอยู่ต่ำกว่า ส่วนที่รายย่อยใช้ได้จริงคือแนวคิดการสร้างกราฟและการหาร σ แบบกลุ่ม ไปใช้กับความถี่ที่ต่ำกว่า ซึ่งงานนี้ไม่ได้ทดสอบ
- **ฮาร์ดแวร์:** ฝึกห้าหน้าต่างใช้เวลาราว 5 ชั่วโมงบน GPU RTX 5080 ตัวเดียว (หน้า 10) อยู่ในระดับที่บุคคลทำได้
