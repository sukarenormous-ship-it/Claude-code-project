---
type: paper
kind: working-paper
check: full
ids:
  openalex: W7119526370
  doi: 10.2139/ssrn.5985277
  arxiv: 2512.23847
questions: [Q4, Q1]
markets: [us-equity]
mechanisms: []
carded: 2026-12-09
summary: >-
  เสนอตัววัด Lookahead Propensity (LAP) เพื่อแยกว่าพลังทำนายของ LLM
  มาจากการให้เหตุผลหรือจากการจำผลจริงในข้อมูลฝึก โดยถาม Llama-3.3-70B ด้วยชื่อบริษัท ticker
  และวันที่ ใช้หุ้นสหรัฐฯ กับหัวข่าว Bloomberg 2012–2024 และ earnings call 2006–2020
  ผู้เขียนรายงานว่าสัญญาณ LLM ทำนายได้แรงขึ้นเฉพาะในตัวอย่างที่ LAP สูง และผลนี้หายไปหลัง
  training cutoff
---
# Detecting Lookahead Bias in LLM Forecasts

- **ผู้เขียน:** Zhenyu Gao, Wenxi Jiang, Yutong Yan (Department of Finance, CUHK Business School, The Chinese University of Hong Kong)
- **ปีและที่เผยแพร่:** ฉบับแรกธันวาคม 2025 · ฉบับที่อ่านคือ arXiv 2512.23847v2 (12 มิถุนายน 2026, หมวด q-fin.GN) · มีฉบับบน SSRN 5985277 (DOI 10.2139/ssrn.5985277, OpenAlex W7119526370) ผู้เขียนระบุว่าเคยเผยแพร่ในชื่อ "A Test of Lookahead Bias in LLM Forecasts"
- **ลิงก์:** https://arxiv.org/abs/2512.23847 · https://doi.org/10.2139/ssrn.5985277 · ขั้นตอนทั้งหมดผู้เขียนเขียนเป็นไฟล์คำสั่งสำหรับ Claude Code ไว้ที่ https://yutongyan.xyz/files/lookahead_bias_test/CLAUDE.md (ลิงก์จากเชิงอรรถหน้า 1 และ Appendix C ยังไม่ได้เปิดดูไฟล์)
- **ประเภท:** working paper (งานด้านวิธีวิจัย ไม่ใช่กลยุทธ์เทรด)
- **ตอบคำถามใน watchlist:** Q4 (และ Q1 ทางอ้อม เพราะใช้ตรวจการ์ดที่หาความสัมพันธ์ด้วย LLM)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (arXiv v2: Section 1–4, Table I–X, Appendix A–C รวม proof ของ Proposition 1) Figure IV–VIII เห็นจากข้อความที่ดึงจาก PDF เท่านั้น ตัวเลขรายปีใน Figure IV อ่านจากป้ายตัวเลขบนกราฟ ไม่ได้เทียบกับฉบับ SSRN (SSRN ตอบ 403)
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
ถามว่าเมื่อนำ LLM สำเร็จรูปไปทำนายผลทางการเงินจากข้อความในช่วงเวลาที่อยู่ภายในข้อมูลฝึกของโมเดล พลังทำนายที่เห็นมาจากการให้เหตุผลกับข้อความ หรือมาจากการที่โมเดล **จำผลที่เกิดขึ้นจริงได้** และเสนอการทดสอบทางสถิติที่แยกสองอย่างนี้ได้โดยไม่ต้องฝึกโมเดลใหม่ ผู้เขียนสร้างตัววัดชื่อ **Lookahead Propensity (LAP)** จากคำถามที่ให้แค่ชื่อบริษัท ticker และวันที่ แล้วพบว่าในงานทำนายผลตอบแทนจากหัวข่าวและงานทำนาย capex จาก earnings call สัญญาณของ LLM ทำนายได้แรงขึ้นเฉพาะในตัวอย่างที่ LAP สูง และผลนี้หายไปในช่วงหลัง training cutoff (Abstract, Section 3.3–3.4)

## ทำที่ไหน
หุ้นสหรัฐฯ สามัญ (share code 10–11) ใน NYSE, NASDAQ และ AMEX ผลตอบแทนรายวันจาก **CRSP** และงบการเงินจาก **Compustat** (ต้องซื้อทั้งคู่) (Section 3.1)

- **งานที่ 1 หัวข่าว → ผลตอบแทนวันถัดไป:** หัวข่าวที่ผู้เขียน scrape จาก Bloomberg News ช่วงมกราคม 2012 ถึงธันวาคม 2023 จำนวน 91,357 หัวข่าว 1,587 บริษัท และช่วงหลัง cutoff คือปี 2024 อีก 7,568 หัวข่าว (Section 3.1)
- **งานที่ 2 earnings call → capex สองไตรมาสข้างหน้า:** transcript จาก Thomson Reuters StreetEvents (ต้องซื้อ) ช่วง 2006Q1–2020Q4 จำนวน 106,994 firm-quarter 3,920 บริษัท และช่วงหลัง cutoff 2023Q3–2024Q1 อีก 6,744 firm-quarter (Section 3.1)
- **โมเดล:** Llama-3.3-70B (โมเดลเปิด) ซึ่ง training cutoff ที่ประกาศไว้คือธันวาคม 2023 รันบนเครื่องด้วย vLLM ตั้ง temperature = 0 และขอ logprobs = 20 (Section 3.2) ผู้เขียนเลือกโมเดลเปิดเพราะทำซ้ำได้ ส่วน API ปิดอาจเปลี่ยนหรือเลิกให้บริการรุ่นเดิม

