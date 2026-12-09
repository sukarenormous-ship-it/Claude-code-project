# Stock Embeddings: Learning Distributed Representations for Financial Assets

- **ผู้เขียน:** Rian Dolphin, Barry Smyth, Ruihai Dong (School of Computer Science, University College Dublin)
- **ปีและที่เผยแพร่:** กุมภาพันธ์ 2022 · arXiv 2202.08968 (v1, หมวด q-fin.ST)
- **ลิงก์:** https://arxiv.org/abs/2202.08968 · โค้ดและข้อมูล: https://github.com/rian-dolphin/stock-embeddings (ตามเชิงอรรถที่ 1 ของงาน ยังไม่ได้เปิดดู repo)
- **ประเภท:** งานจากสาขาอื่น (วิทยาการคอมพิวเตอร์ ยืมแนวคิด Word2Vec จาก NLP)
- **ตอบคำถามใน watchlist:** Q1 (ในฐานะวิธีที่ยกไปใช้กับข้อมูลนอกราคาได้), Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (Section I–VI, Table I–V, รายการอ้างอิง) งานยาวราวห้าหน้าและข้อความที่ดึงออกมาไม่มีเลขหน้า การ์ดนี้จึงอ้างเป็นหัวข้อและตาราง
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
เสนอวิธีเรียน embedding ของหุ้นแบบ Word2Vec โดยถือว่าหุ้นที่ขยับใกล้กันในวันเดียวกันคือ "คำที่อยู่ในบริบทเดียวกัน" แล้วทดสอบว่า embedding ที่ได้ใช้จัดหุ้นเข้า sector และเลือกหุ้นป้องกันความเสี่ยงได้ดีกว่า correlation หรือไม่ ผู้เขียนรายงานว่าจัด sector ได้ถูก 60% จาก 11 กลุ่ม และพอร์ตสองตัวที่เลือกคู่ป้องกันจาก embedding มีความผันผวนต่ำกว่าการเลือกด้วย Pearson correlation อย่างมีนัยสำคัญ งานนี้ **ไม่ได้เสนอกลยุทธ์เทรดหรือทดสอบผลตอบแทน**

**ความสัมพันธ์ในงานนี้มาจากข้อมูลราคาล้วน** ผู้เขียนเขียนไว้เองว่า *"we propose a novel methodology for generating stock embeddings using only historical returns data"* (Section II) และ *"does not draw on pretrained word embeddings or any form of textual data"* (Section II)

## ทำที่ไหน
ราคารายวันของหุ้นสหรัฐฯ 611 ตัว ช่วง 2000–2018 จาก *"a publicly available dataset of daily pricing data"* พร้อมป้าย sector 11 กลุ่มและ industry (Section IV-A) ผู้เขียนแจ้งว่าข้อมูลและโค้ดอยู่บน GitHub (เชิงอรรถที่ 1) จึงเป็นข้อมูลฟรี งานไม่ได้บอกว่าเลือกหุ้น 611 ตัวนี้อย่างไร

## ทำอย่างไร
หลักคิดมาจาก distributional hypothesis ในภาษาศาสตร์ *"a word is characterized by the company it keeps"* และงานด้านการเงินที่พบว่าบริษัทใน sector เดียวกันมีราคาขยับคล้ายกัน (Section III อ้าง Gopikrishnan et al.)

1. **สร้างชุดเป้าหมาย:บริบท** (Section III-A, Fig. 1) ทุกวันและทุกหุ้น เลือกหุ้น C ตัวที่ผลตอบแทนวันนั้นใกล้กับหุ้นเป้าหมายที่สุด (วัดด้วย |r_i − r_j|) เป็นบริบท ได้ชุดข้อมูลขนาด จำนวนหุ้น × จำนวนวัน
2. **โมเดล** (Section III-B, Fig. 2) แบบ CBOW: เอา embedding ของหุ้นบริบทมาเฉลี่ย แล้วใช้ softmax ทายว่าหุ้นเป้าหมายคือตัวไหน embedding คือแถวของเมทริกซ์น้ำหนัก
3. **ลด noise สองวิธี** (Section III-C):
   - ถ่วงน้ำหนักหุ้นบริบทตามความถี่ที่มันอยู่ในบริบทของหุ้นเป้าหมายตลอดชุดฝึก (สมการ 4–5)
   - ตัดวันที่ผลตอบแทนของหุ้นเป้าหมายอยู่ใน interquartile range ของวันนั้นทิ้ง เก็บไว้เฉพาะวันที่หุ้นขยับต่างจากตลาดชัด
4. **ค่าที่ใช้** context size 3 และ embedding 20 มิติ ใช้ลดนอยส์ทั้งสองวิธี (Section V)

