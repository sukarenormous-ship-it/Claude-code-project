# The PageRank Citation Ranking: Bringing Order to the Web

- **ผู้เขียน:** Lawrence Page, Sergey Brin, Rajeev Motwani, Terry Winograd (Stanford University) ชื่อผู้เขียนตามระเบียน OpenAlex และการอ้างใน [GraphSAGE](2017-hamilton-graphsage.md) รายการ [25] สำเนาที่อ่านไม่มีชื่อผู้เขียนบนหน้าแรก
- **ปีและที่เผยแพร่:** Technical report ของ Stanford InfoLab (Stanford Digital Library Technologies Project) ระเบียนลงปี 1999 (OpenAlex W1854214752 และ GraphSAGE อ้างว่า "Technical report, Stanford InfoLab, 1999") ตัวเอกสารลงวันที่ January 29, 1998 บนหน้าแรก
- **ลิงก์:** http://ilpubs.stanford.edu:8090/422/ (เข้าไม่ได้จากสภาพแวดล้อมนี้) · สำเนาที่อ่าน: https://www.cis.upenn.edu/~mkearns/teaching/NetworkedLife/pagerank.pdf
- **ประเภท:** งานจากสาขาอื่น (information retrieval, การค้นเว็บ)
- **ตอบคำถามใน watchlist:** Q4 (ต้นทางของแนวคิด "ค่าของโหนดมาจากเพื่อนบ้าน" ที่ GNN ใช้ต่อ) และใช้เป็นเครื่องมือของ Q1 (วัดความสำคัญบนกราฟความสัมพันธ์ที่ไม่ใช่ราคา)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว จากสำเนาบนเว็บรายวิชาของ UPenn (ไฟล์ 17 หน้า ชื่อภายใน prpaperdraft.dvi) ไม่ใช่ไฟล์จาก ilpubs โดยตรง ข้อความที่ดึงจาก PDF เป็นอักขระเสียเพราะฟอนต์ Type 3 จึงอ่านจากภาพหน้ากระดาษทุกหน้า สำเนานี้ไม่มีชื่อผู้เขียนบนหน้าแรก และ Appendix A (หน้า 17) มีแค่ย่อหน้าแนะนำโดยไม่มีภาพผลค้น จึงอาจเป็นฉบับร่าง ยังไม่ได้เทียบกับฉบับ ilpubs ทีละคำ บทคัดย่อตรงกับบทคัดย่อใน OpenAlex เลขหน้าในการ์ดคือเลขที่พิมพ์ท้ายหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** search engine ปี 1997–98 ต้องเรียงผลค้นจากหน้าเว็บ "over 150 million web pages with a doubling life of less than one year" (หัวข้อ 1 หน้า 1) หน้าเว็บมีคุณภาพต่างกันมาก และการนับจำนวนลิงก์ที่ชี้เข้า (backlink count) ถูกปั่นได้ง่าย เพราะ *"With a simple program, huge numbers of pages can be created easily, artificially inflating citation counts."* (หัวข้อ 1.1 หน้า 1)

ผู้เขียนเสนอ PageRank *"a method for rating Web pages objectively and mechanically, effectively measuring the human interest and attention devoted to them"* (บทคัดย่อ) โดยใช้โครงสร้างลิงก์อย่างเดียว *"regardless of their content, based solely on their location in the Web's graph structure"* (หัวข้อ 8 หน้า 15) งานยังบอกด้วยว่าเป้าหมายแรกของ PageRank คือ *"a way to sort backlinks"* ให้เห็นลิงก์ที่ดีที่สุดก่อน (หัวข้อ 7.4 หน้า 15)

## ทำที่ไหน
- กราฟเว็บจากโครงการ Stanford WebBase: เก็บแล้ว 24 ล้านหน้า อ้างถึง URL ไม่ซ้ำกว่า 75 ล้าน (หัวข้อ 3 หน้า 6) ฐานลิงก์ใหญ่สุด 322 ล้านเส้น (หัวข้อ 4 หน้า 7)
- ทดสอบการใช้งานใน search engine ที่ค้นเฉพาะชื่อหน้าจาก 16 ล้านหน้า (หัวข้อ 5.1 หน้า 9) และใน Google
- เทียบกับข้อมูลการเข้าชมจาก NLANR proxy cache 11,817,665 URL (หัวข้อ 7.1 หน้า 13)
- ไม่เกี่ยวกับการเงิน

