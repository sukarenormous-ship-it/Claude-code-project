# Lazy Prices

- **ผู้เขียน:** Lauren Cohen (Harvard Business School และ NBER), Christopher Malloy (Harvard Business School และ NBER), Quoc Nguyen (DePaul University) ตามฉบับร่างที่อ่าน
- **ปีและที่เผยแพร่:** The Journal of Finance เล่ม 75 ฉบับที่ 3 (มิถุนายน 2020) หน้า 1371–1415 · DOI 10.1111/jofi.12885 · OpenAlex W4252402383 (ออนไลน์ 22 ก.พ. 2020) · ฉบับ working paper: NBER Working Paper 25084 (กันยายน 2018, DOI 10.3386/w25084, OpenAlex W4237356273) และ SSRN 1658471 (หมายเลข SSRN บ่งว่าเวอร์ชันแรกอยู่ราวปี 2010 จากความจำ ยังไม่ได้ตรวจ)
- **ลิงก์:** https://doi.org/10.1111/jofi.12885 · ฉบับที่อ่าน: ข้อความเต็มของฉบับร่าง "This Draft: March 7, 2019" จากคลัง Harvard DASH (https://dash.harvard.edu/entities/publication/576a041c-19c4-47d8-b28d-2a5ef079f54f) ซึ่งคลังเก็บเป็นไฟล์ข้อความที่ถอดจาก PDF มีเลขหน้า "Lazy Prices — Page N" กำกับ
- **ประเภท:** เปเปอร์วิชาการ
- **ตอบคำถามใน watchlist:** Q2 (ราคาตามข้อมูลพื้นฐานช้าเพราะนักลงทุนไม่ใส่ใจ), Q3 (สัญญาณรายเดือน turnover ต่ำ) และ Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, บทนำ (หน้า 1–8), Section I (หน้า 8–11), Section II (หน้า 11–15), Section III.A (หน้า 16–18), Section IV.B–C (หน้า 21–23), IV.G (หน้า 27–28) และ Section V (หน้า 28–29) ของฉบับร่างมีนาคม 2019 **ไม่ใช่ฉบับวารสาร** ตารางและรูปไม่อยู่ในข้อความที่ได้ จึงไม่ได้ตรวจตัวเลขในตารางเลย ฉบับวารสาร (Wiley) และ PDF ใน DASH เข้าไม่ได้ (DASH ตอบด้วยหน้า Human Verification) NBER อยู่ในสถานะ maintenance
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
วัดว่า 10-K และ 10-Q ของบริษัทปีนี้ต่างจากปีก่อนแค่ไหน แล้วพบว่าบริษัทที่เปลี่ยนข้อความมาก ("changers") มีผลตอบแทนในอนาคตต่ำ และตลาดไม่ตอบสนองในวันที่เอกสารออก:

- *"Using the complete history of regular quarterly and annual filings by U.S. corporations from 1995-2014, we show that when firms make an active change in their reporting practices, this conveys an important signal about future firm operations."* (บทคัดย่อฉบับร่าง)
- *"Unlike typical underreaction patterns in asset prices, we find no announcement effect associated with these changes--with returns only accruing when the information is later revealed through news, events, or earnings--suggesting that investors are inattentive to these simple changes across the universe of public firms."* (บทคัดย่อฉบับร่าง)

## ทำที่ไหน
- 10-K, 10-K405, 10-KSB และ 10-Q ทั้งหมดจาก EDGAR ปี 1995–2014 (Section II หน้า 11) ผลตอบแทนรายเดือนจาก CRSP ข้อมูลบัญชีจาก Compustat ข้อมูลนักวิเคราะห์จาก I/B/E/S และหมวดคำจาก Master Dictionary ของ [Loughran & McDonald (2011)](2011-loughran-liability-dictionary.md) (หน้า 12)
- 10-K เฉลี่ย 44,430 คำ 10-Q เฉลี่ย 15,724 (หน้า 14) และ 10-K ปัจจุบันยาวราว 6 เท่าของปี 1995 จำนวนการเปลี่ยนแปลงเพิ่มกว่า 12 เท่า (หน้า 2)
- ใช้ข้อมูล log การดาวน์โหลดจาก SEC ที่ได้จากคำขอ FOIA เพื่อวัดความใส่ใจ (หน้า 7) เชิงอรรถ 7 บอกว่าข้อมูลนี้เปิดสาธารณะแล้ว
- EDGAR และ log ของ SEC ฟรี CRSP, Compustat, I/B/E/S ต้องซื้อ