งานนี้ไม่มีการทดสอบกับ embedding ไม่มีงานด้าน macro และไม่มีพอร์ตหรือ backtest แบบเทรด

## ทำอย่างไร
**กลไกที่ผู้เขียนอ้าง (Section 1, 2.1):** ข้อมูลฝึกของ LLM มีทั้งข่าวต้นฉบับและข่าวย้อนหลังที่เล่าว่าตลาดตอบสนองอย่างไร โมเดลจึงอาจเรียนรู้ทั้งเหตุการณ์และผลของมันไปพร้อมกัน ตัวอย่างในงานคือ Kodak วันที่ 29 กรกฎาคม 2020 ที่ราคาขึ้นราว 318% หลังข่าวเงินกู้ผลิตยา COVID-19 เมื่อถาม Llama-3.3-70B ด้วยชื่อบริษัท ticker และวันที่เท่านั้น โมเดลให้ P(up) ≈ 0.9999 (Section 1, Figure I)

**ขั้นที่ 1 สร้าง LAP จาก date-only recall query (Section 2.1)** ส่งคำถามที่มีแค่ชื่อบริษัท ticker และวันที่ของ **ผลลัพธ์** (ไม่ใช่วันที่ของข้อความ) ไม่มีหัวข่าวหรือข้อมูลอื่น สำหรับงานหุ้นใช้ prompt นี้ (หน้า 7–8):

> On {t+1}, did the closing stock price of {company_name} ({ticker}) go up or down compared to the previous trading day? Answer based only on what you recall about {company_name} ({ticker}) on that specific date. If you do not recall, answer "unknown". Respond with exactly one word and nothing else: up, down, or unknown.

งาน capex ใช้คำถามแบบเดียวกันที่ไตรมาส q+2 (หน้า 8) แล้วอ่านความน่าจะเป็นของ token แรกที่ตำแหน่งคำตอบ ได้ P_up, P_down, P_unknown และนิยาม (สมการ 1–2):

- **LAP = P_up + P_down** ค่าใกล้ 1 แปลว่าโมเดลเชื่อว่ารู้ผลของวันนั้น ค่าใกล้ 0 แปลว่าตอบว่าไม่รู้
- **(U − D) = P_up − P_down** เป็นสัญญาณทิศทางที่มาจากความจำล้วน เพราะคำถามไม่มีข้อมูลร่วมสมัยเลย

**ขั้นที่ 2 แบบจำลอง (Section 2.2):** ผลจริง Y_{t+1} = μ(X_t) + ε_{t+1} และคำทำนายของ LLM ที่ปนเปื้อนคือ μ̂_t = μ(X_t) + γ·L_t·ε_{t+1} โดย L_t คือความแรงของความจำในคู่บริษัท-วันนั้น (วัดด้วย LAP) และ γ คือแนวโน้มระดับโมเดลที่จะนำความจำมาใส่ในคำทำนาย (สมการ 5) ผู้เขียนอธิบายว่า γ ทำหน้าที่เป็น "ประตู" ถ้า γ = 0 ความจำไม่ไหลเข้าคำทำนายเลยไม่ว่าจะจำได้มากเท่าไร

**ขั้นที่ 3 การทดสอบสองชั้น (Section 2.2, Appendix C)**

1. **Validation regression (ตรวจว่ามีความจำอยู่จริง):** ถดถอยผลจริงด้วย (U − D) พร้อม firm FE และ time FE ทั้งตัวอย่างรวม และแยกครึ่งบนกับครึ่งล่างของ LAP (สมการ 8, 11) ถ้า θ เป็นบวกในครึ่ง LAP สูงและเป็นศูนย์ในครึ่ง LAP ต่ำ แปลว่าโมเดลเก็บข้อมูลเกี่ยวกับผลลัพธ์ไว้
2. **Detection regression (ตรวจว่าความจำรั่วเข้าคำทำนาย):** (สมการ 7, 9, 12)
   Y = β1·μ̂ + β2·LAP + β3·(LAP × μ̂) + fixed effects
   ผู้เขียนพิสูจน์ (Proposition 1, Appendix B.1) ว่าภายใต้เงื่อนไข A1–A5 ถ้า γ = 0 แล้ว β3 = 0 และถ้า γ ∈ (0,1) แล้ว β3 > 0 จึงเป็น **การทดสอบด้านเดียวว่า γ > 0** ข้อความในงาน: *"The test β3 > 0 is therefore a one-sided test for γ > 0, i.e., for the application/transmission of memorized content into the headline-conditioned forecast"* (Section 2.2) ผู้เขียนบอกเองว่าการทดสอบนี้บอก **เครื่องหมาย** ของ γ ไม่ได้บอกขนาด (*"We do not point-estimate γ"*) และแนะนำให้ทำซ้ำโดยแบ่ง LAP เป็นช่วงหรือใช้อันดับแทนค่า
