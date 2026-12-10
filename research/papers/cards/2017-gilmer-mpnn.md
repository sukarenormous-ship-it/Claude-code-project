# Neural Message Passing for Quantum Chemistry (MPNN)

- **ผู้เขียน:** Justin Gilmer, Samuel S. Schoenholz, Patrick F. Riley, Oriol Vinyals, George E. Dahl (Google Brain, Google, Google DeepMind)
- **ปีและที่เผยแพร่:** Proceedings of the 34th International Conference on Machine Learning (ICML 2017), Sydney, PMLR 70 · arXiv 1704.01212 ส่งครั้งแรกเมษายน 2017 ฉบับที่อ่านคือ v2 (12 มิ.ย. 2017) หมวด cs.LG · OpenAlex W2606780347
- **ลิงก์:** https://arxiv.org/abs/1704.01212
- **ประเภท:** งานจากสาขาอื่น (เคมีเชิงคำนวณ / machine learning บนกราฟ)
- **ตอบคำถามใน watchlist:** Q4 และใช้เป็นเครื่องมือของ Q1
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้วสำหรับเนื้อหาหลัก (หัวข้อ 1–9, ตาราง 2–4) ยังไม่ได้อ่าน supplementary material ท้ายไฟล์ ซึ่งมีที่มาของสูตรโมเดลเดิมแต่ละตัวและ error ratio รายเป้า งานไม่มีเลขหน้าพิมพ์ เลขหน้าในการ์ดคือหน้าของไฟล์ PDF
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
**โจทย์เดิม:** นักเคมีที่ค้นยาและวัสดุต้องรู้สมบัติเชิงควอนตัมของโมเลกุล ซึ่งคำนวณด้วย DFT ที่ช้ามาก *"to run the DFT calculation on a single 9 heavy atom molecule in QM9 takes around an hour on a single core"* (หัวข้อ 3 หน้า 4) ผู้เขียนต้องการ neural network ที่ทายสมบัติเหล่านี้จากกราฟของโมเลกุลได้ตรงพอ ซึ่งเร็วกว่า DFT *"300k times faster"* (footnote 1 หน้า 2)

งานนี้ไม่ได้เริ่มจากโมเดลใหม่ แต่ *"reformulate existing models into a single common framework we call Message Passing Neural Networks (MPNNs) and explore additional novel variations within this framework"* (บทคัดย่อ) แล้วหารุ่นที่ดีที่สุดสำหรับ QM9 ได้ผลดีที่สุดในขณะนั้นทั้ง 13 เป้า และถึง chemical accuracy 11 จาก 13 เป้า (หน้า 2 และ 7)

## ทำที่ไหน
- QM9: โมเลกุลอินทรีย์ที่มี H, C, O, N, F และอะตอมหนักไม่เกิน 9 ตัว ราว 134k โมเลกุลตามหัวข้อ 4 (หน้า 4) และ 130,462 โมเลกุลตามหัวข้อการฝึก (หน้า 7) แต่ละโมเลกุลมีสมบัติ 13 ค่าที่คำนวณด้วย DFT (เช่น พลังงาน atomization, HOMO, LUMO, gap, dipole moment) เป็น 13 งาน regression
- แบ่งแบบสุ่ม validation 10,000 test 10,000 ที่เหลือฝึก (หน้า 7) ชุดข้อมูลเปิดให้ใช้ฟรี
- เป้าเป็นระดับทั้งกราฟ (หนึ่งค่าต่อโมเลกุล) ไม่ใช่ระดับโหนด

## ทำอย่างไร
- **กรอบสองช่วง** (หัวข้อ 2 หน้า 2):
  - ช่วงส่งข้อความ T รอบ: `m_v^(t+1) = Σ_{w ∈ N(v)} M_t(h_v^t, h_w^t, e_vw)` (สมการ 1) แล้ว `h_v^(t+1) = U_t(h_v^t, m_v^(t+1))` (สมการ 2)
  - ช่วงอ่านผล: `ŷ = R({h_v^T | v ∈ G})` (สมการ 3) R ต้องไม่ขึ้นกับลำดับของโหนด
  - ภาษาง่าย: แต่ละรอบ เพื่อนบ้านทุกตัว "ส่งข้อความ" ไปหาโหนดหนึ่ง ข้อความขึ้นกับสถานะของผู้ส่ง ผู้รับ และ "ชนิดของเส้น" (เช่น พันธะเดี่ยวหรือคู่ และระยะห่าง) ผู้รับบวกข้อความทั้งหมดเข้าด้วยกัน แล้วอัปเดตสถานะตัวเอง ครบ T รอบแล้วอ่านทั้งกราฟออกมาเป็นค่าเดียว