การประเมิน:
- **จัด sector** ใช้ embedding เป็น input ของ support vector classifier, 5-fold cross validation, SMOTE แก้ class imbalance (Section V-A3)
- **ป้องกันความเสี่ยง** สำหรับหุ้นแต่ละตัว เลือกหุ้นที่ "ไม่คล้าย" ที่สุดเป็นคู่ป้องกัน ถือเท่ากัน แล้ววัดความผันผวนจริง ฝึก embedding ด้วย 70% แรกของข้อมูล (ราว 2000–2013) และวัดผลใน 30% หลัง (ราว 2013–2018) (Section V-B, Algorithm 1)

## ต่างจากวิธีทั่วไปตรงไหน
- ยืม Word2Vec จาก NLP มาใช้กับผลตอบแทนโดยตรง แทนการใช้ embedding ของข้อความเกี่ยวกับบริษัท
- นิยาม "บริบท" ด้วยความใกล้ของผลตอบแทน **รายวันทีละวัน** ไม่ใช่ correlation ทั้งช่วง และตัดวันที่ไม่มีอะไรเกิดขึ้นทิ้ง
- ใช้ embedding หาเพื่อนบ้าน ทำ analogy แบบ "king − man + woman" กับหุ้น (Table II) และหาหุ้นที่ป้าย sector ไม่ตรงแต่ธุรกิจคล้ายกัน (Table III)
- ในแง่วัตถุดิบ งานนี้ไม่ได้ต่างจากการจับคู่ด้วยราคา ความต่างอยู่ที่วิธีสรุปความสัมพันธ์

## ผลและข้อจำกัด
ตัวเลขที่ผู้เขียนรายงานเอง:
- **จัด sector (Table IV):** accuracy 54% เมื่อไม่ลดนอยส์ และ 60% เมื่อใช้ทั้งสองวิธี (precision 0.62, recall 0.60, F1 0.60) จาก 11 กลุ่ม ผู้เขียนเขียนว่าบาง sector ที่มีหุ้นมากได้ F1 > 0.9 แต่ sector เล็กได้ต่ำ (Section V-A3) ไม่มีตัวเทียบอย่างการจัด sector ด้วย correlation
- **ป้องกันความเสี่ยง (Table V):** ความผันผวนเฉลี่ยของพอร์ตสองตัว Pearson 23.8%, Spearman 24.0%, geometric similarity 23.9%, embedding 22.9%, embedding + IQR 21.3% (ต่ำสุด) ผู้เขียนรายงานว่า *"Post-hoc Tukey HSD tests indicate that the volatility in all of the embedding based methods is statistically significantly lower than the Pearson baseline at α = 0.01"* (Section V-B) ผู้เขียนรันซ้ำ 100 รอบโดยสุ่มคู่จาก 25 ตัวที่ไม่คล้ายที่สุดแทนการเลือกตัวที่ไม่คล้ายที่สุดตัวเดียว ข้อความไม่ระบุชัดว่าค่าใน Table V มาจากการรันซ้ำนี้หรือจากการเลือกตัวเดียว
- **เพื่อนบ้าน (Table I):** เช่น Analog Devices ใกล้กับ Maxim Integrated ที่ cosine similarity 0.93

ข้อจำกัดที่ผู้เขียนเขียนเอง: การทดลองป้องกันความเสี่ยงเป็น *"simplified setting"* ของพอร์ตสองตัว และ *"it is a matter for future work to further evaluate our embeddings approach in these more realistic settings"* (Section V-B) และยังไม่ได้ศึกษาผลของ context size หรือจำนวนมิติ (Section V-B)

สิ่งที่ยังไม่ได้ตรวจ:
- ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคตในการทดลองจัด sector: งานไม่ได้บอกว่า embedding ที่ใช้ใน Section V-A ฝึกจากช่วงไหน ส่วนการทดลองป้องกันความเสี่ยงแบ่งตามเวลาชัดเจน
- ยังไม่ได้ตรวจเรื่อง survivorship: หุ้น 611 ตัวที่มีข้อมูลทั้งช่วง 2000–2018 น่าจะเป็นหุ้นที่อยู่รอดตลอดช่วง งานไม่ได้อธิบายการคัด
- ยังไม่ได้ตรวจเรื่องป้าย sector: งานใช้ป้ายชุดเดียวจากชุดข้อมูล ไม่ได้บอกว่าเป็นป้าย ณ เวลาใด (ชื่อ sector 11 กลุ่มใน footnote 2 ไม่ใช่ชุดของ GICS)
- Table I ระบุหุ้นที่ถามตัวที่สามว่า Chevron แต่ข้อความใน Section IV-B เขียนว่า Exxon Mobil
- คอลัมน์ "Significant" ใน Table V แสดงเป็นเลข 7 และ 3 ในข้อความที่ดึงออกมา น่าจะเป็นเครื่องหมายกากบาทและถูกที่แปลงผิด ยังไม่ได้ตรวจกับ PDF
- ไม่มีการทดสอบผลตอบแทน ต้นทุน หรือการเทรดใดๆ

