# Semi-Supervised Classification with Graph Convolutional Networks (GCN)

- **ผู้เขียน:** Thomas N. Kipf, Max Welling (University of Amsterdam; Welling สังกัด CIFAR ด้วย)
- **ปีและที่เผยแพร่:** ICLR 2017 (conference paper) · arXiv 1609.02907 ส่งครั้งแรกกันยายน 2016 ฉบับที่อ่านคือ v4 (22 ก.พ. 2017) หมวด cs.LG · OpenAlex W2519887557
- **ลิงก์:** https://arxiv.org/abs/1609.02907
- **ประเภท:** งานจากสาขาอื่น (machine learning บนกราฟ)
- **ตอบคำถามใน watchlist:** Q4 (คำค้น "graph neural network cross-stock predictability") และใช้เป็นเครื่องมือของ Q1
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (หัวข้อ 1–8, ตาราง 1–3, ภาคผนวก A และ B, รายการอ้างอิง) เลขหน้าคือเลขที่พิมพ์ท้ายหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** *"We consider the problem of classifying nodes (such as documents) in a graph (such as a citation network), where labels are only available for a small subset of nodes."* (หัวข้อ 1 หน้า 1) ตัวอย่างในงาน: Cora มีบทความ 2,708 ชิ้นที่อ้างอิงกัน ให้ป้ายหมวดแค่ 20 ชิ้นต่อหมวด แล้วต้องทายหมวดของที่เหลือ

งานเสนอชั้น neural network ที่ให้แต่ละโหนดรวม feature ของตัวเองกับเพื่อนบ้าน โดยถ่วงด้วย adjacency ที่ normalize ตาม degree ซ้อนสองชั้น แล้วฝึกด้วย loss บนโหนดที่มีป้ายเท่านั้น ได้ accuracy 81.5% บน Cora 70.3% บน Citeseer และ 79.0% บน Pubmed (Table 2 หน้า 7)

## ทำที่ไหน
Table 1 (หน้า 5) ซึ่งผู้เขียนระบุว่าเป็นสถิติตาม Yang et al. (2016):

| ชุดข้อมูล | ชนิด | โหนด | เส้น | คลาส | feature | label rate |
|---|---|---|---|---|---|---|
| Citeseer | citation network | 3,327 | 4,732 | 6 | 3,703 | 0.036 |
| Cora | citation network | 2,708 | 5,429 | 7 | 1,433 | 0.052 |
| Pubmed | citation network | 19,717 | 44,338 | 3 | 500 | 0.003 |
| NELL | knowledge graph | 65,755 | 266,144 | 210 | 5,414 | 0.001 |

- โหนดคือเอกสาร feature คือ bag-of-words แบบ sparse เส้นคือการอ้างอิง ซึ่งผู้เขียนทำเป็นเส้นไม่มีทิศและสมมาตร (หน้า 6)
- *"For training, we only use 20 labels per class, but all feature vectors."* (หน้า 6) ทดสอบบน 1,000 โหนด validation 500 โหนด (หัวข้อ 5.2 หน้า 6)
- ชุดข้อมูลทั้งหมดเปิดให้ใช้ฟรี ผู้เขียนเผยแพร่โค้ดที่ github.com/tkipf/gcn (หน้า 4)

## ทำอย่างไร
- **กฎของหนึ่งชั้น** (สมการ 2 หน้า 2): `H^(l+1) = σ( D̃^(−1/2) Ã D̃^(−1/2) H^(l) W^(l) )` โดย `Ã = A + I` คือ adjacency ที่เพิ่มเส้นวนเข้าตัวเอง และ D̃ คือ degree ของ Ã
- **เขียนทีละโหนด** (ภาคผนวก A สมการ 12 หน้า 11 เมื่อเลือก c_ij = √(d_i d_j)):
  `h_i ใหม่ = σ( Σ_{j ∈ เพื่อนบ้านของ i รวมตัวเอง} (1 / √(d_i · d_j)) · h_j · W )`
  - ภาษาง่าย: แต่ละโหนดเอา feature ของตัวเองและของเพื่อนบ้านมาบวกกันแบบถ่วงน้ำหนัก เพื่อนบ้านที่มีเพื่อนเยอะ (degree สูง) ได้น้ำหนักน้อยลง แล้วคูณด้วยเมทริกซ์ W ตัวเดียวที่ทุกโหนดใช้ร่วมกัน แล้วผ่าน ReLU