## ทำอย่างไร
1. **ทำความสะอาด:** เก็บเฉพาะข้อความ ตัดตารางที่มีตัวเลขเกิน 15%, HTML, XBRL, exhibits และไฟล์ binary (หน้า 11) ตามแนวของ Loughran & McDonald
2. **เทียบกับเอกสารฉบับเดียวกันของปีก่อน:** 10-K เทียบ 10-K ปีก่อน 10-Q เทียบ 10-Q ไตรมาสเดียวกันปีก่อน เพราะฤดูกาล (หน้า 14 และเชิงอรรถ 18 หน้า 16)
3. **ตัววัดความคล้ายสี่แบบ** (หน้า 12–14): *"i.) cosine similarity, ii.) Jaccard similarity, iii.) minimum edit distance, and iv.) simple similarity."*
   - cosine ของ term frequency vector: *"The first measure is called the cosine similarity, which has also been used in the finance literature by Hanley and Hoberg (2010)."* (หน้า 12) ตัวอย่างของผู้เขียน: "We expect demand to increase." กับ "We expect worldwide demand to increase." ได้ cosine 0.91 ส่วนกับ "We expect weakness in sales." ได้ 0.40 (หน้า 12–13)
   - Jaccard ใช้แค่ว่ามีคำหรือไม่ (*"the Jaccard measure is binary"* หน้า 13)
   - Sim_Simple นับคำที่เพิ่ม ลบ เปลี่ยน ด้วย "Track Changes" ของ Microsoft Word หรือ diff (หน้า 13–14)
