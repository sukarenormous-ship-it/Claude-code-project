# Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis

- **ผู้เขียน:** Gerard Hoberg, Gordon M. Phillips
- **ปีและที่เผยแพร่:** Review of Financial Studies เล่ม 23 ฉบับที่ 10 (ตุลาคม 2010) หน้า 3773–3811 · DOI 10.1093/rfs/hhq053 · OpenAlex W3021143228 · ฉบับ working paper ก่อนหน้า: NBER Working Paper 14289 (สิงหาคม 2008, DOI 10.3386/w14289, OpenAlex W3123683732) และ SSRN 1181022
- **ลิงก์:** https://doi.org/10.1093/rfs/hhq053 · https://www.nber.org/papers/w14289
- **ประเภท:** เปเปอร์วิชาการ
- **ตอบคำถามใน watchlist:** Q1 (ความสัมพันธ์ระหว่างบริษัทจากข้อความ 10-K ซึ่งไม่ได้มาจากราคา)
- **สถานะการตรวจ:** อ่านบทคัดย่อ (บทคัดย่อฉบับวารสารและฉบับ NBER 2008 จาก OpenAlex) ร่วมกับแหล่งทุติยภูมิจากผู้เขียนเอง คือไฟล์ Readme ของ TNIC-3 ในเว็บ Hoberg-Phillips Data Library ฉบับเต็มเข้าไม่ได้: nber.org ตอบด้วยหน้า maintenance, SSRN ไม่ได้ลอง (คาดว่า 403), ฉบับวารสารต้องสมัครสมาชิก
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
ถามว่าความคล้ายของผลิตภัณฑ์ระหว่างบริษัทมีผลต่อการควบรวมกิจการอย่างไร โดยวัดความคล้ายจากข้อความอธิบายผลิตภัณฑ์ใน 10-K บทคัดย่อฉบับวารสารสรุปผลสามข้อ:

- *"(1) Firms are more likely to enter mergers with firms whose language describing their assets is similar."*
- *"(2) Transactions in competitive product markets with similar acquirer and target firms experience increased stock returns and real longer-term gains in cash flows and higher growth in their product descriptions."*
- *"(3) These gains are higher when the target is less similar to the acquirer's closest rivals, and when firms have the potential for unique products."*

## ทำที่ไหน
บริษัทสหรัฐฯ ที่ยื่น 10-K บทคัดย่อไม่ระบุช่วงเวลาหรือจำนวนบริษัท (ยังไม่ได้ตรวจ) 10-K ฟรีจาก SEC EDGAR ข้อมูลดีลควบรวมน่าจะมาจากฐานข้อมูลที่ต้องซื้อ (จากความจำ ยังไม่ได้ตรวจ)

## ทำอย่างไร
บทคัดย่อบอกเพียง *"Using novel text-based analysis of firm 10-K product descriptions"* ไม่ได้บอกสูตร

จากแหล่งของผู้เขียนเอง (Readme ของ TNIC-3 ซึ่งระบุว่าข้อมูลเกิดจาก "innovations described in" งานนี้และงานปี 2016): ความคล้ายคำนวณจาก word vector ของคำอธิบายผลิตภัณฑ์ด้วย cosine (ดูรายละเอียดใน[การ์ด TNIC](2016-hoberg-tnic.md)) Readme ไม่ได้แยกว่าขั้นไหนมาจากงานไหน

จากความจำ ยังไม่ได้ตรวจ: งานนี้เป็นที่แรกที่ผู้เขียนคำนวณ cosine similarity ของ Item 1 ใน 10-K ระหว่างทุกคู่บริษัท

## ต่างจากวิธีทั่วไปตรงไหน
ใช้ข้อความที่บริษัทเขียนเองแทนรหัสอุตสาหกรรม (SIC, NAICS) เพื่อวัดว่าสองบริษัทขายของคล้ายกันแค่ไหน และวัดได้เป็นค่าต่อเนื่องรายคู่ ไม่ใช่ "อยู่กลุ่มเดียวกันหรือไม่"