- **ซ้อนสองชั้น** (สมการ 9 หน้า 3): `Z = softmax( Â · ReLU(Â X W⁽⁰⁾) · W⁽¹⁾ )` สองชั้นทำให้แต่ละโหนดเห็นถึงเพื่อนของเพื่อน
- **Loss:** cross-entropy เฉพาะโหนดที่มีป้าย (สมการ 10 หน้า 4) แต่เพราะโมเดลมี A อยู่ข้างใน gradient จึงไหลไปถึง feature ของโหนดที่ไม่มีป้ายด้วย ฝึกแบบ full-batch *"which is a viable option as long as datasets fit in memory"* (หน้า 4)
- **ที่มาของสูตร** (หัวข้อ 2.2 หน้า 2–3): ประมาณ spectral graph convolution ด้วย Chebyshev อันดับหนึ่ง (K = 1) และ λ_max ≈ 2 ได้ตัวกรอง `θ(I + D^(−1/2) A D^(−1/2))` ซึ่งมี eigenvalue ในช่วง [0, 2] *"Repeated application of this operator can therefore lead to numerical instabilities and exploding/vanishing gradients"* ผู้เขียนจึงใช้ "renormalization trick" เปลี่ยนเป็น D̃^(−1/2) Ã D̃^(−1/2) (หน้า 3)
- **อีกมุมหนึ่ง** (ภาคผนวก A หน้า 11): GCN เป็น *"a differentiable and parameterized generalization of the 1-dim Weisfeiler-Lehman algorithm on graphs"* และแม้น้ำหนักสุ่มที่ยังไม่ฝึก GCN สามชั้นก็แยกกลุ่มใน karate club network ได้ (ภาคผนวก A.1 หน้า 11–12)
- **ตั้งค่า:** dropout 0.5, L2 5·10⁻⁴, hidden 16 หน่วย, Adam learning rate 0.01, สูงสุด 200 epoch, early stopping หน้าต่าง 10 (หน้า 6–7) ปรับ hyperparameter บน Cora อย่างเดียวแล้วใช้ค่าเดียวกันกับ Citeseer และ Pubmed (หน้า 6)

