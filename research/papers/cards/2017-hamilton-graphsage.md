# Inductive Representation Learning on Large Graphs (GraphSAGE)

- **ผู้เขียน:** William L. Hamilton, Rex Ying, Jure Leskovec (Department of Computer Science, Stanford University; สองคนแรกมีส่วนเท่ากัน)
- **ปีและที่เผยแพร่:** NIPS 2017 (31st Conference on Neural Information Processing Systems, Long Beach) · arXiv 1706.02216 ฉบับที่อ่านคือ v4 (10 ก.ย. 2018) หมวด cs.SI · OpenAlex W2624431344
- **ลิงก์:** https://arxiv.org/abs/1706.02216
- **ประเภท:** งานจากสาขาอื่น (machine learning บนกราฟ)
- **ตอบคำถามใน watchlist:** Q4 และใช้เป็นเครื่องมือของ Q1
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว: หัวข้อ 1–6, Table 1, รายการอ้างอิง ยังไม่ได้อ่านภาคผนวก (pseudocode แบบ minibatch, บทพิสูจน์ Theorem 1, รายละเอียดชุดข้อมูล) เลขหน้าคือเลขที่พิมพ์ท้ายหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** ระบบ production ที่กราฟโตตลอดเวลาต้องสร้าง embedding ให้โหนดที่ไม่เคยเห็นได้ทันที *"(e.g., posts on Reddit, users and videos on Youtube)"* (หัวข้อ 1 หน้า 1) แต่วิธี node embedding ส่วนใหญ่ในตอนนั้น *"require that all nodes in the graph are present during training of the embeddings; these previous approaches are inherently transductive and do not naturally generalize to unseen nodes"* (บทคัดย่อ)

GraphSAGE (SAmple and aggreGatE) เปลี่ยนจากการเรียน vector ประจำแต่ละโหนด เป็นการเรียน "ฟังก์ชัน" ที่สร้าง embedding จากการสุ่มและรวม feature ของเพื่อนบ้าน: *"Instead of training individual embeddings for each node, we learn a function that generates embeddings by sampling and aggregating features from a node's local neighborhood."* (บทคัดย่อ) ทำนายโหนดใหม่ได้โดยไม่ต้องฝึกใหม่

## ทำที่ไหน
ทุกการทดลองทายโหนดที่ไม่เคยเห็นตอนฝึก (หัวข้อ 4 หน้า 6):
- **Citation:** Web of Science Core Collection (Thomson Reuters) บทความในหกสาขาชีววิทยา ปี 2000–2005 จำนวน 302,424 โหนด degree เฉลี่ย 9.15 **ฝึกบนปี 2000–2004 ทดสอบบนปี 2005** feature คือ degree และ sentence embedding ของบทคัดย่อจาก word2vec 300 มิติ (หน้า 7) ข้อมูลต้นทางเป็นของเชิงพาณิชย์
- **Reddit:** โพสต์เดือนกันยายน 2014 จาก 50 community ใหญ่ *"connecting posts if the same user comments on both"* 232,965 โพสต์ degree เฉลี่ย 492 **ฝึก 20 วันแรก ทดสอบวันที่เหลือ** feature คือค่าเฉลี่ย GloVe ของชื่อโพสต์และคอมเมนต์ คะแนนโพสต์ และจำนวนคอมเมนต์ (หน้า 7)
- **PPI:** กราฟ protein–protein interaction 24 กราฟตามเนื้อเยื่อมนุษย์ เฉลี่ย 2,373 โหนด degree เฉลี่ย 28.8 ป้าย 121 ชุด ฝึก 20 กราฟ ทดสอบสองกราฟที่ไม่เคยเห็น (หัวข้อ 4.2 หน้า 8)
- ผู้เขียนให้ลิงก์โค้ดและชุดข้อมูลที่ snap.stanford.edu/graphsage (หน้า 6)

