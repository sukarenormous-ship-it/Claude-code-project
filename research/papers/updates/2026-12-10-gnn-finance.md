# อัปเดต 2026-12-10 — สายการเงินของ "ข่าวไหลตามเครือข่ายบริษัท" สู่ GNN ทำนายหุ้น

ช่วงที่ครอบคลุม: 2010 ถึง 2026 (เก็บย้อนหลังตามคำสั่ง ไม่ใช่รอบอัปเดตของใหม่) | แหล่งที่ดู: OpenAlex (search, cited-by ของ Feng et al.), arXiv API, การค้นเว็บ, GitHub (ผ่าน raw.githubusercontent.com) | ดูทั้งหมด 16 รายการ ทำการ์ด 6 รายการ

วัตถุประสงค์: เตรียมวัตถุดิบสำหรับบทในหนังสือที่ยืม graph neural network มาใช้กับการเทรด โดยไล่จากงานการเงินที่ใช้เครือข่ายระดับอุตสาหกรรม ไปถึง GNN รุ่นแรก และหาหลักฐานฝั่งคัดค้าน คำถามหลักที่ใช้อ่านทุกงาน: กราฟมาจากข้อมูลอะไร ประทับเวลาอย่างไร ทำนายอะไร ประเมินอย่างไร หักต้นทุนหรือไม่ และชนะ baseline ง่ายๆ หรือไม่

ไม่ได้ทำการ์ดซ้ำสำหรับงานที่มีอยู่แล้ว: [Cohen & Frazzini (2008)](../cards/2008-cohen-economic-links.md), [Ali & Hirshleifer (2020)](../cards/2020-ali-shared-analyst-coverage.md), [Pinchuk (2023)](../cards/2023-pinchuk-customer-momentum.md), [Zhu et al. (2026)](../cards/2026-zhu-graph-informed-deep-factor.md), [Huang et al. (2026)](../cards/2026-huang-llm-semantic-networks.md), [Yılkı (2026)](../cards/2026-yilki-supply-chain-text-embeddings.md) การ์ดพื้นฐานของ GCN, GAT, GraphSAGE และ MPNN ทำในรอบคู่ขนานแล้ว การ์ดรอบนี้ลิงก์ไปหา

## งานใหม่ที่ทำการ์ด

เรียงงานที่ต่างจากวิธีทั่วไปไว้บน

1. **StockGraphs** (GitHub `asif1424`, น่าจะปี 2026) โครงการส่วนบุคคลที่ทดสอบ GNN แบบไม่มีข้อมูลรั่ว มี **กราฟสุ่มเป็นตัวควบคุม** มี Ridge และ MLP เป็น baseline หักต้นทุน 10 bps และปรับนัยสำคัญด้วย Holm ผล: ไม่มี GNN ชนะ MLP ในการทำนายผลตอบแทนรายสัปดาห์ กราฟ correlation ไม่ดีกว่ากราฟสุ่ม และทุกกลยุทธ์มี Sharpe สุทธิราวศูนย์ ข้อจำกัดใหญ่คือกราฟหลักมาจากราคา ไม่ได้ทดสอบกราฟนอกราคา → [การ์ด](../cards/2026-asif1424-stockgraphs-null.md)
2. **Menzly & Ozbas (2010, JF)** ใช้ตาราง input-output ของ BEA (ฟรี) สร้างกราฟระดับอุตสาหกรรม พบการทำนายข้ามกันระหว่างอุตสาหกรรมซัพพลายเออร์–ลูกค้า และทดสอบกลไกด้วยจำนวนนักวิเคราะห์ ซึ่งงาน GNN ไม่มีใครทำ อ่านได้เฉพาะบทคัดย่อและ Internet Appendix → [การ์ด](../cards/2010-menzly-cross-predictability.md)
3. **Matsunaga, Suzumura, Takahashi (2019)** นำ TGC ของ Feng ไปใช้กับ Nikkei 225 บนกราฟซัพพลายเชนเชิงพาณิชย์ ทดสอบ rolling ราว 20 ปี: customer-of ช่วย แต่ 5 ใน 7 ชนิดความสัมพันธ์แพ้ LSTM ที่ไม่มีกราฟ และผลจางลงจาก 1 วันถึง 20 วัน → [การ์ด](../cards/2019-matsunaga-gnn-rolling-window.md)
4. **Kim et al. HATS (2019)** attention สองชั้นเลือกชนิดความสัมพันธ์ Wikidata ผู้เขียนพบเองว่าบางความสัมพันธ์ทำให้ผลแย่ลง และใน Table 3 LSTM ไม่มีกราฟได้ Sharpe สูงกว่า GCN, GCN-Top20 และ TGC มีเพียง HATS ที่ชนะ ไม่หักต้นทุน → [การ์ด](../cards/2019-kim-hats.md)
5. **Feng et al. (2019, TOIS)** ต้นทางของชุดข้อมูล NASDAQ/NYSE + Wikidata ที่งานรุ่นหลังใช้กันมาก ตัดต้นทุนทิ้งโดยตั้งใจ ใช้ Wikidata dump วันที่ 01/05/2018 ซึ่งหลังช่วงทดสอบ normalize ราคาด้วยค่าสูงสุดของทั้งช่วงรวมช่วงทดสอบ และบน NASDAQ กราฟอุตสาหกรรมทำให้ผลแย่กว่าแบบไม่มีกราฟ → [การ์ด](../cards/2019-feng-temporal-relational-ranking.md)
6. **Chen, Wei, Huang (2018, CIKM)** GCN บนกราฟการลงทุนระหว่างบริษัทจีน ฉบับเต็มเข้าไม่ได้ การ์ดใช้บทคัดย่อกับคำบรรยายจาก survey และจาก HATS → [การ์ด](../cards/2018-chen-corporation-gcn.md)

