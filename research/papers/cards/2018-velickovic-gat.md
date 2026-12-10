# Graph Attention Networks (GAT)

- **ผู้เขียน:** Petar Veličković (University of Cambridge), Guillem Cucurull (Centre de Visió per Computador, UAB), Arantxa Casanova (UAB), Adriana Romero (Montréal Institute for Learning Algorithms), Pietro Liò (Cambridge), Yoshua Bengio (MILA)
- **ปีและที่เผยแพร่:** ICLR 2018 (conference paper) · arXiv 1710.10903 ส่งครั้งแรกตุลาคม 2017 ฉบับที่อ่านคือ v3 (4 ก.พ. 2018) หมวด stat.ML · OpenAlex W2766453196
- **ลิงก์:** https://arxiv.org/abs/1710.10903
- **ประเภท:** งานจากสาขาอื่น (machine learning บนกราฟ)
- **ตอบคำถามใน watchlist:** Q4 และใช้เป็นเครื่องมือของ Q1
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (หัวข้อ 1–4, ตาราง 1–3, รายการอ้างอิงส่วนที่เกี่ยวข้อง) เลขหน้าคือเลขที่พิมพ์ท้ายหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** โจทย์เดียวกับ [GCN](2017-kipf-gcn.md) (จัดหมวดบทความใน citation network ที่มีป้ายน้อย) บวกโจทย์ inductive ของ [GraphSAGE](2017-hamilton-graphsage.md) (ทายหน้าที่ของโปรตีนในกราฟที่ไม่เคยเห็น) ผู้เขียนชี้ข้อจำกัดของสาย spectral รวมถึง GCN ว่า *"the learned filters depend on the Laplacian eigenbasis, which depends on the graph structure. Thus, a model trained on a specific structure can not be directly applied to a graph with a different structure."* (หัวข้อ 1 หน้า 2) และ GCN ให้น้ำหนักเพื่อนบ้านตามโครงสร้างกราฟ ไม่ได้ตามเนื้อหา

GAT ให้โมเดลเรียนเองว่าเพื่อนบ้านแต่ละตัวสำคัญแค่ไหน ด้วย masked self-attention: *"By stacking layers in which nodes are able to attend over their neighborhoods' features, we enable (implicitly) specifying different weights to different nodes in a neighborhood, without requiring any kind of costly matrix operation (such as inversion) or depending on knowing the graph structure upfront."* (บทคัดย่อ)

## ทำที่ไหน
Table 1 (หน้า 6):

| | Cora | Citeseer | Pubmed | PPI |
|---|---|---|---|---|
| งาน | transductive | transductive | transductive | inductive |
| โหนด | 2,708 (1 กราฟ) | 3,327 (1 กราฟ) | 19,717 (1 กราฟ) | 56,944 (24 กราฟ) |
| เส้น | 5,429 | 4,732 | 44,338 | 818,716 |
| feature ต่อโหนด | 1,433 | 3,703 | 500 | 50 |
| คลาส | 7 | 6 | 3 | 121 (multilabel) |
| โหนดฝึก | 140 | 120 | 60 | 44,906 (20 กราฟ) |
| validation / test | 500 / 1,000 | 500 / 1,000 | 500 / 1,000 | 6,514 (2 กราฟ) / 5,524 (2 กราฟ) |

ใช้ split เดียวกับ GCN และข้อมูล PPI ที่ GraphSAGE เตรียมไว้ *"Critically, testing graphs remain completely unobserved during training."* (หัวข้อ 3.1 หน้า 6)

## ทำอย่างไร
- **คะแนนความเกี่ยวข้อง** (สมการ 1 หน้า 3): `e_ij = a(W h_i, W h_j)` คำนวณเฉพาะ j ที่เป็นเพื่อนบ้านลำดับแรกของ i รวม i เอง เรียกว่า masked attention ถ้าไม่ mask ทุกโหนดจะ attend กันหมดและโครงสร้างกราฟหายไป (หน้า 3)
- **normalize ด้วย softmax ข้ามเพื่อนบ้าน** (สมการ 2): `α_ij = exp(e_ij) / Σ_{k ∈ N_i} exp(e_ik)`
- **ฟังก์ชัน a** (สมการ 3): single-layer feedforward `LeakyReLU(aᵀ [W h_i ‖ W h_j])` ความชันด้านลบ 0.2
- **รวมค่า** (สมการ 4 หน้า 4): `h'_i = σ( Σ_{j ∈ N_i} α_ij · W h_j )`
  - ภาษาง่าย: เหมือน GCN ที่ผลรวมของน้ำหนักเพื่อนบ้านเท่ากับ 1 แต่ใน GCN น้ำหนักมาจาก degree ซึ่งตายตัว ใน GAT น้ำหนักคำนวณจาก feature ของคู่ (i, j) ทุกครั้ง เพื่อนบ้านที่ "เกี่ยว" กับโหนดนี้ในตอนนั้นได้น้ำหนักมากกว่า