- **รวมโมเดลเดิมเป็นสูตรเดียว:** *"There are at least eight notable examples of models from the literature that we can describe using our Message Passing Neural Networks (MPNN) framework."* (หน้า 2) รวมถึง [GCN](2017-kipf-gcn.md) ซึ่งเขียนได้เป็น `M_t(h_v, h_w) = c_vw h_w` โดย `c_vw = (deg(v) deg(w))^(−1/2) A_vw` และ `U = ReLU(W m)` (หน้า 3)
- **รุ่นที่ดีที่สุด** (หน้า 5 และ 7): edge network `M(h_v, h_w, e_vw) = A(e_vw) h_w` ซึ่ง A(·) เป็น neural network ที่แปลง vector ของเส้นเป็นเมทริกซ์ d×d ใช้ GRU เป็นตัวอัปเดต ใช้ set2set เป็น readout ใส่อะตอมไฮโดรเจนเป็นโหนด และ ensemble 5 โมเดล
- **ให้ข้อมูลเดินไกล** (หัวข้อ 5.2 หน้า 5–6): เพิ่ม "virtual edge" ระหว่างคู่ที่ไม่ได้เชื่อมกัน หรือเพิ่ม "master node" ที่เชื่อมทุกโหนด *"The master node serves as a global scratch space that each node both reads from and writes to in every step of message passing."*
- **Towers** (หัวข้อ 5.4 หน้า 6): แบ่ง embedding ขนาด d เป็น k ชิ้นแล้วส่งข้อความแยกกัน เพื่อลดต้นทุน

## ต่างจากวิธีทั่วไปตรงไหน
- เป็นงาน "จัดระเบียบ" ทำให้เห็นว่า GCN, GG-NN, Interaction Networks และอื่นๆ เป็นสูตรเดียวกันที่ต่างแค่ M, U และ R ผู้เขียนเสนอให้ชุมชน *"push this general approach as far as possible on practically important graph problems and only suggest new variations that are well motivated by applications"* (หน้า 2)
- เส้นมี feature เป็น vector (ชนิดพันธะ ระยะห่าง) ซึ่ง GCN และ GAT ต้นฉบับไม่รองรับ
- ทายระดับทั้งกราฟ ไม่ใช่ระดับโหนด
- เลิกใช้ feature ที่นักเคมีออกแบบเอง (Coulomb matrix, Bag of Bonds, ECFP4) ให้โมเดลเรียนจากกราฟตรงๆ

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)