### ภาพรวมที่ได้สำหรับบทในหนังสือ

| งาน | กราฟมาจาก | ประทับเวลา | ทำนาย | ต้นทุน | ชนะ baseline ง่ายไหม |
|---|---|---|---|---|---|
| Menzly & Ozbas 2010 | input-output ของ BEA (อุตสาหกรรม) | ยังไม่ได้ตรวจ | ผลตอบแทนรายเดือน | ไม่หัก (เท่าที่เห็นใน IA) | คุม reversal, momentum, industry momentum แล้วยังมีนัยสำคัญ (Table IA.I) |
| Chen et al. 2018 | การลงทุนระหว่างบริษัท | ยังไม่ได้ตรวจ | ราคา/ทิศทาง | ยังไม่ได้ตรวจ | ยังไม่ได้ตรวจ |
| Feng et al. 2019 | อุตสาหกรรม NASDAQ + Wikidata | ภาพเดียว เก็บหลังช่วงทดสอบ | อันดับผลตอบแทน 1 วัน | ไม่หัก (ตั้งใจ) | NASDAQ-industry แพ้แบบไม่มีกราฟ, Top5 บน NYSE ใกล้ S&P 500 |
| Kim et al. 2019 | Wikidata 75 ชนิด | ไม่ระบุวันที่ | ขึ้น/ทรงตัว/ลง 1 วัน | ไม่กล่าวถึง | LSTM ชนะ GNN สามในสี่ตัวด้าน Sharpe |
| Matsunaga et al. 2019 | Nikkei Value Search (ซัพพลายเชน) | ไม่ระบุ | ผลตอบแทน 1 วัน | ไม่กล่าวถึง | 5 ใน 7 ความสัมพันธ์แพ้ LSTM |
| StockGraphs 2026 | correlation ของราคา (+ sector, สุ่ม) | สร้างใหม่ทุกเดือนจากอดีต | อันดับผลตอบแทน 5 วัน, volatility 20 วัน | 10 bps | ไม่มี GNN ชนะ MLP, Ridge ดีสุด, กราฟไม่ดีกว่ากราฟสุ่ม |

ข้อสังเกตข้ามงาน: งาน GNN ทั้งสามชิ้นจากสาย computer science (Feng, Kim, Matsunaga) **ไม่ได้อ้าง** Cohen & Frazzini หรือ Menzly & Ozbas เลย ทั้งที่ข้อค้นพบที่ดีที่สุดของ Matsunaga (customer-of) คือข้อค้นพบของสายการเงิน และไม่มีชิ้นไหนเทียบกับสัญญาณเส้นตรงแบบ "ผลตอบแทนถ่วงของเพื่อนบ้านเดือนก่อน" บนกราฟเดียวกัน