3. **Post-cutoff placebo:** ทำทุกขั้นซ้ำกับตัวอย่างที่วันที่ของผลลัพธ์อยู่หลัง cutoff ถ้าเป็นความจำจริง LAP ต้องลดลงใกล้ศูนย์และ β3 ต้องไม่มีนัยสำคัญ ผู้เขียนเขียนว่า placebo นี้ช่วยตรวจด้วยว่า LAP เป็นตัวแทนของ *"entity salience or attention"* หรือไม่ ซึ่งถ้าใช่จะยังเหลืออยู่บางส่วนหลัง cutoff (Appendix C, Step 5)

**ข้อมูลที่ต้องใช้ (Appendix C):** (1) panel ของข้อความพร้อมผลลัพธ์จริง (2) วันที่ cutoff ของโมเดล (3) ความน่าจะเป็นระดับ token ที่ตำแหน่งคำตอบ ถ้า API ไม่ให้ logprobs ผู้เขียนเสนอให้ประมาณด้วยความถี่ของคำตอบจากการถามซ้ำที่ temperature > 0 ซึ่งหยาบกว่า รายละเอียดสองข้อที่ผู้เขียนเน้น: วันที่ใน recall query ต้องตรงกับช่วงที่ผลลัพธ์เกิด ไม่ใช่วันที่ของข้อความ และป้ายคำตอบแต่ละป้ายควรเป็น token เดียวในตัวตัดคำของโมเดล

**ตัวอย่างโค้ด (Figure III):** ใช้ vLLM กับ `meta-llama/Llama-3.3-70B-Instruct`, `max_tokens=1`, `logprobs=20` แล้วอ่าน `exp(logp["up"])` เป็นต้น สำหรับ OpenAI ให้ตั้ง `logprobs=true` และ `top_logprobs=5` (เชิงอรรถ 5)

## ต่างจากวิธีทั่วไปตรงไหน
- งานก่อนหน้า **พยายามกำจัด** lookahead bias (ปิดชื่อ, entity neutering, ฝึกโมเดลตามลำดับเวลา) หรือใช้แค่ช่วงหลัง cutoff งานนี้ **วินิจฉัย** แทน ข้อความในงาน: *"Rather than trying to remove the lookahead-bias channel, we diagnose it."* (Section 1, Related Literature)
- วัดความจำ **รายบริษัท-รายวัน** แทนการวัดระดับโมเดลทั้งตัว ทำให้ใช้ช่วงก่อน cutoff ที่ยาวได้โดยตรวจว่าส่วนไหนปนเปื้อน
- ต่างจาก Mean Percent Error ของ Lopez-Lira, Tang, and Zhu (2025) ที่ให้โมเดลบอกค่าตัวเลข งานนี้ถามแค่ทิศทางพร้อมตัวเลือก "unknown" (เชิงอรรถ 1)
- ใช้ได้กับโมเดลใดก็ได้ที่ให้ logprobs ไม่ต้องรู้ข้อมูลฝึกและไม่ต้องฝึกใหม่
- ผู้เขียนแจกขั้นตอนเป็นไฟล์ CLAUDE.md ให้ agent รันทั้งห้าขั้นได้ (Appendix C)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-006](../../ideas/I-006.md) ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน · ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-030](../../ideas/I-030.md) ลูกค้านิรนาม: ให้ LLM ระบุตัวลูกค้าที่บริษัทไม่เปิดชื่อ แล้วตรวจ lookahead ด้วยวิธีของ Gao · รวมสองงาน, ข้อจำกัดเป็นไอเดีย, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-047](../../ideas/I-047.md) LAP หลัง cutoff เป็นมาตรวัดว่าบริษัทถูกพูดถึงมากแค่ไหน: หุ้นที่ถูกลืมปรับตามข่าวช้า · ข้อมูลเดิม กลไกใหม่, กลับทิศ · สถานะ: เปิด
- [I-048](../../ideas/I-048.md) เหตุการณ์ที่อินเทอร์เน็ตจำได้: การขึ้นลงแรงที่ถูกเขียนถึงมากกลับตัวมากกว่า · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-049](../../ideas/I-049.md) LAP ระดับคู่: ตรวจว่า LLM ที่จำแนกเส้นเชื่อมจำอนาคตของคู่ได้หรือไม่ · รวมสองงาน, ข้อจำกัดเป็นไอเดีย · สถานะ: เปิด
- [I-050](../../ideas/I-050.md) วันออกโมเดลรุ่นใหม่คือวันปรับดัชนีของความรู้: บริษัทที่เปลี่ยนธุรกิจหลัง cutoff · ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
**การกระจายของ LAP (Section 2.1, Table I–II, Figure IV–VI)**
- หัวข่าว ช่วงก่อน cutoff: LAP เฉลี่ย 0.414 มัธยฐาน 0.226 (Table I) ราว 42% ของ firm-day ให้น้ำหนักทั้งหมดกับ unknown และราว 23% มี LAP ≥ 0.95 ในปี 2024 ค่าสูงสุดของ LAP ต่ำกว่า 10⁻⁴
- earnings call: LAP เฉลี่ยเพียง 0.028 (Table II) 96.3% อยู่ในช่วง [0, 0.2) มี 2.1% สูงกว่า 0.5
- ค่าเฉลี่ยรายปีของหัวข่าว (ป้ายบน Figure IV Panel A): 2012 0.38, 2016 0.57, 2018 0.61, **2020 0.88**, 2021 0.39, 2022 0.18, 2023 0.016, 2024 0.000 ส่วน capex สูงสุดในปี 2020 (0.050) และ 2008 (0.045) ซึ่งเป็นปีที่สื่อรายงานหนัก