## ต่างจากวิธีทั่วไปตรงไหน
- สายก่อนหน้า ([label propagation](2002-zhu-label-propagation.md), manifold regularization) ใส่กราฟเป็นเทอม regularization ใน loss ผู้เขียนชี้ว่าแบบนั้น *"relies on the assumption that connected nodes in the graph are likely to share the same label. This assumption, however, might restrict modeling capacity, as graph edges need not necessarily encode node similarity, but could contain additional information."* (หัวข้อ 1 หน้า 1) GCN ใส่ adjacency เข้าไปในตัวโมเดล f(X, A) แทน
- ใช้ทั้ง feature ของโหนดและโครงสร้างกราฟในขั้นเดียว ต่างจาก label propagation ที่ใช้แค่กราฟกับป้าย และต่างจาก MLP ที่ใช้แค่ feature
- ผู้เขียนบอกว่าการส่ง feature จากเพื่อนบ้านทุกชั้นดีกว่าวิธีอย่าง ICA *"where only label information is aggregated"* (หัวข้อ 7.1 หน้า 8)

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-124](../../ideas.md#i-124) เพื่อนบ้านที่มีเพื่อนน้อยส่งสัญญาณแรงกว่า: ใช้การถ่วง 1/√(d_i d_j) ของ GCN แยกสัญญาณจากเหรียญเฉพาะกลุ่มออกจากเหรียญ hub บนกราฟผู้ถือ · ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-125](../../ideas.md#i-125) ข่าวเดินทีละขั้น: เพื่อนของเพื่อนตามช้ากว่าเพื่อนตรง วัดความเร็วการกระจายข้อมูลด้วยจำนวนขั้นแบบชั้นของ GCN · เปลี่ยนกรอบเวลา, ข้อมูลเดิม กลไกใหม่, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-126](../../ideas.md#i-126) GCN ที่ยังไม่ฝึกเป็นตัวจัดกลุ่ม: คู่เหรียญในกลุ่มเดียวกันจาก embedding น้ำหนักสุ่มที่ราคาแยกกัน บรรจบใน 2–15 วัน · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, สลับตลาด · สถานะ: เปิด

## ผลและข้อจำกัด
- **Table 2 (หน้า 7) accuracy (%):**

  | วิธี | Citeseer | Cora | Pubmed | NELL |
  |---|---|---|---|---|
  | LP (Zhu et al. 2003) | 45.3 | 68.0 | 63.0 | 26.5 |
  | DeepWalk | 43.2 | 67.2 | 65.3 | 58.1 |
  | ICA | 69.1 | 75.1 | 73.9 | 23.1 |
  | Planetoid* | 64.7 | 75.7 | 77.2 | 61.9 |
  | GCN | 70.3 | 81.5 | 79.0 | 66.0 |
  | GCN (split สุ่ม 10 ชุด) | 67.9 ± 0.5 | 80.1 ± 0.5 | 78.9 ± 0.7 | 58.4 ± 1.7 |

  ตัวเลข baseline ทุกตัวยกเว้น ICA *"are taken from the Planetoid paper"* (หน้า 7) ไม่ได้รันใหม่ ผล GCN บน split สุ่มต่ำกว่า split มาตรฐานทุกชุด โดยเฉพาะ NELL (66.0 เทียบ 58.4)
- **ส่วนที่มาจากกราฟ** (Table 3 หน้า 7): MLP ที่ไม่ใช้กราฟได้ 46.5 / 55.1 / 71.4 (Citeseer / Cora / Pubmed) เทียบ GCN 70.3 / 81.5 / 79.0 กราฟช่วย Cora มากที่สุด (+26.4 จุด) และ Pubmed น้อยที่สุด (+7.6 จุด)
- **ความลึก** (ภาคผนวก B หน้า 14): *"For the datasets considered here, best results are obtained with a 2- or 3-layer model. We observe that for models deeper than 7 layers, training without the use of residual connections can become difficult, as the effective context size for each node increases by the size of its Kth-order neighborhood (for a model with K layers) with each additional layer. Furthermore, overfitting can become an issue as the number of parameters increases with model depth."*
- **ข้อจำกัดที่ผู้เขียนเขียนเอง** (หัวข้อ 7.2 หน้า 8–9):
  - หน่วยความจำของ full-batch โตตามขนาดข้อมูล mini-batch ต้องเก็บเพื่อนบ้าน K ชั้นของทุกโหนดใน batch
  - *"Our framework currently does not naturally support edge features and is limited to undirected graphs (weighted or unweighted)."*
  - *"we implicitly assume locality (dependence on the Kth-order neighborhood for a GCN with K layers) and equal importance of self-connections vs. edges to neighboring nodes"* เสนอ `Ã = A + λI` ให้เรียน λ ได้
- **Transductive:** ผู้เขียนเขียนเองว่า *"we consider here the task of transductive node classification within networks of significantly larger scale"* (หัวข้อ 4.2 หน้า 5) ตอนฝึกต้องมีกราฟทั้งหมดและ feature ของทุกโหนด [GraphSAGE](2017-hamilton-graphsage.md) วิจารณ์ข้อนี้ว่า *"the exact algorithm requires that the full graph Laplacian is known during training"* (GraphSAGE หน้า 3)
- **ความต่างจากที่เล่ากันทั่วไป:**
  - คำว่า "over-smoothing" และ "homophily" ไม่ปรากฏในงานนี้ (ค้นทั้งไฟล์แล้ว) ปัญหาของชั้นลึกในงานนี้ถูกอธิบายว่าเป็นความยากในการฝึกและ overfitting (ภาคผนวก B) คำว่า over-smoothing มาจากงานรุ่นหลัง (จากความจำ ยังไม่ได้ตรวจ: Li, Han & Wu 2018)
  - ผู้เขียนวิจารณ์สมมติฐาน "โหนดที่เชื่อมกันมีป้ายเดียวกัน" ของวิธี regularization แต่ GCN เองก็ยังเฉลี่ยเพื่อนบ้านเข้าหากัน การทดลองทั้งหมดอยู่บนกราฟการอ้างอิงที่บทความเชื่อมกันมักอยู่หมวดเดียวกัน งานไม่ได้ทดสอบกราฟที่เส้นเชื่อมหมายถึงความต่าง (ข้อสังเกตของผู้ช่วย)

## สายที่มา
- **ต่อยอดจาก:** spectral graph CNN ของ Bruna et al. (2014) และ Chebyshev filter ของ Defferrard et al. (2016) ผู้เขียนเขียนว่าตัดทอนสองงานนี้ให้ง่ายขึ้นสำหรับกราฟใหญ่ (หัวข้อ 4.2 หน้า 5) สาย graph-based semi-supervised learning: [label propagation](2002-zhu-label-propagation.md) (อ้างฉบับ ICML 2003 ของ Zhu, Ghahramani & Lafferty), DeepWalk, Planetoid และ GNN แบบ recurrent ของ Gori et al. (2005) กับ Scarselli et al. (2009)
- **ผู้ต่อยอดที่ตรวจในข้อความแล้ว:**
  - [GraphSAGE](2017-hamilton-graphsage.md): mean aggregator *"is nearly equivalent to the convolutional propagation rule used in the transductive GCN framework"* (GraphSAGE หน้า 5)
  - [GAT](2018-velickovic-gat.md): ใช้ GCN เป็น baseline หลัก และ Const-GAT (น้ำหนักเพื่อนบ้านเท่ากัน) ถูกเรียกว่า "GCN-like inductive operator" (GAT หน้า 8)
  - [MPNN](2017-gilmer-mpnn.md): เขียน GCN ใหม่เป็น message function `M = c_vw h_w` โดย `c_vw = (deg(v) deg(w))^(−1/2) A_vw` (MPNN หน้า 3)
- งานการเงินในชุดการ์ดที่ใช้แนวคิดเดียวกัน: [Zhu et al. 2026 GIDF](2026-zhu-graph-informed-deep-factor.md) ใช้ graph attention ไม่ใช่ GCN และ [Yılkı 2026](2026-yilki-supply-chain-text-embeddings.md) ใช้การเฉลี่ยเพื่อนบ้านแบบไม่ฝึก (ตามการ์ดทั้งสอง)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด (ทั้งหัวข้อนี้เป็นข้อสังเกตของผู้ช่วย):
- **โครงตรงตัว:** โหนดคือหุ้นหรือเหรียญ feature X คือลักษณะรายตัว (momentum, ขนาด, embedding ของ 10-K) A คือกราฟความสัมพันธ์ (ซัพพลายเชน การถือร่วม นักวิเคราะห์ร่วม) เป้าหมายคือผลตอบแทนข้างหน้า หนึ่งชั้นของ GCN คือ "feature ของหุ้นผสมกับค่าเฉลี่ยของเพื่อนบ้านที่ normalize ด้วย degree" ซึ่งเป็นตัวแปร "ผลตอบแทนของเพื่อนบ้าน" ในสาย momentum spillover ในรูปที่ฝึกน้ำหนักได้
- **ต่างจากโจทย์เดิมตรงป้าย:** ใน Cora ป้ายคือหมวดของบทความ ซึ่งคงที่และไม่มี noise ในตลาดป้ายคือผลตอบแทนข้างหน้า ซึ่ง noise สูงกว่ามาก
- **ใช้ Table 3 เป็นแบบการทดสอบ:** เทียบกับ MLP ที่ใช้ feature เดียวกันแต่ไม่มีกราฟเสมอ ถ้าส่วนต่างเล็ก กราฟไม่ได้ช่วย [GIDF](2026-zhu-graph-informed-deep-factor.md) ทำแบบเดียวกันด้วยกราฟ identity และพบว่า PnL ของสองแบบสัมพันธ์กันราว 0.96 (ตามการ์ดนั้น)

## ช่องว่างสำหรับรายย่อย
- จำนวนหุ้นในตลาดหนึ่ง (ไม่กี่ร้อยถึงไม่กี่พันตัว) เล็กกว่า Pubmed มาก ฝึกแบบ full-batch บน CPU ได้ ผู้เขียนวัดเวลาบนกราฟสุ่มถึงราว 10 ล้านเส้น (Figure 2 หน้า 8)
- GCN ต้นฉบับรองรับแค่กราฟไม่มีทิศ (หน้า 8) กราฟลูกค้า–ซัพพลายเออร์มีทิศ ถ้าทำให้สมมาตร ทิศของการส่งผ่านจะหายไป (ข้อสังเกตของผู้ช่วย)
- เป็น transductive จึงต้องฝึกใหม่ทุกครั้งที่กราฟเปลี่ยน และกราฟที่ใช้ในแต่ละช่วงต้องสร้างจากข้อมูลที่รู้แล้ว ณ เวลานั้น (ข้อสังเกตของผู้ช่วย)
- ผู้เขียนเองชี้ว่าเส้น *"need not necessarily encode node similarity"* (หน้า 1) แต่กลไกเฉลี่ยของ GCN ยังดึงเพื่อนบ้านให้คล้ายกัน ในกราฟคู่แข่งที่หุ้นอาจเคลื่อนสวนกัน ต้องทดสอบก่อนว่ากราฟนั้นเป็นแบบ "เชื่อมแล้วคล้าย" หรือไม่ (ข้อสังเกตของผู้ช่วย)