### หลักฐานฝั่งคัดค้าน / ทดสอบซ้ำ

- **ไม่พบงานวิชาการที่ผ่านการตรวจซึ่งทดสอบซ้ำ GNN ทำนายหุ้นแล้วพบว่าผลหายไป** ภายในเวลาของรอบนี้ สิ่งที่พบคือ:
  - StockGraphs (โครงการ GitHub ไม่ผ่านการตรวจ) ซึ่งทำการ์ดแล้ว
  - ข้อยอมรับภายในงานต้นทางเอง: Feng Table 6 (NASDAQ), HATS Section 5.2 และ Table 3, Matsunaga Table 4
  - Niu et al. (2024, ICAIF, arXiv 2410.07216) เสนอให้ประเมินคุณภาพกราฟแยกจากผลของ GNN เพราะ *"the evaluation of relationship graphs in these methods is often tied to the performance of neural network models on downstream tasks, leading to confusion and imprecision"* (บทคัดย่อ) จดเป็นงานที่รอทำการ์ด
- **คำค้นที่ลองแล้ว** (OpenAlex): "graph neural networks stock prediction benchmark simple baselines evaluation", "do graph neural networks really help stock prediction", "rethinking graph neural networks stock prediction", "relational stock prediction reproducibility", "stock prediction graph neural network transaction costs out-of-sample replication", "benchmark stock movement prediction deep learning critical evaluation", "graph neural network stock prediction look-ahead bias data leakage", "stock relation graph spurious improvement random graph ablation", "knowledge graph stock prediction overfitting evaluation pitfalls" · (arXiv API): `abs:stock AND abs:graph AND abs:"simple baseline"`, `abs:stock AND abs:"graph neural" AND abs:"transaction cost"`, `abs:stock AND abs:graph AND abs:"reproduc"`, `abs:"stock" AND abs:"graph neural network" AND abs:"fail"`, `abs:stock AND abs:"random graph" AND abs:"sector"`, `abs:stock AND abs:graph AND abs:"walk-forward"`, `abs:stock AND abs:"graph" AND abs:"point-in-time"`, `ti:"graph" AND ti:"stock" AND (ti:revisiting OR ti:rethinking OR ti:"really" OR ti:benchmark OR ti:critical)` · (เว็บ): สามคำค้นเรื่อง critical evaluation, replication ของ RSR และ leakage ใน benchmark ของ GNN หุ้น
- ช่องว่างที่ยังเปิด: ยังไม่มีงานที่ใช้โครงแบบ StockGraphs (กราฟสุ่มเป็นตัวควบคุม, baseline เส้นตรง, ต้นทุน) กับ **กราฟนอกราคาแบบประทับเวลา** เช่น ซัพพลายเชนจาก 10-K, 13F co-holding หรือ Wikidata ตามประวัติการแก้ไข

## ไอเดียใหม่รอบนี้

ยังไม่มี การ์ดทั้งหกยังไม่มีหัวข้อ "ไอเดียต่อยอด" สคริปต์ของ idea-lab จะเพิ่มภายหลังและบันทึกลง [สมุดไอเดีย](../../ideas.md)

## งานที่รอทำการ์ด