- [I-133](../../ideas.md#i-133) ข้อความที่ขึ้นกับชนิดเส้นแบบ MPNN: wallet ร่วมที่เป็นคนจริงส่งสัญญาณนำ ส่วน wallet ร่วมที่เป็น contract หรือ exchange ไม่ส่ง · ข้อมูลเดิม กลไกใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด
- [I-134](../../ideas.md#i-134) master node เป็นพื้นที่ร่วมของตลาด: แยกส่วนที่เหรียญขยับเพราะเงินเข้าออกทั้งตลาดผ่าน ETF และ stablecoin ออกจากส่วนที่มาจากเพื่อนบ้าน แล้วเทรดเฉพาะส่วนหลัง · รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน · สถานะ: เปิด
- [I-135](../../ideas.md#i-135) บทเรียนเรื่อง feature ที่อาจมาจากกระบวนการเดียวกับเป้าใน MPNN: ตรวจว่าผลของกราฟผู้ถือมาจาก snapshot ที่เก็บหลังราคาขยับแค่ไหน และใช้เส้นที่เกิดหลังราคาขยับเป็นสัญญาณกลับตัว · ข้อจำกัดเป็นไอเดีย, ข้อขัดแย้งเป็นการทดสอบ, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
- **Table 2 (หน้า 7):** รายงานเป็นอัตราส่วน MAE ต่อ chemical accuracy (ต่ำกว่า 1 คือถึง chemical accuracy) ค่าเฉลี่ย 13 เป้า: enn-s2s 0.68, ensemble 5 ตัว 0.52 เทียบ feature ที่ออกแบบเองดีที่สุด HDAD 1.35, GG-NN 1.36 และ Molecular Graph Convolutions (GC) 2.59 เป้าที่ enn-s2s ยังไม่ถึงคือ gap (1.60) และ ZPVE (1.27) ensemble ก็ยังไม่ถึง (1.23 และ 1.10)
- **Table 3 (หน้า 8) ไม่ใช้ตำแหน่งอะตอม:** GG-NN 3.47, + virtual edge 2.90, + master node 2.62, + set2set 2.57 ผู้เขียนสรุปว่า *"augmenting the MPNN with some means of capturing long range interactions between nodes in the graph greatly improves performance"* (หน้า 7)
- **ผู้เขียนเตือนเรื่อง feature ที่รั่วจากเป้า:** การทดลองใน Table 3 และ 4 ใส่ partial charge เป็น input *"This feature is an output of the DFT calculation and thus could not be used in an applied setting. The state of art numbers we report in table 2 do not use this feature."* (หน้า 7)
- ฝึกหนึ่งโมเดลต่อเป้าดีกว่าฝึกรวม 13 เป้า *"In some cases the improvement was up to 40%."* (หน้า 7) และ edge network ดีกว่า pair message (error ratio เฉลี่ย 1.53 เทียบ 3.98 ตอนฝึกรวม หน้า 8)
- **ข้อจำกัดที่ผู้เขียนเขียนเอง:**
  - *"One downside of all of these approaches is computation time."* (หัวข้อ 2.1 หน้า 4)
  - *"a single step of the message passing phase for a dense graph requires O(n²d²) floating point multiplications"* (หัวข้อ 5.4 หน้า 6)
  - *"The towers variation makes these models more scalable, but additional improvements will be needed to scale to much larger graphs."* และงานในอนาคตคือ *"design MPNNs that can generalize effectively to larger graphs than those appearing in the training set"* (หัวข้อ 9 หน้า 8)
  - การใช้ตำแหน่งอะตอมสร้างกราฟแบบเชื่อมทุกคู่ จำนวนข้อความขาเข้าจึงขึ้นกับจำนวนโหนด ผู้เขียนเสนอว่า *"adding an attention mechanism over the incoming message vectors could be an interesting direction to explore"* (หน้า 8)
- **ความต่างจากที่เล่ากันทั่วไป:** มักเล่าว่า "message passing" เริ่มจากงานนี้ แต่งานนี้บอกเองว่าเป็นการรวมโมเดลอย่างน้อยแปดตัวที่มีอยู่แล้ว และ Scarselli et al. (2009) มีการส่งข้อความบนกราฟจนลู่เข้ามาก่อน (หัวข้อ 3 หน้า 4) [GraphSAGE](2017-hamilton-graphsage.md) และ [GAT](2018-velickovic-gat.md) ที่ออกตามมาไม่ได้อ้างงานนี้ (ตรวจรายการอ้างอิงแล้ว) คำว่า message passing ถูกใช้เป็นร่มของทั้งตระกูลภายหลัง (จากความจำ ยังไม่ได้ตรวจว่าใครเริ่มใช้ในความหมายนั้น)

## สายที่มา
- **ต่อยอดจาก:** GG-NN ของ Li et al. (2016) ซึ่งเป็นจุดตั้งต้นของการทดลอง (หัวข้อ 5 หน้า 5), Duvenaud et al. (2015), Interaction Networks ของ Battaglia et al. (2016), Kearnes et al. (2016), Schütt et al. (2017, DTNN) และสาย Laplacian ของ Bruna, Defferrard และ [Kipf & Welling](2017-kipf-gcn.md) (หน้า 2–3)
- ข้อเสนอเรื่อง attention บนข้อความขาเข้า (หน้า 8) ตรงกับสิ่งที่ [GAT](2018-velickovic-gat.md) ทำ แต่ GAT ไม่ได้อ้างงานนี้ (ข้อสังเกตของผู้ช่วย)

## แปลงเป็นการเทรดได้ไหม
งานไม่เกี่ยวกับตลาด (ทั้งหัวข้อนี้เป็นข้อสังเกตหรือสมมติฐานของผู้ช่วย):
- **ข้อความขึ้นกับชนิดของเส้น:** กราฟการเงินมีเส้นหลายชนิดพร้อมกัน (ลูกค้า ซัพพลายเออร์ คู่แข่ง ถือร่วม นักวิเคราะห์ร่วม) edge network ให้แต่ละชนิดส่งข้อความต่างกัน ซึ่งตรงกับข้อค้นพบใน [Huang & Fan](2026-huang-llm-semantic-networks.md) ว่าการแยกเส้นคู่แข่งออกสำคัญ (ตามการ์ดนั้น)
- **ทายระดับทั้งกราฟ:** โครงเดียวกันใช้สรุป "ทั้งตะกร้า" เป็นค่าเดียวได้ เช่น ความเสี่ยงของทั้งธีมหรือทั้งห่วงโซ่อุปทาน (สมมติฐาน)
- **Master node** คือโหนดตลาดที่ทุกหุ้นอ่านและเขียน ทำหน้าที่คล้ายปัจจัยตลาดในกราฟ (สมมติฐาน)

## ช่องว่างสำหรับรายย่อย
- คำเตือนเรื่อง partial charge เป็นแบบอย่างของการตรวจ look-ahead ที่ยกมาใช้ตรงๆ: feature ใดที่คำนวณจากสิ่งที่จะทาย หรือรู้หลังวันตัดสินใจ ต้องถูกตัดออกก่อนรายงานผล (ข้อสังเกตของผู้ช่วย)
- ต้นทุน O(n²d²) ต่อรอบในกราฟหนาแน่นไม่เป็นปัญหาที่ระดับหุ้นหลักร้อยถึงพันตัว (ข้อสังเกตของผู้ช่วย)
- ผู้เขียนพบว่าฝึกหนึ่งโมเดลต่อเป้าดีกว่าฝึกรวม ข้อนี้อาจใช้กับการทายหลายช่วงเวลา (1 วัน, 5 วัน, 20 วัน) ได้ แต่ต้องทดสอบเอง (สมมติฐาน)
