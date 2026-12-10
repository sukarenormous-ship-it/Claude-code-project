# Incorporating Corporation Relationship via Graph Convolutional Neural Networks for Stock Price Prediction

- **ผู้เขียน:** Yingmei Chen, Zhongyu Wei, Xuanjing Huang
- **ปีและที่เผยแพร่:** CIKM 2018 (27th ACM International Conference on Information and Knowledge Management) หน้า 1655–1658 เป็น short paper 4 หน้า เผยแพร่ 17 ตุลาคม 2018
- **ลิงก์:** https://doi.org/10.1145/3269206.3269269
- **ประเภท:** เปเปอร์วิชาการ (งานประชุมสาย computer science)
- **ตอบคำถามใน watchlist:** Q1, Q4
- **สถานะการตรวจ:** อ่านบทคัดย่อ ฉบับเต็มเข้าไม่ได้ (ACM DL ตอบ 403, Unpaywall และ Semantic Scholar ระบุว่าเป็น closed access ไม่มีสำเนาในคลังเปิด) รายละเอียดวิธีในการ์ดนี้มาจาก **แหล่งทุติยภูมิ** สองแหล่งที่อ่านฉบับเต็มแล้ว คือ survey ของ Wang et al. (2023, arXiv 2308.04947) และย่อหน้าที่ Kim et al. (HATS, arXiv 1908.07999) เล่าถึงงานนี้ ไม่มีตัวเลขผลลัพธ์ใดในการ์ดนี้
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
เสนอให้ใช้ข้อมูลของบริษัทที่เกี่ยวข้องมาช่วยทำนายราคาหุ้นของบริษัทเป้าหมาย โดยสร้างกราฟของบริษัททั้งหมด *"based on investment facts from real market"* แล้วเรียนรู้ representation ของบริษัทด้วย node embedding จากนั้นลองสองแบบ คือแบบ pipeline และแบบ joint ที่ใช้ graph convolutional network ผู้เขียนรายงานในบทคัดย่อว่า representation ที่ได้ *"is able to capture relationships between corporations"* และโมเดลที่ใส่ข้อมูลบริษัทที่เกี่ยวข้อง *"are able to make more accurate predictions on stock market"*

สำหรับบทในหนังสือ งานนี้เป็นหนึ่งในงานแรกที่นำ GCN มาใช้กับเครือข่ายบริษัทเพื่อทำนายหุ้น และเป็นงานที่ [Zhu et al. (2026)](2026-zhu-graph-informed-deep-factor.md) อ้างไว้เป็นต้นสาย "GNN ที่ใช้ความสัมพันธ์บริษัทจากข้อมูลนอกราคา"

## ทำที่ไหน
- **ตลาด:** ตลาดหุ้นจีนแผ่นดินใหญ่ (บทคัดย่อ: *"data collected from stock market in Mainland China"*)
- **กราฟ:** สร้างจาก "investment facts" ซึ่ง HATS เล่าว่าเป็น *"a network of companies based on financial investment information"* (Kim et al., Section 1) ส่วน survey ของ Wang et al. จัดงานนี้ไว้ในแถว "Heterogeneous inter-stock correlations" ด้วยวิธี "Random walk-based methods/ GCN-based" ใช้ร่วมกับอนุกรมเวลาแบบ "Sequential" (Table 4 หน้า 22 ของ survey) แต่ตารางอีกตารางของ survey (หน้า 15) ใส่ "Chen et al. [21]" ไว้ในแถวข่าวการเงินกับ LDA ด้วย ซึ่งอาจเป็นการอ้างผิดใน survey การ์ดนี้ **ยังไม่ได้ตรวจ** ว่าข้อมูลการลงทุนมาจากแหล่งไหน มีกี่บริษัท และเป็นการถือหุ้นตรงหรือการลงทุนในบริษัทย่อย
- **ช่วงเวลาและจำนวนหุ้น:** ยังไม่ได้ตรวจ