## ทำอย่างไร
- **สัญชาตญาณ:** *"a page has high rank if the sum of the ranks of its backlinks is high"* (หัวข้อ 2.3 หน้า 3) นิยามนี้ครอบคลุมทั้งหน้าที่มีลิงก์เข้ามาก และหน้าที่มีลิงก์เข้าไม่กี่ลิงก์แต่มาจากหน้าสำคัญ ตัวอย่างของผู้เขียน: ลิงก์เดียวจากหน้า Yahoo ทำให้หน้านั้นควรอยู่สูงกว่าหน้าที่มีลิงก์มากกว่าแต่มาจากที่ไม่มีใครรู้จัก (หัวข้อ 2.2 หน้า 3)
- **สูตรอย่างง่าย** (หัวข้อ 2.4 หน้า 3): `R(u) = c · Σ_{v ∈ B_u} R(v) / N_v` โดย B_u คือหน้าที่ชี้มาหา u และ N_v คือจำนวนลิงก์ที่ออกจาก v
  - ภาษาง่าย: ทุกหน้าแบ่งคะแนนของตัวเองให้หน้าที่ตนลิงก์ไปเท่าๆ กัน คะแนนรอบใหม่ของหน้าหนึ่งคือผลรวมที่ได้รับมาจากเพื่อนบ้านที่ชี้เข้า ทำซ้ำจนคะแนนนิ่ง
  - ข้อสังเกตของผู้ช่วย: นี่คือ "การรวมค่าจากเพื่อนบ้านหนึ่งขั้น" ที่ normalize ด้วยจำนวนลิงก์ออกของผู้ส่ง รูปแบบเดียวกับที่ GCN ใช้ต่อมา ต่างกันตรงที่ PageRank ไม่มี feature ของโหนด ไม่มีป้าย และไม่มีน้ำหนักที่ต้องฝึก
- **รูปเมทริกซ์:** `R = cAR` คือ R เป็น eigenvector หลักของเมทริกซ์ลิงก์ A ซึ่ง *"may be computed by repeatedly applying A to any nondegenerate start vector"* (หน้า 4)
- **ปัญหา rank sink:** วงของหน้าที่ลิงก์หากันเองโดยไม่มีลิงก์ออก จะสะสมคะแนนไว้ไม่ปล่อยออก (หน้า 4 และ Figure 4) ผู้เขียนแก้ด้วย "rank source" E (Definition 1 สมการ 1 หน้า 4): `R'(u) = c · Σ_{v ∈ B_u} R'(v)/N_v + c · E(u)`
- **Random surfer** (หัวข้อ 2.5 หน้า 5–6): คนที่กดลิงก์สุ่มไปเรื่อยๆ และเป็นระยะ *"gets bored"* แล้วกระโดดไปหน้าสุ่มตามการกระจาย E คะแนน PageRank คือสัดส่วนเวลาในระยะยาวที่คนนั้นอยู่ที่แต่ละหน้า
- **ค่าที่ใช้จริง:** *"We have performed most experiments with an E vector that is uniform over all web pages with ||E||₁ = 0.15."* (หัวข้อ 6 หน้า 11)
- **Dangling links** (หน้าที่ไม่มีลิงก์ออก): ตัดออกระหว่างคำนวณ แล้วใส่กลับหลังคำนวณเสร็จ (หัวข้อ 2.7 หน้า 6)
- **Personalized PageRank** (หัวข้อ 6 หน้า 11–12): ให้ E รวมอยู่ที่หน้าเดียว เช่น หน้าแรกของ Netscape หรือหน้าของ John McCarthy ได้อันดับ "จากมุมมอง" ของจุดนั้น หน้าที่ใกล้จุดตั้งต้นได้คะแนนสูงขึ้น (Table 2 หน้า 12)

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ข้อมูล "นอกตัวหน้า" แทนเนื้อหาในหน้า: *"it uses information which is external to the Web pages themselves - their backlinks, which provide a kind of peer review"* (หัวข้อ 8 หน้า 15)
- ความสำคัญเป็นนิยามแบบวนกลับ ลิงก์จากหน้าสำคัญมีค่ามากกว่าลิงก์จากหน้าทั่วไป ต่างจากการนับลิงก์ดิบ ซึ่งผู้เขียนบอกว่า *"does not correspond to our common sense notion of importance"* (หัวข้อ 2.2 หน้า 3)
- ยืมแนวคิดการวิเคราะห์การอ้างอิงทางวิชาการมาใช้กับเว็บ แต่ชี้ว่าเว็บต่างจากเปเปอร์เพราะไม่มีการกลั่นกรองและมีแรงจูงใจทางการค้า (หัวข้อ 1.1 หน้า 1)

