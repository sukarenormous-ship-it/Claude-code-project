# Learning from Labeled and Unlabeled Data with Label Propagation

- **ผู้เขียน:** Xiaojin Zhu, Zoubin Ghahramani (School of Computer Science, Carnegie Mellon University) ระเบียน OpenAlex สะกดชื่อผู้เขียนคนแรกผิดเป็น "Xiongjie Zhu"
- **ปีและที่เผยแพร่:** June 2002 · Technical Report CMU-CALD-02-107, Carnegie Mellon University (OpenAlex W1630959083)
- **ลิงก์:** http://reports-archive.adm.cs.cmu.edu/anon/cald/CMU-CALD-02-107.pdf
- **ประเภท:** งานจากสาขาอื่น (machine learning, semi-supervised learning)
- **ตอบคำถามใน watchlist:** Q4 (ต้นทางของการ "ส่งป้ายไปตามกราฟ" ที่ GCN ใช้เป็นจุดตั้งต้น) และใช้เป็นเครื่องมือของ Q1
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (หน้า 1–14 ตามเลขที่พิมพ์ รวมรายการอ้างอิง) ข้อความที่ดึงจาก PDF เป็นอักขระเสีย จึงอ่านจากภาพหน้ากระดาษ ยังไม่ได้ดูหน้ารูปท้ายเล่ม (Figure 3–7) นอกจากคำบรรยายในเนื้อหา
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** *"Labeled data are essential for supervised learning. However they are often available in small quantities, while unlabeled data may be abundant."* (หัวข้อ 1 หน้า 1) ผู้ที่มีโจทย์นี้คือคนทำ classifier ที่ติดป้ายข้อมูลได้น้อย เช่น ตัวเลขเขียนมือที่มีป้ายแค่ไม่กี่รูป

งานเสนอ label propagation อัลกอริทึมวนซ้ำที่ *"propagate labels through the dataset along high density areas defined by unlabeled data"* (บทคัดย่อ) พิสูจน์ว่าลู่เข้าสู่คำตอบปิด เชื่อมกับวิธีอื่น (Markov random walks, mean field, mincut) และเสนอวิธีตั้งพารามิเตอร์ σ ด้วย minimum spanning tree หรือด้วยการลด entropy

## ทำที่ไหน
- ข้อมูลจำลอง: "3 Bands" (มีป้าย 3 จุด ไม่มีป้าย 178 จุด) และ "Springs" (มีป้าย 2 จุด ไม่มีป้าย 184 จุด) (หัวข้อ 3 หน้า 4) "Bridge", "Ball", "Ball2" (หัวข้อ 4 หน้า 7 และ 10)
- ข้อมูลจริง: ตัวเลขเขียนมือจาก Cedar Buffalo ใช้เลข 1, 2, 3 คลาสละ 1,100 รูป รวม 3,300 รูป ย่อเป็น 16×16 แต่ละรูปเป็น vector 256 มิติ (หน้า 5)
- **ไม่ใช่กราฟการอ้างอิงหรือเครือข่ายที่มีอยู่แล้ว** กราฟในงานนี้ผู้เขียนสร้างเองจากระยะห่างระหว่างจุดข้อมูล

## ทำอย่างไร
- **สร้างกราฟ:** *"We create a fully connected graph where the nodes are all data points, both labeled and unlabeled."* น้ำหนักเส้น `w_ij = exp(−d_ij² / σ²)` จุดยิ่งใกล้ น้ำหนักยิ่งมาก (หัวข้อ 2.1 สมการ 1 หน้า 1)
- **เมทริกซ์การเดิน:** `T_ij = w_ij / Σ_k w_kj` คือความน่าจะเป็นที่จะเดินจาก j ไป i (สมการ 2 หน้า 2) และ Y เป็นเมทริกซ์ (จำนวนจุด × จำนวนคลาส) แต่ละแถวคือการกระจายความน่าจะเป็นของป้ายของจุดนั้น
- **อัลกอริทึมสามขั้น** (หัวข้อ 2.2 หน้า 2):
  1. Propagate `Y ← TY`
  2. Row-normalize Y
  3. Clamp ป้ายของจุดที่มีป้ายกลับเป็นค่าจริง แล้ววนกลับไปขั้น 1 จนลู่เข้า
  - ภาษาง่าย: ทุกจุดรับ "ความเชื่อเรื่องป้าย" จากเพื่อนบ้านทุกตัว (รวมตัวเอง) แบบเฉลี่ยถ่วงด้วยความใกล้ แล้วจุดที่รู้ป้ายแน่นอนถูกรีเซ็ตกลับทุกรอบ จุดเหล่านี้จึงเป็น "แหล่งปล่อยป้าย" ที่ไม่หมด ผู้เขียนเน้นว่า *"Step 3 is critical: we want persistent label sources from labeled data."* (หน้า 2)