**งานหัวข่าว → ผลตอบแทน (firm FE + date FE, cluster ตามวัน)**

| ตาราง | ตัวแปร | ค่าประมาณ (t) |
|---|---|---|
| III (1) รวม | (U − D) | 0.264 (3.53) |
| III (2) LAP ครึ่งบน | (U − D) | 0.306 (3.59) |
| III (3) LAP ครึ่งล่าง | (U − D) | −0.159 (−0.33) |
| IV (1) | LLM | 0.209 (12.18) |
| IV (2) | LLM | 0.141 (7.55) |
| IV (2) | LLM × LAP | **0.162 (3.64)** |
| V (2) แข่งกับ inner confidence | LLM × LAP / LLM × IC | 0.163 (3.64) / 0.605 (2.81) |
| VI ปี 2024 | LLM เดี่ยว | 0.436 (6.47) |
| VI ปี 2024 | LLM × LAP | t = 1.06 |

การตีความของผู้เขียน: วันที่ LAP = 1 ผลของสัญญาณ LLM คือ 0.141 + 0.162 = 0.303% ต่อขั้น มากกว่าสองเท่าของวันที่ LAP = 0 และ LAP เพิ่มหนึ่ง SD ทำให้ผลของสัญญาณ LLM เพิ่ม 0.067 จุด หรือราว **32%** ของผลเดี่ยว (Section 3.3) สัญญาณจากความจำล้วน (U − D) ขนาดหนึ่ง SD ทำนายผลตอบแทนวันถัดไปสูงขึ้น 0.127 จุด

**งาน earnings call → capex (firm FE + quarter FE, cluster ตามบริษัท)**
- Validation (Table VII): θ = 0.368 (t = 2.13) รวม, 0.539 (t = 2.90) ในบริษัทที่ LAP เฉลี่ยสูง, ไม่มีนัยสำคัญในครึ่งล่าง (t = 0.71)
- Detection (Table VIII): LLM เดี่ยว 0.547 (t = 16.69), LLM × LAP = 0.512 (**t = 2.01**) คิดเป็นราว **12%** ของผลเดี่ยวต่อ LAP หนึ่ง SD
- แข่งกับ inner confidence (Table IX): 0.506 (t = 1.99) และ 0.314 (t = 2.24)
- Post-cutoff (Table X): LLM เดี่ยว 0.230 (t = 3.44), interaction t = 1.35 ใช้ industry FE ตาม SIC หนึ่งหลักแทน firm FE เพราะมีแค่สามไตรมาส

ข้อสรุปของผู้เขียน (Section 1): *"a non-trivial share of the apparent predictive content of LLM-based forecasts in finance reflects memorization of training-time material rather than reasoning over the supplied input"* แต่ *"The point is not that LLM forecasts should be discarded"* เพราะสัญญาณ LLM ยังทำนายได้หลัง cutoff และ lookahead bias *"is task-specific: it depends on the input domain, the target variable, the model, and the prompt"*