## ผลและข้อจำกัด
- **การลู่เข้า:** ฐาน 322 ล้านลิงก์ลู่เข้าในราว 52 รอบ ข้อมูลครึ่งเดียวใช้ราว 45 รอบ (หัวข้อ 4 หน้า 7 และ Figure 5 หน้า 8) ผู้เขียนอธิบายว่าเว็บมีลักษณะเป็นกราฟแบบ expander ทำให้ random walk ผสมกันเร็ว (หน้า 7–8) รอบหนึ่งใช้ราว 6 นาที ทั้งกระบวนการราว 5 ชั่วโมงบน workstation (หัวข้อ 3.1 หน้า 7)
- **Table 1 (หน้า 10):** 15 หน้าที่ PageRank สูงสุดเดือนกรกฎาคม 1996 เช่น Download Netscape Software 11,589.00 และ http://www.w3.org/ 10,717.70 โดยสเกลให้ค่าเฉลี่ยเป็น 1.0
- **ไม่มีการประเมินกับผู้ใช้:** *"While a comprehensive user study of the benefits of PageRank is beyond the scope of this paper, we have performed some comparative experiments and provide some sample results"* (หัวข้อ 5 หน้า 8) หลักฐานในงานเป็นตัวอย่างคำค้น และการรวม PageRank กับคะแนน IR แบบเดิม *"is known to be a very difficult problem"* (หัวข้อ 5.2 หน้า 10)
- **PageRank ทำนาย backlink:** อ้างผลจากงาน [CGMP98] ว่าบนเว็บของ Stanford *"PageRank is a better predictor of future citation counts than citation counts themselves"* (หัวข้อ 7.2 หน้า 13)
- **ข้อจำกัดที่ผู้เขียนเขียนเอง:**
  - E แบบ uniform ทำให้ *"Some Web pages with many related links receive an overly high ranking"* เช่น หน้า copyright warning, disclaimer และคลัง mailing list (หัวข้อ 6 หน้า 11)
  - ถ้าให้ E เป็นหน้า root ของทุก server จะปั่นได้ด้วยการสร้าง root-level server จำนวนมากชี้ไปเว็บเดียว (หัวข้อ 6.1 หน้า 12)
  - ข้อมูลลิงก์ไม่ครบเพราะเก็บเว็บได้ไม่หมด ตัวอย่าง netscape.yahoo.com ที่คนเข้าเยอะแต่ PageRank ต่ำ ผู้เขียนเชื่อว่าขาด backlink สำคัญในฐานข้อมูล (หัวข้อ 7.1 หน้า 13)
- ข้อสังเกตของผู้ช่วย: กราฟในงานเป็นภาพนิ่ง ณ เวลาที่เก็บ ไม่มีการพูดถึงการคำนวณซ้ำเมื่อกราฟเปลี่ยน
- **ความต่างจากที่เล่ากันทั่วไป:** สูตรที่มี damping factor d = 0.85 ไม่ปรากฏในงานนี้ งานนี้เขียนเป็น c กับ E และใช้ ||E||₁ = 0.15 (หน้า 11) สูตรแบบ d = 0.85 น่าจะมาจาก "The Anatomy of a Large-Scale Hypertextual Web Search Engine" ของ Brin & Page (จากความจำ ยังไม่ได้ตรวจ)