## สายที่มา
- ต่อยอดจาก: Word2Vec (Mikolov et al., 2013), GloVe (Pennington et al., 2014), Item2vec (Barkan and Koenigstein, 2016), Gopikrishnan et al. (2000) "Identifying business sectors from stock price fluctuations", Chan, Lakonishok, and Swaminathan (2007) "Industry classifications and return comovement" และงานก่อนหน้าของผู้เขียนเอง Dolphin et al. (2021) เรื่องวัดความคล้ายของอนุกรมเวลาการเงิน
- งานที่ใช้ embedding จากข้อความซึ่งผู้เขียนอ้างเป็นตัวเทียบ: Ito et al. (2020) company embeddings จากรายงานประจำปี, Hirano et al. (2018) เลือกหุ้นที่เกี่ยวข้องด้วย text mining, Stock2vec (Wang et al., 2020)
- **ไม่ได้อ้าง** Hoberg–Phillips หรือ Cohen–Frazzini และงานนี้ออกก่อน Gabaix et al. "Asset Embeddings" ([การ์ด](2025-gabaix-asset-embeddings.md)) ซึ่งใช้ Word2Vec แบบเดียวกันแต่เปลี่ยนวัตถุดิบเป็นพอร์ตของนักลงทุน
- ผู้เขียนกลุ่มนี้มีงานต่อยอดเรื่อง stock embeddings อีกหลายชิ้นหลังจากนี้ (จากความจำ ยังไม่ได้ตรวจ ควรไล่ด้วย `fetch_openalex.py cited-by`)

## แปลงเป็นการเทรดได้ไหม
- ใช้เป็น **ตัวหาความสัมพันธ์** ได้ (หุ้นที่ cosine similarity สูง) และเป็นตัวเลือกคู่ป้องกันความเสี่ยงได้ แต่งานไม่ได้ทดสอบ spread หรือกลไกดึงราคากลับใดๆ
- ในรูปที่งานเขียนไว้ คู่ที่ได้คือคู่ที่ราคาขยับคล้ายกัน ซึ่งซ้อนกับการจับคู่ด้วย correlation ที่ผู้ใช้มองว่าแออัด
- ส่วนที่มีค่ากับโจทย์ของผู้ใช้คือ **โครงของวิธี** ไม่ใช่วัตถุดิบ: ขั้นที่ 1 (นิยามบริบท) แยกจากโมเดลชัดเจน จึงเปลี่ยนนิยามบริบทเป็นข้อมูลนอกราคาได้โดยไม่ต้องแก้ส่วนอื่น เช่น หุ้นที่ถูกกองทุนเดียวกันเพิ่มน้ำหนักในไตรมาสเดียวกัน หรือหุ้นที่ถูกพูดถึงใน 10-K ของกันและกัน

## ช่องว่างสำหรับรายย่อย
- **สิ่งที่ผู้เขียนเสนอแต่ยังไม่ได้ทำ** (Section VI): *"if Apple's stock price rises on a certain day, the stock prices of its suppliers will often be affected in the days that follow. Can such lagged embeddings be learned? Are they useful? And if so, how can they be used in practice?"* คือการนิยามบริบทแบบเหลื่อมเวลาเพื่อจับความสัมพันธ์ลูกค้า-ซัพพลายเออร์ ซึ่งตรงกับกลไกของ Cohen–Frazzini นอกจากนี้ยังเสนอขยายไปสินทรัพย์อื่น พอร์ตที่ซับซ้อนขึ้น และสำรวจ context size กับจำนวนมิติ
- **ข้อมูลและโค้ดฟรี:** ราคารายวันหาได้จาก Yahoo Finance และผู้เขียนแจ้งว่าเปิดโค้ดไว้ โมเดลเล็ก (20 มิติ, หุ้นหลักร้อยตัว) ฝึกบนเครื่องส่วนตัวได้
- **การเปลี่ยนวัตถุดิบที่รายย่อยทำได้ฟรี:** สร้างชุดเป้าหมาย:บริบทจาก 13F (หุ้นที่ถูกซื้อเพิ่มพร้อมกันโดยกองทุนเดียวกัน) หรือจากรายชื่อลูกค้ารายใหญ่ใน 10-K แล้วใช้โครงโมเดลเดิม ผลที่ได้จะเป็นรายการคู่จากข้อมูลนอกราคาสำหรับป้อน z-score spread engine
- **ความถี่:** งานไม่ได้เทรด embedding ที่ฝึกจากข้อมูลหลายปีเปลี่ยนช้า หากนำไปใช้เป็นรายการคู่ ปรับรายการไม่บ่อย (เช่น รายไตรมาส) ได้ ซึ่งเข้ากับค่าธรรมเนียมของรายย่อย ส่วนความถี่ของการเทรดจริงจะขึ้นกับ spread engine ที่ใช้