## ทำอย่างไร
- **Algorithm 1 (หน้า 4)** ทำ K รอบ ในรอบที่ k แต่ละโหนด v:
  1. สรุปเพื่อนบ้านเป็น vector เดียว: `h_N(v)^k = AGGREGATE_k({h_u^(k−1), u ∈ N(v)})`
  2. ต่อท้ายกับ vector ของตัวเองแล้วผ่านชั้น neural network: `h_v^k = σ(W^k · CONCAT(h_v^(k−1), h_N(v)^k))`
  3. normalize ให้ยาวเท่ากับ 1
  - ภาษาง่าย: ต่างจาก GCN ตรงที่ไม่ได้บวกตัวเองรวมกับเพื่อนบ้านเป็นก้อนเดียว แต่เก็บ "ตัวเอง" กับ "สรุปของเพื่อนบ้าน" ไว้แยกกันแล้วให้โมเดลเรียนว่าจะใช้แต่ละส่วนอย่างไร ผู้เขียนบอกว่า concat นี้เป็น *"a simple form of a "skip connection""* และ *"it leads to significant gains in performance"* (หน้า 5)
- **สุ่มเพื่อนบ้าน:** *"we uniformly sample a fixed-size set of neighbors, instead of using full neighborhood sets"* (หน้า 4–5) ต้นทุนต่อ batch คงที่ที่ O(∏ S_i) ใช้ K = 2, S₁ = 25, S₂ = 10 (หน้า 6)
- **Aggregator สามแบบ** (หัวข้อ 3.3 หน้า 5–6) ต้องไม่ขึ้นกับลำดับเพราะ *"a node's neighbors have no natural ordering"*:
  - Mean: เฉลี่ยทีละมิติ เวอร์ชันที่รวมตัวเองเข้าไปในค่าเฉลี่ย (สมการ 2) ผู้เขียนเรียกว่า GraphSAGE-GCN
  - LSTM: ป้อนเพื่อนบ้านตามลำดับสุ่ม
  - Pooling: ผ่านเพื่อนบ้านแต่ละตัวเข้า MLP แล้วเอาค่าสูงสุดทีละมิติ (สมการ 3)
- **Loss ที่ไม่ใช้ป้าย** (สมการ 1 หน้า 5): ให้โหนดที่อยู่ใกล้กันบน random walk มี embedding คล้ายกัน และโหนดที่สุ่มมา (negative sample) ต่างกัน ถ้ามีป้ายใช้ cross-entropy แทนได้