## สายที่มา
- **ต่อยอดจาก** (เห็นในหัวข้อ 2.1 หน้า 2 และรายการอ้างอิงหน้า 15–16): การวิเคราะห์การอ้างอิงทางวิชาการ (Garfield 1995, Goffman 1971) และ Hubs and Authorities ของ Kleinberg ซึ่ง *"based on an eigenvector calculation on the co-citation matrix of the web"* (หน้า 2)
- จากความจำ ยังไม่ได้ตรวจ: แนวคิดคะแนนแบบ eigenvector บนเครือข่ายมีมาก่อนในสังคมวิทยาและ bibliometrics (Katz 1953, Pinski & Narin 1976) งานนี้ไม่ได้อ้างสองงานนี้ (ตรวจรายการอ้างอิงหน้า 15–16 แล้ว)
- **ผู้ที่อ้างหรือยืมแนวคิด (ตรวจในข้อความแล้ว):**
  - [Label Propagation](2002-zhu-label-propagation.md) ไม่ได้อ้าง Page et al. ตรงๆ แต่เขียนว่า *"Inspired by the analysis on the PageRank algorithm [NZJ01], we smooth T by interpolating it with a uniform transition matrix"* (หัวข้อ 4.2 หน้า 8) ซึ่งคือการเติม rank source แบบ uniform ของงานนี้
  - [GraphSAGE](2017-hamilton-graphsage.md) อ้างเป็นรายการ [25] และจัดวิธี node embedding แบบ factorization ว่า *"bear close relationships to ... the PageRank algorithm"* (หัวข้อ 2 หน้า 3)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด สิ่งที่ยกไปได้คือกลไก "คะแนนไหลตามเส้นเชื่อม" (ทั้งหัวข้อนี้เป็นข้อสังเกตของผู้ช่วย ไม่ได้มาจากงาน):
- **ตัววัดความเป็นศูนย์กลาง** บนกราฟที่ไม่ใช่ราคา เช่น กราฟลูกค้า–ซัพพลายเออร์ หรือกราฟการถือร่วมของกองทุน ได้คะแนนว่าบริษัทไหนรับหรือส่งแรงกระแทกให้คนอื่นมาก
- **Personalized PageRank** ที่ตั้ง E ไว้ที่หุ้นตัวเดียว ให้รายการ "เพื่อนบ้านหลายชั้น" ของหุ้นนั้น ใช้เลือกตะกร้าเทียบสำหรับ spread ได้ (สมมติฐาน)
- PageRank ไม่ได้บอกทิศทางราคา จึงเป็นตัวหาความสัมพันธ์หรือตัวกรอง ไม่ใช่สัญญาณเข้าออกเอง

## ช่องว่างสำหรับรายย่อย
- คำนวณถูกมาก กราฟหุ้นหลักพันโหนดคือการคูณเมทริกซ์ไม่กี่สิบรอบ ผู้เขียนทำ 322 ล้านลิงก์บน workstation ปี 1998 (หน้า 7)
- กราฟในตลาดเปลี่ยนตามเวลา (การถือครองรายไตรมาส ซัพพลายเชนรายปี) ต้องคำนวณใหม่ทุกครั้งที่กราฟเปลี่ยน และใช้เฉพาะเส้นที่รู้แล้ว ณ วันนั้น (ข้อสังเกตของผู้ช่วย)
- ข้อจำกัดที่ว่ากลุ่มหน้าที่ลิงก์หากันเองได้คะแนนเกินจริง (หน้า 11) อาจมีภาพเทียบในตลาดคือกลุ่มบริษัทในเครือที่ถือหุ้นไขว้กัน (สมมติฐาน)
- คริปโต: กราฟการโอนระหว่าง wallet เป็นกราฟมีทิศที่เปิดให้ทุกคนดู ใช้หา wallet ศูนย์กลางได้ (สมมติฐาน ยังไม่ได้ตรวจว่ามีงานทำแล้วหรือไม่)