- **Multi-head** (สมการ 5–6 หน้า 4): ทำ K ชุดอิสระแล้วต่อกัน ชั้นสุดท้ายใช้ค่าเฉลี่ย *"similarly to Vaswani et al. (2017)"*
- **ตั้งค่า transductive** (หัวข้อ 3.3 หน้า 7): สองชั้น ชั้นแรก 8 head × 8 feature ใช้ ELU, dropout 0.6 ที่ input และที่ attention coefficient *"(critically, this means that at each training iteration, each node is exposed to a stochastically sampled neighborhood)"*, L2 0.0005 สำหรับ Pubmed ที่มีโหนดฝึกแค่ 60 ต้องเพิ่ม head ชั้นสุดท้ายเป็น 8 และ L2 เป็น 0.001
- **ตั้งค่า inductive:** สามชั้น 4 head × 256 feature ใช้ skip connection (หน้า 7)
- **ตัวเทียบที่แยกผลของ attention:** Const-GAT ตั้ง a(x, y) = 1 ให้น้ำหนักเพื่อนบ้านเท่ากัน สถาปัตยกรรมเดิมทุกอย่าง (หน้า 7)

## ต่างจากวิธีทั่วไปตรงไหน
- ยืม attention จากงานแปลภาษา (Bahdanau et al. 2015 และ [Transformer](2017-vaswani-transformer.md)) มาใช้บนกราฟ (หัวข้อ 1 หน้า 2)
- ไม่ต้องรู้กราฟทั้งหมดล่วงหน้า และกราฟมีทิศได้: *"The graph is not required to be undirected (we may simply leave out computing α_ij if edge j → i is not present)."* (หัวข้อ 2.2 หน้า 5)
- ใช้เพื่อนบ้านทั้งหมดไม่สุ่มแบบ GraphSAGE และไม่สมมติลำดับของเพื่อนบ้าน (หน้า 5)
- ไม่ต้อง eigendecomposition ความซับซ้อนต่อ head คือ O(|V|FF' + |E|F') เทียบได้กับ GCN (หน้า 5)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-130](../../ideas.md#i-130) attention ที่ย้ายเพื่อนบ้าน: วันที่ GAT เริ่มให้น้ำหนักกับเพื่อนบ้านกลุ่มใหม่คือวันที่ตลาดเริ่มเทรดเหรียญนั้นในธีมใหม่ ก่อน category จะถูกแก้ · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-131](../../ideas.md#i-131) เทรดเฉพาะวันที่ GAT กับ Const-GAT เห็นไม่ตรงกัน: เพื่อนบ้านที่กำลังมี flow บอกทิศได้ดีกว่าค่าเฉลี่ยของเพื่อนทุกตัว · ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า, ข้อขัดแย้งเป็นการทดสอบ · สถานะ: เปิด
- [I-132](../../ideas.md#i-132) กราฟมีทิศของบริษัทโฮลดิ้งไทย: ราคาบริษัทลูกที่จดทะเบียนขยับก่อน บริษัทแม่ปรับตามช้าเพราะรายย่อยไม่ได้คิดมูลค่าแบบมองทะลุ · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
- **Table 2 (หน้า 8) accuracy:**

  | วิธี | Cora | Citeseer | Pubmed |
  |---|---|---|---|
  | MLP | 55.1% | 46.5% | 71.4% |
  | LP (Zhu et al. 2003) | 68.0% | 45.3% | 63.0% |
  | GCN | 81.5% | 70.3% | 79.0% |
  | GCN-64* (ผู้เขียน GAT รันเอง) | 81.4 ± 0.5% | 70.9 ± 0.5% | 79.0 ± 0.3% |
  | GAT | 83.0 ± 0.7% | 72.5 ± 0.7% | 79.0 ± 0.3% |

  บน Pubmed GAT ได้เท่ากับ GCN ผู้เขียนสรุปว่า *"we are able to improve upon GCNs by a margin of 1.5% and 1.6% on Cora and Citeseer, respectively"* (หน้า 8)
- **Table 3 (หน้า 8) PPI micro-F1:** GAT 0.973 ± 0.002, Const-GAT 0.934 ± 0.006, GraphSAGE* 0.768 (GraphSAGE-LSTM ที่ผู้เขียน GAT ปรับสถาปัตยกรรมเอง), GraphSAGE-LSTM ตามงานต้นฉบับ 0.612, MLP 0.422 ผู้เขียนบอกว่าดีกว่า GraphSAGE* 20.5% และดีกว่า Const-GAT 3.9% *"once again directly demonstrating the significance of being able to assign different weights to different neighbors"* (หน้า 8)
  - ข้อสังเกตของผู้ช่วย: Const-GAT ที่ไม่มี attention ก็ได้ 0.934 ส่วนต่างจาก GraphSAGE* ส่วนใหญ่จึงมาจากสถาปัตยกรรม (สามชั้น head หลายชุด skip connection เพื่อนบ้านครบ) มากกว่าจาก attention
- **ข้อจำกัดที่ผู้เขียนเขียนเอง** (หัวข้อ 2.2 หน้า 5):
  - เครื่องมือที่ใช้ทำ sparse matrix multiplication ได้แค่ tensor อันดับ 2 จำกัดการทำ batch โดยเฉพาะชุดข้อมูลหลายกราฟ และ GPU อาจไม่ช่วยในกราฟ sparse
  - *"the size of the "receptive field" of our model is upper-bounded by the depth of the network (similarly as for GCN and similar models)"*
  - การคำนวณขนานข้ามทุกเส้นมีงานซ้ำมากเพราะเพื่อนบ้านทับซ้อนกัน
  - Multi-head เพิ่มหน่วยความจำและพารามิเตอร์ K เท่า
- **งานที่ทิ้งไว้** (หัวข้อ 4 หน้า 9): การตีความ attention *"is left for future work"* และ *"Properly interpreting these coefficients ... will require further domain knowledge about the dataset under study"* (หน้า 9) ยังไม่รองรับ edge feature: *"extending the model to incorporate edge features (possibly indicating relationship among nodes) would allow us to tackle a larger variety of problems"* (หน้า 9)
- **ความต่างจากที่เล่ากันทั่วไป:** มักเล่าว่า attention ของ GAT "อธิบายได้ว่าเพื่อนบ้านไหนสำคัญ" แต่ผู้เขียนแสดงแค่ภาพ t-SNE กับความหนาของเส้น (Figure 2 หน้า 9) และยกการตีความให้เป็นงานในอนาคต ส่วนต่างบนกราฟการอ้างอิงคือ 0 ถึง 1.6 จุด

## สายที่มา
- **ต่อยอดจาก:** [GCN](2017-kipf-gcn.md), [GraphSAGE](2017-hamilton-graphsage.md), MoNet (Monti et al. 2016) ซึ่งผู้เขียนบอกว่า GAT เขียนเป็นกรณีพิเศษของ MoNet ได้ (หน้า 2 และ 5) attention ของ Bahdanau et al. (2015) และ [Vaswani et al. (2017)](2017-vaswani-transformer.md) GNN ต้นทางของ Gori et al. (2005) และ Scarselli et al. (2009) (หน้า 1)
- ใช้ LP เป็น baseline โดยอ้าง Zhu, Ghahramani & Lafferty (2003) ไม่ใช่รายงานปี 2002 ของ [label propagation](2002-zhu-label-propagation.md) และไม่ได้อ้าง [MPNN](2017-gilmer-mpnn.md) (ค้นรายการอ้างอิงแล้วไม่พบ "Gilmer")
- **งานการเงินในชุดการ์ด:** [Zhu et al. 2026 GIDF](2026-zhu-graph-informed-deep-factor.md) ใช้ graph attention ที่เพิ่มเทอม bias จากน้ำหนักเส้นของกราฟ FADE และเพิ่ม KL ดึง attention ให้เข้าใกล้น้ำหนักเส้น (ตามการ์ดนั้น ยังไม่ได้ตรวจว่า GIDF อ้าง Veličković et al. หรือไม่) ซึ่งคือการเติม edge weight ที่ GAT ต้นฉบับยังไม่รองรับ (ข้อสังเกตของผู้ช่วย)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด (ทั้งหัวข้อนี้เป็นข้อสังเกตหรือสมมติฐานของผู้ช่วย):
- **น้ำหนักเพื่อนบ้านที่เปลี่ยนตามสภาวะ:** attention คำนวณจาก feature ของวันนั้น จึงให้ "เพื่อนบ้านที่สำคัญ" เปลี่ยนได้ เช่น ซัพพลายเออร์รายหนึ่งสำคัญเฉพาะช่วงที่ลูกค้ามีข่าว (สมมติฐาน)
- **กราฟมีทิศได้:** ตรงกับกราฟลูกค้า–ซัพพลายเออร์หรือกราฟ lead–lag มากกว่า GCN ต้นฉบับ
- **ไม่มีความแรงของเส้น:** ถ้ากราฟการเงินมีน้ำหนักของเส้น (สัดส่วนยอดขาย น้ำหนักการถือ) GAT ต้นฉบับใช้ไม่ได้ตรงๆ ต้องดัดแปลงแบบที่ GIDF ทำ
- ไม่ควรอ่านค่า attention เป็นคำอธิบายว่าทำไมหุ้นขยับ โดยยังไม่ได้ทดสอบ ผู้เขียนเองยังไม่ได้ทำ

## ช่องว่างสำหรับรายย่อย
- ตลาดหนึ่งมีหุ้นไม่กี่ร้อยถึงไม่กี่พันตัว ขนาดใกล้ Cora และ Pubmed ฝึกบนเครื่องธรรมดาได้ (สมมติฐาน ยังไม่ได้ทดสอบ)
- ป้ายที่มีน้อยแบบ Pubmed (60 โหนด) ทำให้ผู้เขียนต้องเพิ่ม regularization ข้อมูลการเงินมี noise สูงกว่า attention มีพารามิเตอร์มากกว่า GCN จึงเสี่ยง overfit กว่า ควรรัน Const-GAT หรือ GCN คู่กันทุกครั้งเพื่อดูว่า attention เพิ่มอะไรจริง (ข้อสังเกตของผู้ช่วย)