## ต่างจากวิธีทั่วไปตรงไหน
- เรียน "ฟังก์ชัน" ไม่ใช่ "ตาราง embedding" จึงใช้กับโหนดใหม่หรือกราฟใหม่ได้ (inductive)
- ใช้ feature ของโหนดเป็นวัตถุดิบหลัก ถ้าไม่มี feature ใช้ degree ได้ (หน้า 2)
- ผู้เขียนชี้ปัญหาของวิธี factorization ว่า objective ไม่เปลี่ยนเมื่อหมุนแกน *"which means that the embedding space does not naturally generalize between graphs and can drift during re-training"* (หัวข้อ 2 หน้า 3)
- ทดสอบแบบตัดตามเวลา (ฝึกบนปีเก่า ทดสอบบนปีใหม่) ใกล้กับการทดสอบแบบ walk-forward ของการเงิน (ข้อสังเกตของผู้ช่วย)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-127](../../ideas.md#i-127) GraphSAGE กับเหรียญที่เพิ่งเปิดซื้อขาย: ใช้เหรียญอื่นในพอร์ตของผู้ถือชุดแรกทายว่าใครจะเทขายใน 15 วันแรก · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-128](../../ideas.md#i-128) ตัวเองกับเพื่อนบ้านแยกกัน: สัดส่วนน้ำหนักเพื่อนบ้านแบบ GraphSAGE ที่พุ่งขึ้นบอกว่าตลาดเทรดเหรียญเป็นตะกร้า และธีมใกล้หมดแรง · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-129](../../ideas.md#i-129) กราฟนักพัฒนาร่วมบน GitHub: โปรเจกต์ใหม่ของทีมเดิมได้ embedding จากงานเก่าของทีมตั้งแต่วันแรก และเหรียญเก่าของทีมถูกขายเพื่อย้ายเงิน · กลไกเดิม ข้อมูลใหม่, รวมสองงาน, สลับตลาด · สถานะ: เปิด

## ผลและข้อจำกัด
- **Table 1 (หน้า 7) micro-F1:**

  | วิธี | Citation (unsup / sup) | Reddit (unsup / sup) | PPI (unsup / sup) |
  |---|---|---|---|
  | Raw features | 0.575 / 0.575 | 0.585 / 0.585 | 0.422 / 0.422 |
  | DeepWalk + features | 0.701 / 0.701 | 0.691 / 0.691 | — |
  | GraphSAGE-GCN | 0.742 / 0.772 | 0.908 / 0.930 | 0.465 / 0.500 |
  | GraphSAGE-mean | 0.778 / 0.820 | 0.897 / 0.950 | 0.486 / 0.598 |
  | GraphSAGE-LSTM | 0.788 / 0.832 | 0.907 / 0.954 | 0.482 / 0.612 |
  | GraphSAGE-pool | 0.798 / 0.839 | 0.892 / 0.948 | 0.502 / 0.600 |

- **เวลา:** DeepWalk ต้องสุ่ม walk และรัน SGD ใหม่สำหรับโหนดใหม่ จึงช้ากว่า 100–500 เท่าตอนทดสอบ (หัวข้อ 4.3 หน้า 8)
- **ความลึก:** K = 2 ดีกว่า K = 1 ราว 10–15% แต่ *"increasing K beyond 2 gave marginal returns in performance (0-5%) while increasing the runtime by a prohibitively large factor of 10-100×"* (หัวข้อ 4.3 หน้า 8)
- **การเทียบ aggregator** ใช้ Wilcoxon จาก 6 setting ผู้เขียนเขียนเองว่า *"this significance test is somewhat underpowered"* (หัวข้อ 4.4 หน้า 8) LSTM, pool และ mean ดีกว่าแบบ GCN อย่างมีนัยสำคัญ (T = 1.0, p = 0.02) แต่ LSTM กับ pool ไม่ต่างกัน (p = 0.46)
- **ผลถูกแซงเร็ว:** footnote 6 หน้า 8 บอกว่างานต่อมาของ Chen & Zhu ได้ผล PPI ดีกว่าด้วยการจูน hyperparameter และ [GAT](2018-velickovic-gat.md) รายงาน PPI 0.973 เทียบ GraphSAGE* 0.768 ที่ผู้เขียน GAT รันเอง (GAT Table 3 หน้า 8)
- **ข้อจำกัดและงานที่ทิ้งไว้:** *"Exploring non-uniform samplers is an important direction for future work."* (footnote 3 หน้า 5) และการขยายไปกราฟมีทิศหรือหลายชนิด (หัวข้อ 6 หน้า 9) [GAT](2018-velickovic-gat.md) วิจารณ์ว่าการสุ่มเพื่อนบ้าน *"does not allow it access to the entirety of the neighborhood while performing inference"* และ LSTM ต้องสมมติลำดับของเพื่อนบ้าน (GAT หน้า 5)
- **ข้อความขัดกันเล็กน้อย:** หน้า 5 บอกว่า convolutional aggregator ไม่ทำ concat แล้วต่อด้วย "i.e., the convolutional aggregator does concatenate" ตามบริบทน่าจะหมายถึง "does not" (ข้อสังเกตของผู้ช่วย)
- งานไม่ได้วัดว่า embedding ของ GraphSAGE เองเลื่อนเมื่อฝึกใหม่น้อยกว่าวิธี factorization แค่ไหน (ข้อสังเกตของผู้ช่วย)

## สายที่มา
- **ต่อยอดจาก:** [GCN](2017-kipf-gcn.md) โดยตรง: *"A simple variant of our algorithm can be viewed as an extension of the GCN framework to the inductive setting"* (หน้า 3) ได้แรงบันดาลใจจาก Weisfeiler-Lehman test (หน้า 4) ใช้ DeepWalk เป็น baseline อ้าง [PageRank](1999-page-pagerank.md) เป็นรายการ [25] และ pooling aggregator ยืมจาก PointNet (หน้า 6)
- ไม่ได้อ้าง label propagation และไม่ได้อ้าง [MPNN](2017-gilmer-mpnn.md) (ตรวจรายการอ้างอิงหน้า 10–11)
- **ผู้ต่อยอดที่ตรวจแล้ว:** [GAT](2018-velickovic-gat.md) ใช้ข้อมูล PPI ที่ GraphSAGE เตรียมไว้ และใช้ GraphSAGE ทุกแบบเป็น baseline ของงาน inductive (GAT หน้า 6–7)
- ปัญหา embedding เลื่อนเมื่อฝึกใหม่ (หน้า 3) คือปัญหาเดียวกับที่ [Donets 2026](2026-donets-coholdings-geometries.md) แก้ด้วย Generalized Procrustes บน PCA ของการถือร่วม (ตามการ์ดนั้น)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด (ทั้งหัวข้อนี้เป็นข้อสังเกตหรือสมมติฐานของผู้ช่วย):
- **กราฟ Reddit มีโครงเดียวกับกราฟการถือร่วม:** โพสต์เชื่อมกันถ้าผู้ใช้คนเดียวกันคอมเมนต์ทั้งสองโพสต์ เทียบได้กับหุ้นเชื่อมกันถ้ากองทุนเดียวกันถือทั้งสองตัว หรือเหรียญเชื่อมกันถ้า wallet เดียวกันถือทั้งสอง
- **สินทรัพย์ใหม่:** หุ้น IPO หรือเหรียญที่เพิ่งลิสต์ไม่มีประวัติราคา แต่มี feature (ข้อความ ผู้ถือ ซัพพลายเชน) และเพื่อนบ้าน ฟังก์ชันแบบ inductive ให้ embedding ได้ทันทีโดยไม่ต้องฝึกใหม่ ใช้เป็นตัวหาคู่เทียบของสินทรัพย์ใหม่ (สมมติฐาน)
- **Pooling ด้วยค่าสูงสุด** ตอบคำถาม "เพื่อนบ้านที่โดนแรงสุดโดนแค่ไหน" ขณะที่ mean ตอบ "เพื่อนบ้านโดยเฉลี่ยโดนแค่ไหน" สองแบบนี้อาจให้สัญญาณต่างกันเมื่อช็อกกระจุกอยู่ที่ซัพพลายเออร์รายเดียว (สมมติฐาน)

## ช่องว่างสำหรับรายย่อย
- จำนวนหุ้นในตลาดเดียวเล็กกว่า Reddit มาก การสุ่มเพื่อนบ้านเพื่อคุมต้นทุนอาจไม่จำเป็น ใช้เพื่อนบ้านทั้งหมดได้ (ข้อสังเกตของผู้ช่วย)
- การแบ่งข้อมูลตามเวลาแบบ Citation และ Reddit เป็นแม่แบบที่ยกมาใช้ได้ตรง: ฝึกบนกราฟและ feature ถึงวัน t ทดสอบบนโหนดหรือช่วงหลัง t (ข้อสังเกตของผู้ช่วย)
- feature ที่ใช้ในงาน (ค่าเฉลี่ย word vector ของข้อความ) สร้างได้จากข้อมูลฟรีอย่าง 10-K หรือเอกสารโปรเจกต์คริปโต (ข้อสังเกตของผู้ช่วย)