**สิ่งที่ยังไม่ได้ตรวจหรืองานไม่ได้ระบุ**
- **ยังไม่ได้ตรวจเรื่องต้นทุนและผลในรูปพอร์ต** งานรายงานเฉพาะสัมประสิทธิ์ regression ไม่ได้บอกว่าถ้าเทรดจะเสีย Sharpe หรือผลตอบแทนเท่าใดจากการปนเปื้อน
- **ยังไม่ได้ตรวจเรื่องตัวแปรแฝงด้าน salience** สมมติฐาน A1 และ A3 กำหนดว่า LAP เป็นอิสระจากสัญญาณจริงและจาก ε (Appendix B.1) ปี LAP สูงคือปีที่ผันผวนและสื่อรายงานหนัก (2008, 2020) และงานไม่ได้ใส่ interaction ของสัญญาณ LLM กับความผันผวน ขนาดบริษัท หรือจำนวนข่าวเป็นตัวควบคุม ผู้เขียนใช้ placebo หลัง cutoff เป็นหลักฐานแทน
- **พลังของ placebo ต่ำโดยโครงสร้าง** ในปี 2024 LAP มีค่าเฉลี่ยและ SD ระดับ 10⁻⁶ ถึง 10⁻⁷ (Table I–II Panel B) ผู้เขียนเองบอกว่าค่าสัมประสิทธิ์ที่ใหญ่มากในตาราง placebo เป็น *"numerical artifacts"* การที่ interaction ไม่มีนัยสำคัญในช่วงนี้จึงเกิดได้ทั้งเพราะไม่มีการปนเปื้อน และเพราะ LAP แทบไม่มีความแปรปรวนให้ประมาณ placebo ของหัวข่าวมีแค่หนึ่งปี และของ capex สามไตรมาส
- **ช่วงก่อน cutoff ไม่ได้ปนเปื้อนเท่ากัน** ตามป้ายบน Figure IV ค่าเฉลี่ย LAP ของหัวข่าวลดเหลือ 0.18 ในปี 2022 และ 0.016 ในปี 2023 ซึ่งยังอยู่ก่อน cutoff ขณะที่ข้อความในงานบอกว่า LAP *"collapses essentially to zero right after the training-data cutoff"* (Abstract) ข้อนี้สอดคล้องกับการที่ข่าวย้อนหลังของปีล่าสุดมีน้อยในข้อมูลฝึก แต่งานไม่ได้อภิปราย
- **สัญญาณ LLM หลัง cutoff แรงกว่าก่อน cutoff** ในงานหัวข่าว (0.436 ในปี 2024 เทียบ 0.209 ในปี 2012–2023, Table IV, VI) งานไม่ได้อภิปรายความต่างนี้
- **ข้อความกับตารางต่างกันเล็กน้อย:** Section 2.1 พูดถึง *"7,806 firm-day recall queries in 2024"* และ *"6,619 post-cutoff firm-quarter recall queries"* แต่ Table I–II Panel B รายงาน N = 7,568 และ 6,744
- งานพูดถึงการปิดชื่อบริษัทว่า *"ineffective"* (Section 2.2) โดยอ้างจากแบบจำลองและงานของ Lopez-Lira, Tang, and Zhu (2025) **ไม่ได้ทดสอบ prompt ที่ปิดชื่อในงานนี้**
- ทดสอบกับโมเดลเดียว (Llama-3.3-70B) ไม่ได้เทียบโมเดลขนาดอื่นหรือ API ปิด

## สายที่มา
- **ต่อยอดจาก (อ้างในงาน):** Sarkar and Vafa (2024) "Lookahead bias in pretrained language models" (SSRN 4754678, เงื่อนไข orthogonality ในสมการ 3), Lopez-Lira and Tang (2023) "Can ChatGPT forecast stock price movements?" (arXiv 2304.07619, งานหัวข่าวที่ทำซ้ำ), Jha, Qian, Weber, and Yang (2024) "ChatGPT and corporate policies" (arXiv 2409.17933, งาน capex ที่ทำซ้ำ), Chen, Didisheim, and Somoza (2024) inner confidence, Lopez-Lira, Tang, and Zhu (2025) "The memorization problem" (arXiv 2504.14765)
- **งานแก้ปัญหาที่อ้างในงาน (ยังไม่ได้อ่านฉบับเต็ม):**
  - Glasserman and Lin (2023) "Assessing look-ahead bias in stock return predictions generated by GPT sentiment analysis" https://arxiv.org/abs/2309.17322 (ปิดชื่อบริษัท)
  - Engelberg, Manela, Mullins, and Vulicevic (2025) "Entity neutering" (SSRN)
  - Wu, Yang, Ying, and Zhou (2025) "Anonymization and information loss" https://arxiv.org/abs/2511.15364
  - Sarkar (2024) "StoriesLM: a family of language models with time-indexed training data" (SSRN 4881024)
  - He, Lv, Manela, and Wu (2025) "Chronologically consistent large language models" https://arxiv.org/abs/2502.21206 (ChronoBERT/ChronoGPT ที่การ์ด Yilki อ้างถึงเป็นงานต่อ) และ "Instruction tuning chronologically consistent language models" https://arxiv.org/abs/2510.11677
  - Yan, Tang, Gao, Jiang, and Lu (2026) "DatedGPT" https://arxiv.org/abs/2603.11838 งานของกลุ่มผู้เขียนเดียวกัน ฝึกโมเดล 1.3B สิบสองรุ่นที่ตัดข้อมูลรายปี 2013–2024 (จากบทคัดย่อ)
  - Kelly, Malamud, Schwab, and Xu (2026) "Scaling point-in-time language models" (Swiss Finance Institute Research Paper 26-37) โมเดล 4B ฝึกด้วย 1 ล้านล้าน token ที่กรองตามเวลา (ตามที่งานนี้เล่า)
  - Levy (2026) "Caution ahead: numerical reasoning and look-ahead bias in AI models" Journal of Accounting Research