- **คำตอบปิด:** `Y_U = (I − T̄_uu)⁻¹ T̄_ul Y_L` (สมการ 12 หน้า 3) ค่าเริ่มต้นไม่มีผลต่อคำตอบ และแก้เป็นระบบสมการเชิงเส้นแบบ sparse ได้
- **ตั้ง σ:** หาเส้นแรกใน minimum spanning tree ที่เชื่อมสองกลุ่มที่มีป้ายต่างกัน ยาว d⁰ แล้วตั้ง σ = d⁰/3 (หัวข้อ 2.4 หน้า 3) หรือเรียน σ (หนึ่งตัวต่อมิติ) ด้วย gradient descent ให้ entropy ของผลลัพธ์ต่ำสุด (หัวข้อ 4 หน้า 7–9)
- **ยืมจาก PageRank:** ผสมเมทริกซ์การเดินกับเมทริกซ์ uniform `T̃ = εU + (1−ε)T` ใช้ ε = 0.0005 *"Inspired by the analysis on the PageRank algorithm [NZJ01]"* (หัวข้อ 4.2 หน้า 8)
- **ปรับสัดส่วนคลาส** (หัวข้อ 2.5 หน้า 4): Class Mass Normalization (สเกลแต่ละคลาสให้สัดส่วนตรงกับที่คาด) และ Label Bidding (บังคับสัดส่วนเป๊ะ ต้องรู้สัดส่วนจริง)

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้จุดที่ไม่มีป้ายเป็น "ทางเดิน" ให้ป้ายไหลผ่าน ต่างจาก kNN ที่ดูแค่จุดที่มีป้าย ใน 3 Bands *"kNN algorithm (k = 1) ignores the band structure within the dataset, while our algorithm takes advantage of it and propagates labels along the bands"* (หน้า 4)
- ไม่มีโมเดลที่ต้องฝึก มีพารามิเตอร์หลักตัวเดียวคือ σ (หรือ σ ต่อมิติ)
- ตีความได้เป็นการประมาณแบบ mean field ของ Markov random field (หัวข้อ 5 หน้า 11–12) และต่างจาก mincut ตรงที่ให้ป้ายแบบนุ่มและรองรับหลายคลาส (หน้า 12)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-121](../../ideas.md#i-121) Label propagation ที่ clamp เหรียญที่ exchange ใหญ่เพิ่งรับเข้า: ส่งป้ายไปตามกราฟผู้ถือเพื่อทายตัวถัดไปที่จะถูกรับ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-122](../../ideas.md#i-122) ส่งป้ายแรงขายบังคับผ่านเหรียญที่ไม่มีป้าย: เหรียญที่ห่างสองขั้นจากเหรียญที่โดน unlock หรือ liquidation ก็ถูกกดแล้วกลับ · สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-123](../../ideas.md#i-123) ป้ายจากผู้ถือกับป้ายจาก CoinGecko ไม่ตรงกัน: เหรียญตามธีมที่ผู้ถือมองด้วยความล่าช้าหลายวัน แต่ถูกตะกร้า category ลากในวันเดียวแล้วกลับ · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา · สถานะ: เปิด

## ผลและข้อจำกัด
- **Table 1 (หน้า 7):** error rate (%) บนตัวเลขเขียนมือ เฉลี่ย 20 รอบ ตามจำนวนจุดที่มีป้าย l

  | l | 1NN | ML (label propagation เลือกคลาสที่น่าจะเป็นสุด) | CNe (ปรับสัดส่วนคลาสจากข้อมูลที่มีป้าย) | LBo (ใช้สัดส่วนคลาสจริงแบบ oracle) |
  |---|---|---|---|---|
  | 3 | 36.4 | 49.6 | 6.9 | 2.3 |
  | 20 | 15.4 | 12.6 | 3.4 | 0.5 |
  | 100 | 6.0 | 1.0 | 0.7 | 0.5 |

- **ผู้เขียนบอกเองว่าเมื่อป้ายน้อย การเลือกคลาสที่น่าจะเป็นสุดแย่กว่า 1NN:** *"when l is small, ML labeling is worse than 1NN, but when l ≥ 40, ML is better"* (หน้า 6) ผลที่ดีมากตอนป้ายน้อยมาจากการปรับสัดส่วนคลาส และ LBo ใช้ข้อมูลที่ baseline ไม่มี: *"we are using extra information not employed by the baseline algorithms"* (หน้า 6)
- **สมมติฐานที่ทำให้วิธีนี้ทำงาน:**
  - *"These methods assume that closer data points tend to have similar class labels."* (หัวข้อ 1 หน้า 1) คือสิ่งที่งานรุ่นหลังเรียกว่า homophily (คำนี้ไม่ปรากฏในงาน)
  - *"label propagation works only if the structure of the data distribution, revealed by abundant unlabeled data, fits the classification goal"* (หัวข้อ 6 หน้า 13)
- **ป้ายต้องถูก:** *"label propagation assumes noise free labels"* (หน้า 12) เพราะจุดที่มีป้ายถูก clamp ไว้ ป้ายผิดจะถูกกระจายต่อ ผู้เขียนทิ้งคำถามเปิดว่าจะ clamp เป็นการกระจายแบบนุ่มได้ไหมเมื่อไม่มั่นใจในป้าย (หน้า 13)
- **Transductive:** โจทย์ถูกตั้งเป็น *"a transductive learning setting"* (หัวข้อ 2.1 หน้า 1) ทายได้เฉพาะจุดที่อยู่ในกราฟตอนคำนวณ
- **ต้นทุน:** กราฟแบบ fully connected มีเส้นเท่ากับกำลังสองของจำนวนจุด ในชุดตัวเลขผู้เขียนเก็บเพื่อนบ้านแค่ 150 ตัวต่อรูป *"To speed up computation"* (หน้า 5)
- **σ ไวมาก:** σ → 0 ผลเข้าใกล้ p1NN ซึ่งไวต่อ noise σ → ∞ ทุกจุดได้สัดส่วนคลาสเท่ากัน (หน้า 7) และการเรียน σ หลายตัวติด local minimum ได้ (หน้า 10)

## สายที่มา
- **ต่อยอดจาก** (รายการอ้างอิงหน้า 13–14): Markov random walks ของ Szummer & Jaakkola (2001), graph mincut ของ Blum & Chawla (2001), การวิเคราะห์ PageRank ของ Ng, Zheng & Jordan (2001) "Link analysis, eigenvectors and stability" ไม่ได้อ้าง [PageRank](1999-page-pagerank.md) ของ Page et al. โดยตรง
- **ผู้ใช้ต่อ (ตรวจในข้อความแล้ว):** [GCN](2017-kipf-gcn.md) และ [GAT](2018-velickovic-gat.md) ใช้ LP เป็น baseline แต่ทั้งสองอ้าง Zhu, Ghahramani & Lafferty (2003) "Semi-supervised learning using gaussian fields and harmonic functions" (ICML) ไม่ใช่รายงานฉบับนี้ ตัวเลข LP ใน Table 2 ของ GCN นำมาจากงาน Planetoid (Yang et al. 2016) ไม่ได้รันใหม่ (GCN หน้า 7)
- GCN สรุปสายนี้ว่า *"label information is smoothed over the graph via some form of explicit graph-based regularization"* (GCN หน้า 1)
- จากความจำ ยังไม่ได้ตรวจ: Zhou et al. (2004) "Learning with local and global consistency" เป็นรุ่นที่ไม่ clamp แบบแข็ง มักถูกเรียกว่า label spreading
- เชิงแนวคิด: [Yılkı 2026](2026-yilki-supply-chain-text-embeddings.md) ผสม embedding ของบริษัทกับค่าเฉลี่ยของซัพพลายเออร์ต้นน้ำด้วย α = 0.4 (ตามการ์ดนั้น) ซึ่งคล้ายการ propagate หนึ่งขั้นแต่ไม่มีการ clamp (ข้อสังเกตของผู้ช่วย)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด กลไกตรงกับโจทย์ "รู้ป้ายของหุ้นบางตัว ไม่รู้ของที่เหลือ" (ทั้งหัวข้อนี้เป็นสมมติฐานของผู้ช่วย):
- **ตัวหาความสัมพันธ์และตัวกระจายข่าว:** เมื่อบริษัทบางตัวประกาศงบหรือโดนเหตุการณ์แล้ว (ป้ายรู้แล้ว) ให้ป้ายไหลผ่านกราฟซัพพลายเชนหรือกราฟความคล้ายของ 10-K ไปหาบริษัทที่ยังไม่ประกาศ กลไกที่ดึงราคาคือข่าวกระจายช้าระหว่างบริษัทที่เชื่อมกัน ซึ่งมาจากสาย [Cohen & Frazzini](2008-cohen-economic-links.md) ไม่ได้มาจากงานนี้
- **สมมติฐาน "ใกล้กันป้ายเหมือนกัน" ต้องตรวจก่อนใช้:** ในตลาด คู่แข่งที่เชื่อมกันอาจได้ผลตรงข้ามกัน [Huang & Fan](2026-huang-llm-semantic-networks.md) รายงานว่าตัดเส้นคู่แข่งออกแล้วสัญญาณดีขึ้น (ตามการ์ดนั้น)

## ช่องว่างสำหรับรายย่อย
- คำนวณด้วย numpy บนเครื่องธรรมดาได้ คำตอบปิดคือการแก้ระบบเชิงเส้นขนาดเท่าจำนวนหุ้น
- ป้ายที่ clamp ต้องเป็นสิ่งที่รู้แล้ว ณ วันที่คำนวณ ถ้าใช้ป้ายที่เกิดทีหลังจะเป็น look-ahead (ข้อสังเกตของผู้ช่วย)
- ป้ายในตลาดมี noise สูง ซึ่งชนกับข้อจำกัด "noise free labels" ของงาน soft clamp ที่ผู้เขียนตั้งเป็นคำถามเปิด (หน้า 13) จึงเป็นสิ่งที่ต้องลองก่อน (ข้อสังเกตของผู้ช่วย)