## ทำอย่างไร
ตามที่ survey ของ Wang et al. (2023) เล่า (ย่อหน้าว่าด้วย random walk-based method หน้า 17, GNN-based method หน้า 18 และ sequential fusion หน้า 23 ของ arXiv 2308.04947):

1. **แบบ pipeline:** ใช้ graph embedding แบบ random walk (DeepWalk, LINE, node2vec) กับกราฟการลงทุน คำนวณ cosine similarity ระหว่าง embedding ของบริษัท เลือกบริษัทที่เกี่ยวข้องมากที่สุด top-K แล้ว *"took the average of the top K-related stock representation"* ต่อเข้ากับข้อมูลของบริษัทเป้าหมาย ป้อนเข้า encoder แบบ LSTM
2. **แบบ joint:** ใช้ LSTM อ่านราคาย้อนหลังของแต่ละหุ้น แล้วป้อนผลเป็น feature matrix ให้ GCN ซึ่งกระจายข้อมูลไปตามกราฟทั้งเครือข่าย (survey เขียนว่า *"The input feature matrix of the GCN model is obtained from the LSTM layer"*)

HATS สรุปว่า Chen et al. *"trained a GCN model and compared its prediction performance with that of more conventional network embedding models"* (Kim et al., Section 1)

สิ่งที่ทำนาย (ทิศทาง ราคา หรือผลตอบแทน) การแบ่งช่วงฝึกและทดสอบ และตัววัดผล **ยังไม่ได้ตรวจ** survey ระบุเพียงว่าเป็น stock price movement prediction

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ **กราฟการลงทุนระหว่างบริษัท** ซึ่งไม่ใช่ราคา เป็นวัตถุดิบของความสัมพันธ์ ณ ปี 2018 งานทำนายหุ้นด้วย deep learning ส่วนใหญ่ยังมองหุ้นแต่ละตัวแยกกัน
- ยืมเครื่องมือจากสาขา network embedding และ graph learning (DeepWalk, node2vec, GCN) มาใช้ตรงๆ
- ทดลองสองแบบเทียบกัน คือเลือกเพื่อนบ้านด้วยความคล้ายของ embedding แล้วเฉลี่ย กับให้ GCN กระจายข้อมูลทั้งกราฟ ซึ่งตรงกับคำถามในบทหนังสือว่า "เฉลี่ยเพื่อนบ้านด้วยมือ" ต่างจาก "message passing" อย่างไร

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-140](../../ideas.md#i-140) กราฟพอร์ต VC ของ crypto: เหรียญที่มี lead investor เดียวกันถูกขายพร้อมกันเมื่อกองทุนต้องการเงิน และวันปลดล็อกของเหรียญหนึ่งลากพี่น้องในพอร์ตแล้วกลับ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตลาด · สถานะ: เปิด
- [I-141](../../ideas.md#i-141) เฉลี่ยเพื่อนบ้าน top-K ด้วยมือก่อนใช้ GCN: กราฟการลงทุนระหว่างบริษัทใน SET จาก 56-1 และหุ้นที่เพื่อนบ้านทางการลงทุนอยู่คนละหมวด · สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน · สถานะ: เปิด
- [I-142](../../ideas.md#i-142) เส้นการลงทุนจาก VC ในเครือ exchange: เหรียญที่ VC ของ exchange ลงทุนถูก exchange นั้นรับเข้าซื้อขายบ่อยกว่า และราคาเริ่มขยับตั้งแต่วันประกาศลงทุน · ข้อมูลเดิม กลไกใหม่, สลับตัวจุดชนวน, ข้อจำกัดเป็นไอเดีย · สถานะ: เปิด

## ผลและข้อจำกัด
- **ตัวเลขผลลัพธ์:** ไม่มีในการ์ดนี้ บทคัดย่อบอกเพียงว่าแม่นขึ้น ไม่บอกขนาด
- **ยังไม่ได้ตรวจเรื่องการประทับเวลาของกราฟ:** ไม่รู้ว่ากราฟการลงทุนเป็นภาพเดียว ณ วันที่เก็บ หรือเปลี่ยนตามเวลา ถ้าเป็นภาพเดียวที่เก็บหลังช่วงทดสอบ จะมีความเสี่ยงข้อมูลรั่วจากอนาคตแบบเดียวกับที่พบใน [Feng et al.](2019-feng-temporal-relational-ranking.md)
- **ยังไม่ได้ตรวจเรื่องต้นทุนการซื้อขาย ช่วงทดสอบนอกตัวอย่าง และ baseline:** survey และ HATS ไม่ได้เล่าส่วนนี้
- ข้อสังเกต: [Feng et al.](2019-feng-temporal-relational-ranking.md) ฉบับ arXiv เขียนว่า *"To the best of our knowledge, our work is the first one to incorporate stock relations into the models for stock prediction, especially neural network-based ones"* (Section 5 หน้า 12) และไม่ได้อ้างงานนี้ ทั้งสองงานออกในช่วงเดียวกัน (Feng arXiv กันยายน 2018, งานนี้ตุลาคม 2018)

## สายที่มา
- **ต่อยอดจาก (ตามที่ survey เล่า):** DeepWalk, LINE, node2vec และ GCN ของ Kipf and Welling ([การ์ด](2017-kipf-gcn.md))
- **ผู้อ้างงานนี้ที่มีการ์ดแล้ว:** [Kim et al. HATS (2019)](2019-kim-hats.md) ใช้ GCN แบบของงานนี้เป็น baseline (อ้างเป็น [7]) และ [Zhu et al. (2026)](2026-zhu-graph-informed-deep-factor.md)
- งานที่ใช้ชื่อคล้ายกันแต่เป็นคนละงาน: Ye et al. "Multi-Graph Convolutional Network for Relationship-Driven Stock Movement Prediction" (ICPR 2021, arXiv 2005.04955) ยังไม่ได้ทำการ์ด
- งานนี้ไม่ได้อยู่ในสายอ้างอิงของ [Cohen & Frazzini](2008-cohen-economic-links.md) หรือ [Menzly & Ozbas](2010-menzly-cross-predictability.md) เท่าที่ตรวจจากบทคัดย่อ ยังไม่ได้ตรวจรายการอ้างอิงของงานนี้

## แปลงเป็นการเทรดได้ไหม
- จากข้อมูลที่มี เป็น **ตัวหาความสัมพันธ์** (ใครเกี่ยวข้องกับใคร) มากกว่ากลยุทธ์ที่ทดสอบแล้ว ยังไม่รู้ว่ามีการทดสอบพอร์ตหรือไม่
- แนวคิดแบบ pipeline (หาเพื่อนบ้าน top-K จาก embedding ของกราฟการถือหุ้น แล้วเฉลี่ยสัญญาณของเพื่อนบ้าน) ใช้กับ engine แบบ lead-lag ได้โดยไม่ต้องใช้ GCN

## ช่องว่างสำหรับรายย่อย
- ถ้าต้องการใช้งานนี้จริงต้องได้ฉบับเต็มก่อน ช่องทางที่เหลือคือขอจากผู้เขียนหรือผ่านห้องสมุด
- กราฟการถือหุ้นระหว่างบริษัทในตลาดอื่นหาได้จากรายงานประจำปี (ผู้ถือหุ้นใหญ่ บริษัทย่อย บริษัทร่วม) ซึ่งเปิดเผยเป็นรายปี ทำให้สร้างกราฟแบบประทับเวลาตามวันที่ยื่นเอกสารได้ ซึ่งเป็นสิ่งที่งานสาย GNN ในรอบนี้ส่วนใหญ่ไม่ได้ทำ