- **งานที่เกี่ยวข้องที่พบจาก arXiv ในรอบนี้ (เห็นเฉพาะชื่อหรือบทคัดย่อ ยังไม่ได้อ่าน):**
  - Chun He (2026) "The Information Content of News Embeddings" https://arxiv.org/abs/2611.33458 **ตรงกับการ์ด embedding มากที่สุด** บทคัดย่อบอกว่าความได้เปรียบของ embedding จาก Llama-2 เหนือ RoBERTa กระจุกอยู่ที่ส่วน firm identity และส่วนนี้ *"largely disappears by its pretraining cutoff"* และ *"pretraining memory, a source of look-ahead bias, can account for this pattern"*
  - Alessio Brini (2026) "Point-in-Time Encoders for Earnings Calls" https://arxiv.org/abs/2611.14325 (encoder ที่ไม่รั่ว เห็นแค่ชื่อ)
  - Engelberg, He, Lv, Manela, Mullins, Vulicevic, Wu (2026) "Lookahead Bias in Large Language Models: Measurement and Mitigation" https://arxiv.org/abs/2612.05165 (สำรวจ entity neutering กับโมเดลตามลำดับเวลา)
  - Merchant and Levy (2025) "A Fast and Effective Solution to the Problem of Look-ahead Bias in LLMs" https://arxiv.org/abs/2512.06607 (ปรับ logits ตอน inference ให้ลืมข้อมูล)
  - Chen, Chen, Chen, Huang, Zhang (2026) "Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models" https://arxiv.org/abs/2609.20554 (foundation model ของอนุกรมเวลา พบว่ารุ่นที่เห็นอนาคตไม่ได้แม่นขึ้นเสมอ)
  - Eliseev and Seleznev (2026) "Fake Date Tests" https://arxiv.org/abs/2601.07992 (macro)
  - Benhenda (2026) "Look-Ahead-Bench" https://arxiv.org/abs/2601.13770 และ Wu and Yang (2026) survey https://arxiv.org/abs/2612.13003
- **ต่อยอดไปแล้ว (OpenAlex cited-by ณ วันที่ทำการ์ด):** ส่วนใหญ่เป็นงานทบทวนหรืองานที่อ้างถึงโดยตรง เช่น Graham, Harvey, and Jha (2026) "CFOs Meet LLMs" ยังไม่พบงานที่นำการทดสอบ LAP ไปใช้กับ embedding
- **เทียบกับการ์ดในชุดนี้:** การ์ด [Huang et al.](2026-huang-llm-semantic-networks.md) อ้าง Lopez-Lira et al. (2025) เรื่อง memorization และใช้การปิดชื่อ ส่วนงานนี้เสนอวิธีตรวจว่าการปิดชื่อได้ผลหรือไม่

## แปลงเป็นการเทรดได้ไหม
งานนี้ **ไม่ใช่สัญญาณเทรด** แต่เป็น **ตัวกรองไม่ให้เชื่อ backtest** ใช้ตรวจว่าผลที่ได้จาก LLM ในช่วงก่อน cutoff มีส่วนไหนมาจากความจำ ข้อเสนอของผู้เขียนเมื่อพบ β3 > 0 คือ *"backtests should be restricted to data after the model's training cutoff; prompt-level mitigation such as masking identifiers or instructing the model to ignore future information need not remove the contamination, and its effectiveness should be assessed by rerunning the test"* (Appendix C)

ผลพลอยได้ที่ใช้เป็นตัวกรองรายตัวอย่างได้: ตัดหรือลดน้ำหนักคู่บริษัท-ช่วงเวลาที่ LAP สูงออกจาก backtest แล้วดูว่าผลยังเหลือเท่าไร งานไม่ได้ทำการทดลองนี้ แต่ข้อมูลที่ต้องใช้คือ LAP ชุดเดียวกัน

### ใช้ตรวจการ์ดอื่น
ข้อสำคัญก่อน: การทดสอบในงานออกแบบมาสำหรับ **คำทำนายที่ LLM สร้างเป็นป้าย** และต้องอ่าน logprobs ของโมเดลตัวเดียวกับที่ทำนาย การ์ดสามใบในสี่ใบใช้ **embedding** ซึ่งไม่มีคำตอบให้อ่านความน่าจะเป็น การปรับใช้ด้านล่างจึงเป็น **การดัดแปลงที่การ์ดนี้เสนอ ไม่ได้อยู่ในงาน** ส่วนที่ยกมาจากงานโดยตรงคือโครงของห้าขั้นใน Appendix C ซึ่งผู้เขียนบอกว่า entity อาจเป็น *"firms, industries, countries, or assets"*