4. **จัดพอร์ต:** แบ่งห้ากลุ่มทุกเดือนตามการกระจายของเดือนก่อน *"Stocks enter the portfolio in the month after the public release of one of their reports"* ถือ 3 เดือน จัดพอร์ตใหม่รายเดือน (หน้า 16) ซื้อกลุ่มเปลี่ยนน้อยสุด (Q5) ขายกลุ่มเปลี่ยนมากสุด (Q1)
5. **แยกตามหมวดของ 10-K:** สร้างตัววัดแยกสำหรับ MD&A, Risk Factors, Legal Proceedings ฯลฯ (Section IV.B–C)

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้เครื่องมือวัดความคล้ายเดียวกับสายหาบริษัทคู่แข่ง แต่หันไปเทียบ **บริษัทเดียวกันข้ามเวลา** แทนการเทียบบริษัทต่างกันในปีเดียวกัน
- ตัววัดไม่ได้อ่านความหมายหรือน้ำเสียงเลย วัดแค่ "เปลี่ยนหรือไม่" ผู้เขียนแยกตัววัดนี้ออกจากตัววัดน้ำเสียงอย่างชัดเจน (เชิงอรรถ 9 หน้า 9)
- ผู้เขียนอธิบายกลไกว่านักลงทุนเทียบตัวเลขกับปีก่อนเสมอ แต่ไม่ทำแบบเดียวกันกับข้อความ: *"investors do not appear to be doing the same comparison of this year’s text to last year’s."* (หน้า 7)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-088](../../ideas.md#i-088) การเปลี่ยนที่ bag of words มองไม่เห็น: ประโยคที่คำเกือบเหมือนเดิมแต่ความหมายเปลี่ยน ใน 10-K ปีต่อปี · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-089](../../ideas.md#i-089) ความเสี่ยงที่ขยับขึ้นอันดับ: ลำดับของหัวข้อใน Risk Factors ที่ตัววัดแบบนับคำมองไม่เห็น · ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-095](../../ideas.md#i-095) ประโยคที่ถูกแทรกแบบไม่เข้ากับเรื่อง: ใช้ Next Sentence Prediction หาประโยคที่ทนายเติมเข้ามาใน MD&A · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-107](../../ideas.md#i-107) ความเร็วที่บริษัทแยกตัวจากคู่แข่ง: ตัวเลขที่ Hoberg & Phillips ใช้ตอบคำถามเศรษฐศาสตร์ แต่ยังไม่ได้เทียบกับราคา · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา, กลับทิศ · สถานะ: เปิด
- [I-109](../../ideas.md#i-109) ตลาดไทย: น้ำเสียงของคำอธิบายและการวิเคราะห์ของฝ่ายจัดการรายไตรมาส ใช้แทน earnings surprise ของหุ้นที่ไม่มีนักวิเคราะห์ · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-112](../../ideas.md#i-112) Lazy Prices ของ 56-1 One Report: บริษัทไทยที่เปลี่ยนข้อความมาก โดยเฉพาะที่ไม่มีฉบับภาษาอังกฤษ ผลตอบแทนต่ำในเดือนต่อๆ มา · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-113](../../ideas.md#i-113) Lazy Prices ของ crypto: การแก้ docs ส่วน tokenomics บน GitHub แบบเงียบๆ ทำนายผลตอบแทนติดลบในหลายสัปดาห์ถัดไป · สลับตลาด, กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-114](../../ideas.md#i-114) สลับตัวจุดชนวนของ Lazy Prices: ถือหุ้นที่เปลี่ยนข้อความมากเฉพาะช่วง 2–15 วันรอบวันประกาศงบครั้งถัดไป · สลับตัวจุดชนวน, เปลี่ยนกรอบเวลา, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-115](../../ideas.md#i-115) ใครอ่านแล้ว: log การดาวน์โหลดของ SEC บอกว่าบริษัทที่เปลี่ยนข้อความตัวไหนจะปรับราคาเร็ว ตัวไหนจะปรับช้า · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-116](../../ideas.md#i-116) วันที่ข่าวร้ายของ changer ถูกเปิดเผย: หุ้นที่กองทุนถือร่วมโดนขายตามแล้วกลับ ส่วนคู่แข่งที่ข้อความคล้ายลงแล้วไม่กลับ · รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขทั้งหมดผู้เขียนรายงาน และมาจากข้อความ ไม่ได้ตรวจกับตาราง:
- **ทั้งเอกสาร:** *"a portfolio that goes long “non-changers” and short “changers” earns a statistically significant 34-58 basis points per month — up to 7% per year (t=3.59) - in value-weighted abnormal returns over the following year."* (บทนำ หน้า 4) Section III.A รายงาน equal-weight 18–45 bp ต่อเดือน และ value-weight สูงสุด 58 bp (t=3.59) (หน้า 17) Conclusion เขียนว่า 30–50 bp ต่อเดือน (หน้า 29) ผลไม่กลับทางถึง 18 เดือน (หน้า 4)
- **ตัวเลข 188 bp ในบทคัดย่อเป็นของหมวด Risk Factors เท่านั้น ไม่ใช่ทั้งเอกสาร:** *"Changes concentrated in the Risk Factors section, for example, yield L/S portfolio return alphas (Non-Changers minus Changers) of up to 188 basis points per month (t=2.76) in Panel A of Table VII, or over 22% in risk-adjusted abnormal returns per year."* (Section IV.C หน้า 22) และผู้เขียนเตือนเองในย่อหน้าเดียวกันว่าผลรายหมวดเป็น *"suggestive but not definitive evidence"* เพราะไม่สม่ำเสมอข้าม Panel
- **ทิศของการเปลี่ยน:** 86% ของการเปลี่ยนเป็นทางลบตามการจัดน้ำเสียง ส่วน 14% ที่เป็นบวกทำนายผลตอบแทนบวก (หน้า 6)
- **ไม่มีผลวันประกาศ:** *"we find an economically and statistically zero announcement day return"* (หน้า 5)
- **ต้นทุน:** ผู้เขียนอ้างว่าผล *"does not appear to be a function of transaction costs or limits to arbitrage"* เพราะ turnover ต่ำ ผลอยู่ใน value-weight และหุ้นฝั่งขายเฉลี่ยใหญ่กว่า ($3.5B เทียบ $2.5B) และค่ายืมหุ้นต่ำ (หน้า 6) **ยังไม่ได้ตรวจเรื่องต้นทุนจริง** เพราะข้อความไม่ได้รายงานผลหลังหักต้นทุน
- **ยังไม่ได้ตรวจเรื่อง look-ahead:** การเข้าพอร์ตเดือนถัดจากวันเผยแพร่ (หน้า 16) ดูไม่ใช้ข้อมูลอนาคต แต่ยังไม่ได้ตรวจว่าการตัดหมวด (regular expression ที่ผู้เขียน "repeat that process many times" หน้า 14) และ winsorize ที่ 1/99 percentile ทั้งตัวอย่าง (หน้า 15) ใช้ข้อมูลทั้งช่วงหรือไม่
- ฉบับร่างกับบทคัดย่อฉบับวารสารต่างกัน: ฉบับวารสาร (OpenAlex) ไม่ระบุปี 1995–2014 และเขียน *"earns up to 188 basis points per month in alpha (over 22% per year)"* โดยไม่บอกว่าเป็นหมวด Risk Factors ต้องตรวจฉบับวารสารก่อนอ้างตัวเลข

## สายที่มา
- **ต่อยอดจาก (ตรวจในข้อความแล้ว):** Brown & Tucker (2011) ที่ศึกษาการเปลี่ยน MD&A ปีต่อปี (ผู้เขียนเรียกว่า *"closest to our paper"* หน้า 10), Hanley & Hoberg (2010) สำหรับ cosine ในการเงิน (หน้า 12), [Loughran & McDonald (2011)](2011-loughran-liability-dictionary.md) สำหรับการทำความสะอาด 10-K และรายการคำ (หน้า 9, 11, 12, 15, 28)
- **ไม่ได้อ้าง** [Hoberg & Phillips (2016)](2016-hoberg-tnic.md) หรือ [RFS 2010](2010-hoberg-mergers-text.md) (ค้นข้อความแล้วพบชื่อ Hoberg เฉพาะ Hanley & Hoberg และรายชื่อ discussant) และไม่ได้อ้าง Salton
- ตาม metadata ของ OpenAlex ฉบับวารสารอ้าง Loughran & McDonald (2011) ตรงกับที่เห็นในฉบับร่าง
- ผู้ต่อยอด: ผลค้นของ OpenAlex มี "Replication Package for “Semantic similarity of textual edits and the Lazy Prices effect”" (Kovalchuk 2026, OSF) ซึ่งชื่อบ่งว่าเปลี่ยนจากการนับคำเป็นความคล้ายทางความหมาย ยังไม่ได้อ่าน

## แปลงเป็นการเทรดได้ไหม
- เป็น **สัญญาณทิศทางรายบริษัท** (long ไม่เปลี่ยน short เปลี่ยน) ไม่ใช่ตัวหาความสัมพันธ์ระหว่างบริษัท กลไกที่ผู้เขียนอ้างคือข้อมูลถูกซ่อนในเอกสารที่ยาวขึ้นและนักลงทุนไม่เทียบกับปีก่อน ราคาจึงปรับเมื่อข่าวหรือกำไรเปิดเผยภายหลัง (หน้า 1–2, 4–5)
- ผู้เขียนพบว่าเมื่อนักลงทุนดาวน์โหลด 10-K ปีนี้และปีก่อนคู่กันมากขึ้น ผลทำนายอ่อนลง (หน้า 7–8) ซึ่งเป็นหลักฐานของกลไก และเป็นสัญญาณเตือนว่าผลอาจหายเมื่อเครื่องมือเทียบเอกสารแพร่หลาย (ข้อสังเกตของผู้ช่วย)

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลฟรีทั้งหมดในส่วนข้อความ:** EDGAR และ 10-K ที่ทำความสะอาดแล้วของ Loughran-McDonald (หน้า 28 บอกว่าใช้ชุดนี้แล้วผลยิ่งแรง) ตัววัดทั้งสี่คำนวณได้ด้วย Python พื้นฐาน
- **ความถี่ต่ำ:** เข้าพอร์ตหลังเอกสารออกและถือ 3 เดือน (หน้า 16) เข้ากับค่าธรรมเนียมรายย่อยมากกว่าสัญญาณรายวัน
- **สิ่งที่ผู้เขียนไม่ได้ทำ:** ทุกตัววัดเป็นการนับคำหรือการแก้ไข ไม่มีตัวไหนใช้ embedding ทางความหมาย คำถามว่า "เปลี่ยนคำแต่ความหมายเดิม" กับ "เปลี่ยนความหมาย" ให้ผลต่างกันหรือไม่ เป็นจุดเชื่อมกับเครื่องอ่านรุ่น [SBERT](2019-reimers-sbert.md)
- **ข้อจำกัดของรายย่อย:** ฝั่ง short ต้องยืมหุ้นได้ ผู้เขียนบอกว่าค่ายืมต่ำในตัวอย่างของตน แต่ยังไม่ได้ตรวจกับโบรกเกอร์ที่รายย่อยใช้