| ชื่องาน | ลิงก์ | หมายเหตุ |
|---|---|---|
| Evaluating Financial Relational Graphs: Interpretation Before Prediction (Niu, Lu, Dolphin, Potì, Dong 2024) | [arXiv 2410.07216](https://arxiv.org/abs/2410.07216) | ดาวน์โหลดฉบับเต็มแล้วแต่ยังไม่ได้อ่านละเอียด เสนอชุดข้อมูล SPNews และวิธีประเมินกราฟแยกจาก GNN |
| Exploiting Supply Chain Interdependencies for Stock Return Prediction: A Full-State Graph Convolutional LSTM (Liu 2023) | [arXiv 2303.09406](https://arxiv.org/abs/2303.09406) | กราฟซัพพลายเชนจาก LSEG บน Eurostoxx 600 และ S&P 500 รายงาน Sharpe ของพอร์ต ดาวน์โหลดแล้วยังไม่ได้อ่าน |
| Graph Neural Networks in Asset and Investment Management: An Overview for Practitioners (Antulov-Fantulin & Kolm 2026, JPM) | [W7167843337](https://openalex.org/W7167843337) | บทคัดย่อของฉบับ Snapshot ที่สรุปงานนี้ (W7204894113) เขียนว่าคุณค่าในทางปฏิบัติ *"depends on economically meanin"* (ข้อความถูกตัดใน OpenAlex) ติด paywall |
| Graph Neural Networks for Asset Management (Pacreau, Lezmi, Xu 2021) | [W4210440544](https://openalex.org/W4210440544) | SSRN 3976168 การค้นเว็บสรุปว่าทดสอบต้นทุน 5 และ 20 bps (จากแหล่งทุติยภูมิ ยังไม่ได้ตรวจ) SSRN ตอบ 403 |
| Leveraging Inter-firm Networks to Predict Stock Price Movements (Osorio Rios, Zhao, Street, Blackhurst 2021) | [W3140568407](https://openalex.org/W3140568407) | เครือข่ายซัพพลายเชน มีวิทยานิพนธ์ University of Iowa คู่กัน (W4250381477) |
| Multi-Graph Convolutional Network for Relationship-Driven Stock Movement Prediction (Ye et al. 2021) | [arXiv 2005.04955](https://arxiv.org/abs/2005.04955) | กราฟการถือหุ้น อุตสาหกรรม และหัวข้อข่าว ในตลาดจีน |
| Feedback loops in industry trade networks and the term structure of momentum profits (JFE 2021) | [W3158256738](https://openalex.org/W3158256738) | สายต่อของ Menzly & Ozbas บนเครือข่ายการค้าระหว่างอุตสาหกรรม |

## งานที่ข้าม

| ชื่องาน | ลิงก์ | เหตุผลที่ข้าม |
|---|---|---|
| Methods for Acquiring and Incorporating Knowledge into Stock Price Prediction: A Survey (Wang et al. 2023) | [arXiv 2308.04947](https://arxiv.org/abs/2308.04947) | เป็น survey ไม่ได้เสนอผลใหม่ ใช้เป็นแหล่งทุติยภูมิของการ์ด Chen et al. แทน |
| gnn-stocks: A leakage-free GNN cross-section benchmark (GitHub `mfzhang`) | [GitHub](https://github.com/mfzhang/20260825-gnn-stocks) | ตัวเลขที่ส่งมากับ repository มาจากข้อมูลสังเคราะห์ 40 หุ้น ผู้เขียนเตือนเองว่า *"do not read it as a generic claim"* จึงไม่ได้ตอบว่ากราฟช่วยในตลาดจริงหรือไม่ |
| Structure Over Signal: A Globalized Approach to Multi-relational GNNs for Stock Prediction (Li, Abil, Oda 2025) | [arXiv 2510.10775](https://arxiv.org/abs/2510.10775) | เน้นสถาปัตยกรรมที่ส่ง shock มหภาคผ่านโหนด sector ไม่ได้ทดสอบว่าความสัมพันธ์นอกราคาเพิ่มข้อมูลหรือไม่ |

## แหล่งที่เข้าไม่ได้ในรอบนี้

- **ACM Digital Library (403):** ฉบับเต็มของ Chen, Wei, Huang (CIKM 2018) Unpaywall และ Semantic Scholar ระบุว่าเป็น closed access
- **SSRN (403):** Menzly & Ozbas ฉบับ working paper (SSRN 989080, 517822) และ Pacreau et al. (SSRN 3976168)
- **Wiley (paywall):** Menzly & Ozbas ฉบับเต็มใน Journal of Finance ได้เพียง Internet Appendix จาก afajof.org
- **GitHub API (403 สำหรับ repository ที่ไม่ได้ผูกกับ session):** อ่าน README และไฟล์ของ StockGraphs ผ่าน raw.githubusercontent.com ได้ แต่ตรวจวันที่สร้างและประวัติ commit ไม่ได้
- **Journal of Portfolio Management:** ติด paywall