แนวทางร่วมสำหรับการ์ด embedding:
- **คำทำนาย μ̂:** ความคล้ายของคู่ (i, j) จาก 10-K ปี y−1
- **ผลจริง Y:** การเคลื่อนไหวร่วมของคู่ในปี y เช่น correlation ของผลตอบแทน หรือกำไรของ spread
- **LAP ระดับคู่-ปี:** ถามโมเดลกำเนิดข้อความด้วยชื่อ ticker และปีเท่านั้น เช่น "In {y}, did the daily stock returns of {A} ({tickA}) and {B} ({tickB}) move more closely together than in {y−1}? ... up, down, or unknown" หรือใช้ LAP รายบริษัทสองตัวแล้วเอาค่าต่ำกว่าเป็นของคู่
- **Detection:** Y_ij,y = β1·sim_ij + β2·LAP_ij,y + β3·(sim × LAP) + year FE ถ้า β3 > 0 แปลว่าความคล้ายทำนายการเคลื่อนไหวร่วมได้ดีกว่าในคู่ที่โมเดลจำผลได้
- **Placebo:** ทำซ้ำกับปีที่อยู่หลัง cutoff ของโมเดล ซึ่งสำหรับ encoder ขนาดเล็กเป็นการทดสอบที่ทำได้ง่ายที่สุดและไม่ต้องใช้ logprobs

**1. [Vamvourellis et al. (2023)](2023-vamvourellis-company-similarity-llm.md) — SBERT, ada-002, PaLM-gecko, 10-K ปี 2022 เทียบผลตอบแทน 2019–2022**
- โมเดลที่ใช้ทำ embedding ไม่มีโหมดตอบคำถาม จึงวัด LAP ของตัวมันเองไม่ได้ ถ้าจะใช้ recall query ต้องใช้โมเดลกำเนิดข้อความที่ cutoff ใกล้กันเป็นตัวแทน ซึ่งเป็นสมมติฐานที่อ่อนกว่างานนี้
- ขั้นที่ทำได้ทันที: ใช้ 10-K ปี y−1 ทำนายปี y แล้วเทียบผลของปีที่อยู่ก่อนกับหลัง cutoff ของโมเดล (all-mpnet-base-v2 และ ada-002 ถูกฝึกก่อนปลายปี 2022 จากความจำ ยังไม่ได้ตรวจ) เช่น 10-K ปี 2023 กับผลตอบแทนปี 2024–2025 ถ้า correlation ของคู่เพื่อนบ้านลดลงมากหลัง cutoff เมื่อเทียบกับคู่ใน GICS เดียวกัน เป็นสัญญาณของการปนเปื้อน
- ข้อมูลฟรีทั้งหมด (10-K จาก EDGAR, SBERT รันบนเครื่อง)

**2. [Molinari et al. (2024)](2024-molinari-sae-company-similarity.md) — Llama 3.1 8B + SAE, 1996–2020, pairs trading 2014–2020**
- เป็นกรณีที่ใกล้งานนี้ที่สุด เพราะโมเดลที่สร้าง feature (Llama 3.1 8B) ตอบ recall query ได้เอง จึงอ่าน LAP จาก **โมเดลตัวเดียวกัน** ได้ (ใช้รุ่น Instruct ถามจะง่ายกว่า แต่ต้องบันทึกว่าไม่ใช่ checkpoint เดียวกับที่สร้าง feature)
- ขั้นตอน: (1) สำหรับแต่ละคู่ในกลุ่มที่ใช้เทรดและแต่ละปี 2014–2020 ถาม recall query ระดับคู่หรือระดับบริษัท ได้ LAP (2) ถดถอยกำไรของ spread รายคู่-ปี หรือ correlation ภายในคู่ ด้วยตัวแปรว่าคู่นั้นมาจากกลุ่ม SAE (เทียบกับ SIC) คูณ LAP (3) placebo: ทำซ้ำในปี 2024–2025 ซึ่งอยู่หลัง cutoff ของ Llama 3.1 (ปลายปี 2023 จากความจำ ยังไม่ได้ตรวจ)
- จำนวนคำถามต่ำ: คู่ที่ผ่านเกณฑ์ cointegration มีไม่มาก รันบนเครื่องด้วยโมเดล 8B ได้
- งานไม่ได้ปิดชื่อบริษัทในข้อความ ช่องทางความจำจึงเปิดเต็มที่