## ผลและข้อจำกัด
- ผลทั้งหมดในการ์ดนี้มาจากบทคัดย่อ (ผู้เขียนรายงาน) ไม่มีตัวเลข
- บทคัดย่อฉบับ NBER 2008 ต่างจากฉบับวารสาร: ฉบับ 2008 บอกว่าบริษัทควบรวมมากขึ้น *"when the language describing their assets is similar to all other firms, consistent with their assets being more redeployable"* และ *"Targets earn lower announcement returns when similar alternative target firms exist"* ส่วนฉบับวารสารเปลี่ยนข้อ (1) เป็นความคล้ายระหว่างคู่ควบรวม และไม่มีข้อเรื่องผลตอบแทนของบริษัทเป้าหมาย การตีความจึงเปลี่ยนระหว่างฉบับ
- ยังไม่ได้ตรวจเรื่อง: ช่วงเวลา ขนาดตัวอย่าง วิธีวัดผลตอบแทน และการใช้ข้อความปีเดียวกับเหตุการณ์ (look-ahead)

## สายที่มา
- **ต้นกำเนิดของวิธีหรือไม่:** Readme ของ TNIC-3 เขียนว่า *"This data is the result of a large research project initiated in early 2006 by Gerard Hoberg and Gordon Phillips"* และระบุว่าข้อมูลเกิดจากงานสองชิ้น คืองานนี้ (RFS 2010) และ JPE 2016 ฉบับ working paper ของงานนี้ (2008) ออกก่อนฉบับ working paper ของงาน 2016 (NBER w15991, พฤษภาคม 2010) จึงเป็นงานแรกในสองชิ้นนี้ ส่วนการสร้างเครือข่ายอุตสาหกรรมรายบริษัท (TNIC) เป็นของงาน 2016 ตามบทคัดย่อของงานนั้น
- **ผู้อ้างที่ตรวจแล้ว:** [Hoberg et al. 2026](2026-hoberg-website-competitor-networks.md) อ้าง "Hoberg and Phillips (2010, 2016)" เป็นที่มาของ TNIC (หน้า 5 ของ PDF) และมีงานนี้ในรายการอ้างอิง (หน้า 25)
- ตาม metadata ของ OpenAlex งานนี้อ้าง working paper ของงาน 2016 (ยังไม่ได้เห็นรายการอ้างอิงจริง)
- เกี่ยวข้อง: Hanley & Hoberg (2010) ใช้ cosine กับหนังสือชี้ชวน IPO และเป็นงานที่ [Lazy Prices](2020-cohen-lazy-prices.md) อ้างเป็นที่มาของ cosine ในการเงิน (ไม่มีการ์ด)

## แปลงเป็นการเทรดได้ไหม
งานนี้ศึกษาการควบรวม ไม่ได้เสนอกลยุทธ์ สิ่งที่ยกไปใช้คือ **ตัวหาความสัมพันธ์** (คู่บริษัทที่ขายของคล้ายกัน) ข้อค้นพบข้อ (2) ว่าตลาดให้ผลตอบแทนกับดีลที่คล้ายกันในตลาดแข่งขัน ต้องอ่านฉบับเต็มก่อนว่าเป็นผลตอบแทนช่วงประกาศหรือหลังจากนั้น

## ช่องว่างสำหรับรายย่อย
- ข้อมูลความคล้ายรายคู่ (TNIC) ดาวน์โหลดได้จาก https://hobergphillips.tuck.dartmouth.edu/ (หน้าเว็บมีลิงก์ดาวน์โหลดโดยไม่ต้องสมัคร ตามที่เห็นในหน้า tnic_basedata.html ยังไม่ได้ดาวน์โหลดไฟล์ข้อมูล)
- คำถามที่งานนี้เปิดไว้สำหรับการเทรด: บริษัทที่คล้ายกับเป้าหมายการควบรวมขยับราคาอย่างไรเมื่อดีลประกาศ ซึ่งต้องอ่านฉบับเต็มก่อนว่าผู้เขียนทดสอบไว้แล้วหรือยัง