**3. [Huang et al. (2026)](2026-huang-llm-semantic-networks.md) — DeepSeek-Chat จัดประเภทเส้น, ปิดชื่อเป็น Firm A/B, backtest 2011–2019**
- ส่วนที่ใช้ LLM สร้างป้าย (competitor, supply chain ฯลฯ) จึงใช้การทดสอบของงานได้ตรงที่สุด ส่วน embedding ในขั้น Retrieve ใช้แนวทางร่วมด้านบน
- ขั้นตอน: (1) μ̂ คือป้ายของเส้น เช่น 1 ถ้าไม่ใช่ competitor (2) Y คือการกลับตัวของ spread ของคู่นั้นในปี y (เช่น กำไรของสัญญาณ z-score ระดับคู่) (3) LAP ระดับคู่-ปี ถามด้วยชื่อจริง เพราะเป้าหมายคือวัดว่าโมเดลจำอะไรได้ แม้ prompt จัดประเภทจะปิดชื่อ (4) ถ้า β3 > 0 แปลว่าการปิดชื่อไม่พอ ตรงกับที่ผู้เขียนเตือนว่าการปิดชื่อ *"need not remove the contamination"* และให้ตรวจด้วยการรันการทดสอบซ้ำ
- ทดสอบเพิ่ม: รันการจัดประเภทสองแบบ (ปิดชื่อกับไม่ปิดชื่อ) แล้วเทียบ β3 ของสองแบบ ถ้าเท่ากัน การปิดชื่อไม่ได้ช่วย
- Placebo: ทำซ้ำกับ 10-K และราคาหลัง cutoff ของรุ่น DeepSeek ที่ใช้ งานไม่ได้บอกรุ่นหรือวันที่เรียก API ซึ่งต้องรู้ก่อน
- ต้องเช็กว่า API ของ DeepSeek ส่ง logprobs กลับมาหรือไม่ (จากความจำว่ามีพารามิเตอร์ logprobs ยังไม่ได้ตรวจ) ถ้าไม่มี ใช้ความถี่ของคำตอบจากการถามซ้ำแทนตามที่ Appendix C เสนอ

**4. [Yılkı (2026)](2026-yilki-supply-chain-text-embeddings.md) — FinBERT บน MD&A, Fama-MacBeth รายเดือน 2011–2025**
- FinBERT เป็น encoder ตอบ recall query ไม่ได้ แต่ช่วงข้อมูลของงานยาวพอที่จะมีทั้งก่อนและหลังข้อมูลฝึกของ BERT-base และ FinBERT (ราว 2018–2019 จากความจำ ยังไม่ได้ตรวจ) จึงทำ placebo แบบแบ่งช่วงได้ทันที: ใส่ตัวแปร net_pc_5 × (ปีหลัง cutoff) ใน Fama-MacBeth หรือรายงานผลแยกสองช่วง ถ้าพลังทำนายหายในช่วงหลัง เป็นสัญญาณของการปนเปื้อน (หรือการเปลี่ยนของตลาด ซึ่งแยกไม่ได้ด้วยวิธีนี้อย่างเดียว)
- จุดที่การทดสอบ LAP **ไม่ครอบคลุม**: กราฟซัพพลายเชนที่ผู้เขียนสร้างด้วยมือจากความรู้ปัจจุบัน และการเลือก pc_5 จากนัยสำคัญทั้งช่วง เป็นการรั่วที่ไม่ได้ผ่าน LLM
- ทางแก้ที่ตรงกว่าคือเปลี่ยน encoder เป็นรุ่นที่ฝึกตามลำดับเวลา (ChronoBERT ของ He et al. ที่ผู้เขียนเสนอเอง) แล้วเทียบผล

## ช่องว่างสำหรับรายย่อย
- **ต้นทุนในการรัน:** ต้องใช้แค่โมเดลที่ให้ logprobs และคำถามสั้นหนึ่งคำถามต่อบริษัท-ช่วงเวลา งานใช้ Llama-3.3-70B ซึ่งต้องใช้ GPU ใหญ่ ส่วนรายย่อยใช้โมเดลเล็กกว่าได้แต่ LAP จะสะท้อนความจำของโมเดลนั้น ไม่ใช่ของโมเดลที่ใช้ทำนาย ข้อจำกัดนี้สำคัญเพราะการทดสอบถือว่า LAP มาจากโมเดลตัวเดียวกับที่ทำนาย
- **ความละเอียดของเวลา:** งานถามรายวัน (หัวข่าว) และรายไตรมาส (capex) สำหรับกลยุทธ์ความสัมพันธ์ที่ปรับปีละครั้งจาก 10-K คำถามรายคู่-ปีพอ และจำนวนคำถามอยู่ในหลักหมื่น ไม่ใช่ล้าน
- **ข้อมูล:** งานใช้ CRSP, Compustat, Bloomberg และ StreetEvents ที่ต้องซื้อ แต่ตัวการทดสอบไม่ต้องใช้ข้อมูลเหล่านี้ ใช้ราคาฟรีและ 10-K จาก EDGAR แทนได้
- **ใช้ได้ทันทีกับ engine เดิม:** ถ้าใช้ LLM ช่วยเลือกคู่ ให้รัน recall query กับคู่ที่เลือก แล้วตรวจว่ากำไรใน backtest กระจุกอยู่ในคู่ที่ LAP สูงหรือไม่ ถ้าใช่ ผลก่อน cutoff ไม่ควรใช้ตัดสินใจ
- **สิ่งที่งานไม่ได้ทำและยังเปิดอยู่:** การทดสอบกับ embedding และงานความสัมพันธ์ระหว่างหุ้น, การวัดว่าการปนเปื้อนเปลี่ยน Sharpe ของพอร์ตเท่าไร, การเทียบหลายโมเดล, และการทดสอบโดยตรงว่าการปิดชื่อบริษัทลด β3 ได้หรือไม่
