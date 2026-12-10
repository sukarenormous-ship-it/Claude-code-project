# สมุดไอเดีย

ไอเดียที่รอทดสอบ กำลังทดสอบ และทดสอบแล้ว ขั้นตอนอยู่ในสกิล `.claude/skills/idea-lab/SKILL.md`

ไอเดียในสมุดนี้เขียนแบบเปิดรับก่อน และยังไม่ได้ตรวจ จะถูกตัดสินหลังการทดสอบเท่านั้น ด้วยกฎบัญชีหน้างานและคำทำนายของไอเดียเอง แบบฟอร์มจึงไม่มีช่องคะแนนหรือความเห็นโดยรวม ลำดับในตารางเป็นลำดับที่จดไว้ ไม่ใช่ลำดับความน่าสนใจ

ตารางสรุปสร้างจาก `ideas_tool.py sync` ให้แก้ที่แบบฟอร์มของแต่ละไอเดีย แล้วรัน sync

<!-- index:start -->
ทั้งหมด 78 ไอเดีย

| ID | ไอเดีย | คำถาม | การ์ดที่มา | สถานะ |
|---|---|---|---|---|
| [I-001](#i-001) | คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น | Q1, Q2 | [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-002](#i-002) | เทรดเฉพาะคู่ที่ตัวหาเส้นเชื่อมแบบใหม่เชื่อม แต่กลุ่มอุตสาหกรรมไม่เชื่อม | Q1, Q3 | [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md), [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md), [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-003](#i-003) | ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรดรายคู่ | Q1, Q2, Q4 | [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md), [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md), [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md) | เปิด |
| [I-004](#i-004) | ใช้กราฟ residual ของ Zhu กับการถือที่นานขึ้น หรือเป็นตัวกรองของคู่ | Q3, Q4 | [2026-zhu-graph-informed-deep-factor](papers/cards/2026-zhu-graph-informed-deep-factor.md) | เปิด |
| [I-005](#i-005) | หุ้นที่เพิ่งย้ายกลุ่มเพื่อนบ้านใน 13F เป็นสัญญาณ flow | Q1, Q2 | [2026-donets-coholdings-geometries](papers/cards/2026-donets-coholdings-geometries.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-006](#i-006) | ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน | Q4, Q1 | [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md), [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md), [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md), [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md), [2026-yilki-supply-chain-text-embeddings](papers/cards/2026-yilki-supply-chain-text-embeddings.md) | เปิด |
| [I-007](#i-007) | ซัพพลายเออร์รู้ก่อน: ใช้งบของซัพพลายเออร์ที่ประกาศก่อน ทำนายวันประกาศงบของลูกค้ารายใหญ่ | Q1, Q3 | [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md), [2023-pinchuk-customer-momentum](papers/cards/2023-pinchuk-customer-momentum.md) | เปิด |
| [I-008](#i-008) | ลูกค้ารายใหญ่หายจากรายชื่อ: การเปลี่ยนรายชื่อลูกค้าในรายงานประจำปีเป็นข่าวที่ตลาดอ่านช้า | Q1, Q4 | [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-009](#i-009) | Customer momentum ข้ามเขตเวลา: ลูกค้าที่จดทะเบียนในสหรัฐฯ นำซัพพลายเออร์ใน SET | Q1, Q3 | [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-010](#i-010) | ชื่อลูกค้าที่อ่านยาก: ความคลุมเครือของการเปิดเผยเป็นตัววัดว่าข่าวจะเดินช้าแค่ไหน | Q1 | [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-011](#i-011) | เงินกองทุนลดหย่อนภาษีปลายปีของไทย: หุ้นที่กองทุนกลุ่มนี้ถือร่วมกันขึ้นด้วยกันในธันวาคมแล้วกลับในต้นปี | Q2, Q3 | [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md) | เปิด |
| [I-012](#i-012) | มุมที่ไม่ไปด้วยกัน: หุ้นที่ขยับสวนกลุ่มที่เชื่อมด้วยเจ้าของร่วม ไปต่อแทนที่จะกลับ | Q1, Q2 | [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md) | เปิด |
| [I-013](#i-013) | Holdings รายวันของ ETF เชิงรุก: แยกการขายตามการไถ่ถอนออกจากการขายที่ผู้จัดการเลือกเอง | Q2, Q3 | [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md) | เปิด |
| [I-014](#i-014) | ผู้จัดการดาวเด่นลาออก: แรงขายที่รู้ล่วงหน้าในหุ้นที่กองทุนถือกระจุก | Q2, Q1 | [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md) | เปิด |
| [I-015](#i-015) | ETF หุ้นไทยที่ซื้อขายในสหรัฐฯ: แรงซื้อขายช่วงที่ SET ปิดถูกส่งมาที่ราคาเปิด แล้วกลับตัวระหว่างวัน | Q2, Q3 | [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md) | เปิด |
| [I-016](#i-016) | หุ้นอื่นเต้นตาม bellwether: วันประกาศงบของหุ้นยักษ์ดันหุ้นอื่นใน ETF เดียวกันผ่าน arbitrage แล้วกลับตัว | Q2, Q1 | [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md) | เปิด |
| [I-017](#i-017) | ใช้เครื่องหมายของ lagged beta เป็นลายนิ้วมือของ flow เพื่อเลือกหุ้นให้ triangulated stat arb | Q2, Q3 | [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md), [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md) | เปิด |
| [I-018](#i-018) | วันหมดอายุ SET50 Index Futures: หุ้นใน SET50 ถูกดันตอนปิดตลาดด้วยการปิดสถานะ arbitrage แล้วกลับวันถัดไป | Q2, Q3 | [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md) | เปิด |
| [I-019](#i-019) | เส้นทางเต็มของ spillover: ตามดูตั้งแต่เดือนแรกถึงเดือนที่ 36 ว่า connected-stock momentum หยุดหรือกลับตัว | Q1, Q2 | [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-020](#i-020) | นักวิเคราะห์ยุ่ง ข่าวเดินช้า: วันที่บริษัทในความดูแลของนักวิเคราะห์ร่วมประกาศงบพร้อมกันหลายตัว | Q1, Q3 | [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-021](#i-021) | นักวิเคราะห์ปรับคำแนะนำทั้งกลุ่มในวันเดียว: ส่วนที่หุ้นในความดูแลขยับด้วยกันกลับตัว | Q1, Q2 | [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-022](#i-022) | คู่ลูกค้า–ซัพพลายเออร์ที่ไม่มีนักวิเคราะห์ร่วม: ใช้สองการ์ดแยกสองสมมติฐานของ Ali & Hirshleifer | Q1 | [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md), [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-023](#i-023) | Lagged embeddings: ให้บริบทของหุ้นวันนี้มาจากหุ้นที่ขยับเหมือนมันเมื่อวาน | Q1, Q3 | [2022-dolphin-stock-embeddings](papers/cards/2022-dolphin-stock-embeddings.md) | เปิด |
| [I-024](#i-024) | บริบทที่ผิดปกติ: วันที่หุ้นขยับไปกับหุ้นที่ปกติไม่ขยับด้วย และเพื่อนกลุ่มนั้นมีเจ้าของร่วมกัน | Q2, Q4 | [2022-dolphin-stock-embeddings](papers/cards/2022-dolphin-stock-embeddings.md), [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-025](#i-025) | หุ้นที่ถูกดันด้วยกลุ่มเดียวกัน: ใช้ embedding จากวันที่หุ้นเล็กไทยขยับผิดปกติพร้อมกัน | Q2, Q1 | [2022-dolphin-stock-embeddings](papers/cards/2022-dolphin-stock-embeddings.md) | เปิด |
| [I-026](#i-026) | embedding เคลื่อนออกจากกลุ่มเดิม: ทำนายการเปลี่ยนรหัส GICS และแรงซื้อขายของ ETF รายกลุ่มที่ตามมา | Q2 | [2022-dolphin-stock-embeddings](papers/cards/2022-dolphin-stock-embeddings.md) | เปิด |
| [I-027](#i-027) | ลูกค้าหลอก: ถ้า customer momentum เป็นแค่หุ้นใหญ่นำหุ้นเล็ก ลูกค้าปลอมที่ขนาดเท่ากันต้องทำนายได้เท่ากัน | Q1 | [2023-pinchuk-customer-momentum](papers/cards/2023-pinchuk-customer-momentum.md), [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-028](#i-028) | customer momentum ไปไหนหลังปี 2004: ดูว่ามันเร็วขึ้นจนอยู่ในกรอบรายวัน หรือหายไปจริง | Q1, Q3 | [2023-pinchuk-customer-momentum](papers/cards/2023-pinchuk-customer-momentum.md) | เปิด |
| [I-029](#i-029) | ตลาดเรียนรู้เส้นเชื่อมทีละคู่: ใช้ปริมาณซื้อขายผิดปกติของซัพพลายเออร์ในวันลูกค้าประกาศงบ ติดตามว่าคู่ไหนถูกค้นพบแล้ว | Q1 | [2023-pinchuk-customer-momentum](papers/cards/2023-pinchuk-customer-momentum.md) | เปิด |
| [I-030](#i-030) | ลูกค้านิรนาม: ให้ LLM ระบุตัวลูกค้าที่บริษัทไม่เปิดชื่อ แล้วตรวจ lookahead ด้วยวิธีของ Gao | Q1, Q4 | [2023-pinchuk-customer-momentum](papers/cards/2023-pinchuk-customer-momentum.md), [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md) | เปิด |
| [I-031](#i-031) | Soft GICS: ราคาตามข่าวของ sector แฝงช้ากว่าข่าวของ sector ตามป้าย | Q1, Q4 | [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md) | เปิด |
| [I-032](#i-032) | บริษัทที่อยู่ผิดกลุ่ม: ถูก sector ETF ตามป้ายลากไป และการย้ายกลุ่มที่ทายล่วงหน้าได้ | Q2, Q1 | [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md) | เปิด |
| [I-033](#i-033) | ความคล้ายส่วนที่การ finetune ด้วยป้ายอุตสาหกรรมลบทิ้ง คือเส้นทางที่ข่าวเดินช้า | Q1, Q4 | [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md), [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-034](#i-034) | เครื่องอ่านที่ตัดข้อความที่ 512 tokens: เพื่อนบ้านปลอมที่เกิดจากการตัด | Q4, Q2 | [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md) | เปิด |
| [I-035](#i-035) | ใช้ feature ที่ผูกคู่ไว้เป็นสัญญาณเตือนว่าคู่กำลังจะแตก | Q1, Q3 | [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md) | เปิด |
| [I-036](#i-036) | บริษัทสะพานใน MST: ราคาควรเป็นค่าผสมของสองกลุ่ม | Q1, Q3 | [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md) | เปิด |
| [I-037](#i-037) | แนวคิดฮิตที่โผล่ใหม่ใน 10-K: ราคากระโดดแล้วกลับตัว | Q2, Q4 | [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md) | เปิด |
| [I-038](#i-038) | นับความลึกของโหวตเป็นจำนวนเหตุผลที่ไม่ซ้ำกัน ไม่ใช่จำนวนคู่ | Q1, Q3 | [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md), [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md) | เปิด |
| [I-039](#i-039) | การถือที่โมเดลทายไม่ถูก: ความเชื่อของผู้จัดการที่ไม่ได้มาจากสไตล์ | Q2, Q4 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-040](#i-040) | หุ้นที่มีสองตัวตน: embedding ตามบริบทบอกว่าใครถือหุ้นด้วยเหตุผลอะไร | Q2, Q1 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-041](#i-041) | สองแผนที่ไม่ตรงกัน: ใกล้กันในพอร์ตแต่ไกลกันในธุรกิจ และกลับกัน | Q1, Q2 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md), [2023-vamvourellis-company-similarity-llm](papers/cards/2023-vamvourellis-company-similarity-llm.md) | เปิด |
| [I-042](#i-042) | กองทุนลดหย่อนภาษีไทยช่วงปลายปี: แรงซื้อบังคับตามเพื่อนบ้านในพอร์ต | Q2, Q1 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md) | เปิด |
| [I-043](#i-043) | ความสำคัญของ PC ที่พุ่งขึ้นคือการกระจุกตัว: ตามตอนขึ้น สวนตอนคลาย | Q2 | [2026-donets-coholdings-geometries](papers/cards/2026-donets-coholdings-geometries.md) | เปิด |
| [I-044](#i-044) | ผู้จัดการที่สไตล์เปลี่ยนกะทันหันขายโดยไม่มีข้อมูล: แรงขายที่ราคาฟื้นกลับ | Q2 | [2026-donets-coholdings-geometries](papers/cards/2026-donets-coholdings-geometries.md) | เปิด |
| [I-045](#i-045) | ความเห็นต่างของผู้จัดการเป็นตัวจับเวลาให้ cross-stock reversal | Q2, Q1 | [2026-donets-coholdings-geometries](papers/cards/2026-donets-coholdings-geometries.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md) | เปิด |
| [I-046](#i-046) | ความเร็วเชิงมุมของความต้องการของสถาบัน: ต่อเส้นการหมุนไปอีกไตรมาส | Q2, Q4 | [2026-donets-coholdings-geometries](papers/cards/2026-donets-coholdings-geometries.md) | เปิด |
| [I-047](#i-047) | LAP หลัง cutoff เป็นมาตรวัดว่าบริษัทถูกพูดถึงมากแค่ไหน: หุ้นที่ถูกลืมปรับตามข่าวช้า | Q4, Q2 | [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md) | เปิด |
| [I-048](#i-048) | เหตุการณ์ที่อินเทอร์เน็ตจำได้: การขึ้นลงแรงที่ถูกเขียนถึงมากกลับตัวมากกว่า | Q2, Q4 | [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md) | เปิด |
| [I-049](#i-049) | LAP ระดับคู่: ตรวจว่า LLM ที่จำแนกเส้นเชื่อมจำอนาคตของคู่ได้หรือไม่ | Q4, Q1 | [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md), [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md) | เปิด |
| [I-050](#i-050) | วันออกโมเดลรุ่นใหม่คือวันปรับดัชนีของความรู้: บริษัทที่เปลี่ยนธุรกิจหลัง cutoff | Q4, Q2 | [2026-gao-llm-lookahead-bias](papers/cards/2026-gao-llm-lookahead-bias.md) | เปิด |
| [I-051](#i-051) | คู่แข่งเอกชนที่ตลาดหุ้นมองไม่เห็น: แรงกดดันที่ราคารับรู้ช้า | Q1, Q4 | [2026-hoberg-website-competitor-networks](papers/cards/2026-hoberg-website-competitor-networks.md) | เปิด |
| [I-052](#i-052) | เว็บไซต์เปลี่ยนก่อน 10-K: ราคาตามเพื่อนบ้านใหม่ไม่ทัน | Q1, Q4 | [2026-hoberg-website-competitor-networks](papers/cards/2026-hoberg-website-competitor-networks.md) | เปิด |
| [I-053](#i-053) | ส่วนที่วิธีจูนโยนทิ้ง: หน้ารับสมัครงานและหน้านักลงทุนสัมพันธ์เป็นสัญญาณ | Q4, Q2 | [2026-hoberg-website-competitor-networks](papers/cards/2026-hoberg-website-competitor-networks.md) | เปิด |
| [I-054](#i-054) | ตะกร้า ETF ที่ไม่ตรงกับคู่แข่งตามเว็บ: แรงลากที่กลับใน 1–2 วัน | Q2, Q3 | [2026-hoberg-website-competitor-networks](papers/cards/2026-hoberg-website-competitor-networks.md), [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md) | เปิด |
| [I-055](#i-055) | เส้นที่ LLM ตัดสินว่า unrelated คือความเสี่ยงร่วม: เทรดหุ้นต่างอุตสาหกรรมที่ไล่ตามหลังวันข่าวของความเสี่ยงนั้น | Q1, Q4, Q2 | [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md) | เปิด |
| [I-056](#i-056) | ป้ายความสัมพันธ์ที่เปลี่ยนเป็นคู่แข่งระหว่างปี: ข่าวการบุกตลาดที่อยู่ใน 10-K ของผู้บุก แต่ราคาของเจ้าตลาดปรับช้า | Q1, Q4 | [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md) | เปิด |
| [I-057](#i-057) | ใครเอ่ยชื่อใคร: กราฟคู่แข่งแบบมีทิศจากประโยค compete with ใน 10-K ทำนายทิศของ lead-lag | Q1, Q4 | [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md) | เปิด |
| [I-058](#i-058) | คู่จากเครือข่าย LLM ที่สองขาอยู่ใน ETF ต่างกัน: ส่วนที่แยกกันเพราะ ETF turnover กลับตัวใน 1–2 วัน | Q2, Q1, Q3 | [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md), [2017-da-etf-comovement](papers/cards/2017-da-etf-comovement.md) | เปิด |
| [I-059](#i-059) | นับหลักฐานแบบวงจรไฟฟ้า: แทน √depth ด้วยความแม่นจาก least squares บนกราฟคู่ (effective resistance) และใช้ส่วนที่สมการอธิบายไม่ได้เป็นตัวเตือน | Q3 | [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md), [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md) | เปิด |
| [I-060](#i-060) | จำนวนหุ้นที่ผ่านเกณฑ์หลักฐานในแต่ละวัน เป็นมาตรวัดการเทขายบังคับของทั้งตลาดและตัวจับจังหวะ | Q2, Q3 | [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md) | เปิด |
| [I-061](#i-061) | นับโหวตแบบ sigma count ให้ momentum spillover: เพื่อนผ่านนักวิเคราะห์ร่วมหลายตัวขึ้นพร้อมกัน เทียบกับเพื่อนตัวเดียวขึ้นแรง | Q1, Q2 | [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md), [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-062](#i-062) | ตลาดไทย: ใช้การซื้อขาย NVDR รายหุ้นแยกการเบี่ยงที่มาจากเงินต่างชาติแบบทั้งพอร์ต ออกจากการเบี่ยงจากข่าว | Q2, Q3 | [2026-robotwealth-small-crowds](papers/cards/2026-robotwealth-small-crowds.md) | เปิด |
| [I-063](#i-063) | ขาไหนปิดช่องว่าง: ใช้การขยับตามของคู่ในวันแรกเป็นตัวแยก flow ออกจากข่าวแบบทันที | Q2, Q3 | [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md) | เปิด |
| [I-064](#i-064) | กลับทิศตัวกรองประกาศงบ: ผลตอบแทนเทียบคู่ในวันประกาศงบ ใช้แทน earnings surprise ของหุ้นไทยที่ไม่มีประมาณการนักวิเคราะห์ | Q2, Q3 | [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md) | เปิด |
| [I-065](#i-065) | แยกโหวตตาม feature ที่ทำให้คู่เชื่อมกัน: แยกการขยับทั้งธีมออกจากการขยับรายตัว | Q1, Q2, Q4 | [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md), [2024-molinari-sae-company-similarity](papers/cards/2024-molinari-sae-company-similarity.md) | เปิด |
| [I-066](#i-066) | ฝั่ง long กับฝั่ง short กลับไม่เท่ากัน: ปฏิทินแรงซื้อขายบังคับของตลาดไทยบอกฝั่งที่ควรเทรด แล้ว hedge ด้วย SET50 futures | Q2, Q3 | [2026-robotwealth-triangulated-series](papers/cards/2026-robotwealth-triangulated-series.md) | เปิด |
| [I-067](#i-067) | กลับทิศการส่งต่อ: ข้อความใน MD&A ของลูกค้าส่งไปหาซัพพลายเออร์ | Q1, Q4 | [2026-yilki-supply-chain-text-embeddings](papers/cards/2026-yilki-supply-chain-text-embeddings.md), [2008-cohen-economic-links](papers/cards/2008-cohen-economic-links.md) | เปิด |
| [I-068](#i-068) | นาฬิกาของความสนใจที่จำกัด: วัดการปรับราคาของลูกค้ารายวันหลังวันยื่น 10-K ของซัพพลายเออร์ แยกตามนักวิเคราะห์ร่วมและระยะห่างในกราฟ | Q1, Q4 | [2026-yilki-supply-chain-text-embeddings](papers/cards/2026-yilki-supply-chain-text-embeddings.md), [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-069](#i-069) | ตลาดไทย: ส่งต่อข้อความจาก 56-1 One Report ตามเส้นรายการระหว่างกันในกลุ่มบริษัทเดียวกัน | Q1, Q4 | [2026-yilki-supply-chain-text-embeddings](papers/cards/2026-yilki-supply-chain-text-embeddings.md) | เปิด |
| [I-070](#i-070) | แทน PC ที่ไม่มีชื่อด้วยตัววัดที่นิยามไว้ก่อน: ให้ LLM ให้คะแนนแรงกดดันฝั่งอุปทานใน MD&A ของซัพพลายเออร์ แล้ววัดผลที่อัตรากำไรของลูกค้า | Q4, Q1 | [2026-yilki-supply-chain-text-embeddings](papers/cards/2026-yilki-supply-chain-text-embeddings.md) | เปิด |
| [I-071](#i-071) | เส้นลบในกราฟ residual ของ Zhu: คู่แข่งจริงหรือผลข้างเคียงของการตัด eigenmode และใช้เทรดข่าวงบที่ส่งไปหาเพื่อนขั้วลบ | Q1, Q4 | [2026-zhu-graph-informed-deep-factor](papers/cards/2026-zhu-graph-informed-deep-factor.md), [2026-huang-llm-semantic-networks](papers/cards/2026-huang-llm-semantic-networks.md) | เปิด |
| [I-072](#i-072) | ความหนาแน่นของกราฟ residual ภายในธีม เป็นตัววัดความแออัดของเงินที่ไล่ธีม และทำนายการกลับตัวรายเดือนของทั้งธีม | Q2 | [2026-zhu-graph-informed-deep-factor](papers/cards/2026-zhu-graph-informed-deep-factor.md) | เปิด |
| [I-073](#i-073) | อย่าให้ factor กินแหล่งกำไร: กราฟแบบไหนควรอยู่ใน loading ระหว่างกราฟราคา กราฟการถือร่วม และกราฟนักวิเคราะห์ร่วม | Q1, Q2, Q4 | [2026-zhu-graph-informed-deep-factor](papers/cards/2026-zhu-graph-informed-deep-factor.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2020-ali-shared-analyst-coverage](papers/cards/2020-ali-shared-analyst-coverage.md) | เปิด |
| [I-074](#i-074) | เพื่อนบ้านในกราฟ residual ขยับก่อน: residual ของเพื่อนทำนายแบบตามกัน ขณะที่ residual ของตัวเองทำนายแบบกลับตัว | Q3, Q2 | [2026-zhu-graph-informed-deep-factor](papers/cards/2026-zhu-graph-informed-deep-factor.md) | เปิด |
| [I-075](#i-075) | SET50 futures กับดัชนี SET50 ช่วง roll: basis ที่เบี่ยงจากค่ายุติธรรมเพราะคนต้องย้ายสัญญาพร้อมกัน | Q2, Q3 | – | เปิด |
| [I-076](#i-076) | คู่หุ้นไทยกลุ่มเดียวกัน เข้าเฉพาะวันที่การปรับดัชนี MSCI มีผล แทนการเข้าทุกวันที่ z-score แตะ 2 | Q2, Q3 | – | เปิด |
| [I-077](#i-077) | ถือขา short ผ่าน single stock futures แทนการยืมหุ้น แล้วใช้ส่วนลดของ futures เป็นตัวบอกหุ้นที่ยืมยาก | Q2, Q3 | – | เปิด |
| [I-078](#i-078) | wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ | Q1, Q2 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2016-barkan-item2vec](papers/cards/2016-barkan-item2vec.md), [2013-mikolov-word2vec](papers/cards/2013-mikolov-word2vec.md), [2015-grbovic-prod2vec](papers/cards/2015-grbovic-prod2vec.md) | เปิด |
<!-- index:end -->

## งานหาข้อมูล

ไอเดียที่ขาดข้อมูลไม่ถูกลดอันดับ ข้อมูลที่ต้องหามาอยู่ที่นี่

<!-- data:start -->
ตารางนี้สร้างจากโน้ตใน `research/notes/data/` ด้วย `vault.py sync` ให้แก้ที่โน้ต ไม่ต้องแก้ตารางนี้ วันที่และวิธีตรวจการเข้าถึงอยู่ในโน้ตแต่ละชุด ข้อความที่ติดป้าย "ความรู้ทั่วไปของผู้ช่วย" ยังไม่ได้ตรวจกับแหล่งทางการ

| ข้อมูล | การเข้าถึง | ใช้กับไอเดีย | โน้ต |
|---|---|---|---|
| Binance bulk data: ราคา funding rate และ metrics ของ futures ย้อนหลัง | ผู้ช่วยดึงได้ (ตรวจแล้ว) | [I-078](#i-078) | [binance-vision-bulk](notes/data/binance-vision-bulk.md) |
| Coinbase public API: รายการเหรียญที่ซื้อขายได้ (ใช้ดูวันเข้าและออกจากตลาด) | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | – | [coinbase-public-api](notes/data/coinbase-public-api.md) |
| เหตุการณ์บังคับปิดสถานะ (liquidation) รายเหรียญ | ยังต้องหาแหล่ง | [I-078](#i-078) | [crypto-liquidation-events](notes/data/crypto-liquidation-events.md) |
| DefiLlama: supply ของ stablecoin รายเหรียญและรายเชน (mint และ burn) | ผู้ช่วยดึงได้ (ตรวจแล้ว) | – | [defillama-stablecoins](notes/data/defillama-stablecoins.md) |
| Deribit public API: futures และ options ของ BTC และ ETH (basis, implied vol, วันหมดอายุ) | ผู้ช่วยดึงได้ (ตรวจแล้ว) | – | [deribit-public-api](notes/data/deribit-public-api.md) |
| ราคาและโค้ดที่ Dolphin et al. เปิดให้ | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | [I-023](#i-023), [I-024](#i-024), [I-026](#i-026) | [dolphin-prices-code](notes/data/dolphin-prices-code.md) |
| ปัจจัยมาตรฐานและตัวแปรมหภาค (FF, UMD, STR, VIX, ตัวแปรจาก FRED) | ผู้ช่วยดึงได้ (ตรวจแล้ว) | [I-008](#i-008), [I-010](#i-010), [I-012](#i-012), [I-045](#i-045), [I-060](#i-060), [I-061](#i-061) | [factors-macro](notes/data/factors-macro.md) |
| TNIC และ WTNIC ของ Hoberg และ Phillips | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | [I-019](#i-019), [I-051](#i-051), [I-052](#i-052), [I-053](#i-053), [I-054](#i-054) | [hoberg-phillips-tnic](notes/data/hoberg-phillips-tnic.md) |
| รหัสอุตสาหกรรมและประวัติการเปลี่ยน | ผู้ใช้ต้องดึง | [I-002](#i-002), [I-026](#i-026), [I-027](#i-027), [I-031](#i-031), [I-032](#i-032), [I-059](#i-059), [I-060](#i-060) | [industry-codes](notes/data/industry-codes.md) |
| LLM และโมเดล embedding | ผู้ช่วยดึงได้ (ตรวจแล้ว) | [I-006](#i-006), [I-030](#i-030), [I-031](#i-031), [I-033](#i-033), [I-034](#i-034), [I-035](#i-035), [I-047](#i-047), [I-048](#i-048), [I-049](#i-049), [I-050](#i-050), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-058](#i-058), [I-065](#i-065), [I-067](#i-067), [I-068](#i-068), [I-069](#i-069), [I-070](#i-070), [I-071](#i-071) | [llm-embedding-models](notes/data/llm-embedding-models.md) |
| อื่นๆ: งบรายไตรมาส (รายได้และอัตรากำไร), ตารางจับคู่ชื่อบริษัทกับ ticker, วัน rebalance ดัชนี, ดัชนีข่าวรายหัวข้อ, ความสนใจของรายย่อย | ยังต้องหาแหล่ง | [I-050](#i-050), [I-053](#i-053), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-063](#i-063), [I-067](#i-067), [I-070](#i-070), [I-076](#i-076) | [misc-fundamentals](notes/data/misc-fundamentals.md) |
| feature และคำอธิบายบริษัทที่ Molinari et al. เปิดให้ | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | [I-035](#i-035), [I-036](#i-036), [I-037](#i-037), [I-038](#i-038) | [molinari-sae-features](notes/data/molinari-sae-features.md) |
| OKX public API: funding rate history ราคา และ open interest | ผู้ช่วยดึงได้ (ตรวจแล้ว) | – | [okx-public-api](notes/data/okx-public-api.md) |
| การถือครองของ wallet รายเหรียญ ณ วันหนึ่ง (on-chain) | ยังต้องหาแหล่ง | [I-078](#i-078) | [onchain-wallet-holdings](notes/data/onchain-wallet-holdings.md) |
| บริษัทเอกชนและการระดมทุน | ยังต้องหาแหล่ง | [I-051](#i-051) | [private-companies](notes/data/private-companies.md) |
| SET50 index futures: ราคา open interest วันหมดอายุ และราคาที่ใช้ชำระ | ยังต้องหาแหล่ง | [I-018](#i-018), [I-066](#i-066), [I-075](#i-075), [I-077](#i-077) | [tfex-set50-futures](notes/data/tfex-set50-futures.md) |
| 56-1 One Report และรายงานประจำปีของบริษัทไทย | ผู้ใช้ต้องดึง | [I-009](#i-009), [I-069](#i-069) | [thai-56-1-reports](notes/data/thai-56-1-reports.md) |
| กองทุนไทย: พอร์ตรายหุ้นและเงินไหลเข้า SSF, RMF, ThaiESG | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | [I-011](#i-011), [I-042](#i-042), [I-066](#i-066) | [thai-fund-holdings](notes/data/thai-fund-holdings.md) |
| NVDR และมูลค่าซื้อขายแยกตามประเภทนักลงทุน | ผู้ใช้ต้องดึง | [I-009](#i-009), [I-062](#i-062), [I-072](#i-072) | [thai-nvdr-investor-flows](notes/data/thai-nvdr-investor-flows.md) |
| ข้อมูลกำกับและข่าวของตลาดไทย: ยอด margin loan การกล่าวโทษของ ก.ล.ต. มาตรการกำกับการซื้อขาย และเวลาเผยแพร่งบ | ผู้ใช้ต้องดึง | [I-025](#i-025), [I-064](#i-064), [I-066](#i-066) | [thai-regulatory-news](notes/data/thai-regulatory-news.md) |
| หุ้นไทย: ราคาเปิดและปิด ปริมาณ free float และสมาชิก SET50 หรือ SET100 ตามเวลาจริง | ผู้ใช้ต้องดึง | [I-009](#i-009), [I-011](#i-011), [I-015](#i-015), [I-018](#i-018), [I-025](#i-025), [I-042](#i-042), [I-062](#i-062), [I-064](#i-064), [I-066](#i-066), [I-069](#i-069), [I-072](#i-072), [I-074](#i-074), [I-075](#i-075), [I-076](#i-076), [I-077](#i-077) | [thai-stock-prices](notes/data/thai-stock-prices.md) |
| ตาราง token unlock (vesting) รายเหรียญ | ต้องซื้อ | – | [token-unlock-schedules](notes/data/token-unlock-schedules.md) |
| ข้อความ 10-K (Item 1, Item 1A, MD&A, รายชื่อลูกค้ารายใหญ่) และวันยื่น | ผู้ใช้ต้องดึง | [I-003](#i-003), [I-006](#i-006), [I-008](#i-008), [I-010](#i-010), [I-016](#i-016), [I-030](#i-030), [I-031](#i-031), [I-032](#i-032), [I-033](#i-033), [I-034](#i-034), [I-037](#i-037), [I-041](#i-041), [I-049](#i-049), [I-050](#i-050), [I-052](#i-052), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-058](#i-058), [I-065](#i-065), [I-067](#i-067), [I-068](#i-068), [I-070](#i-070), [I-071](#i-071) | [us-10k-text](notes/data/us-10k-text.md) |
| 13F และ N-PORT (การถือของสถาบันและกองทุนรวมสหรัฐฯ) | ผู้ใช้ต้องดึง | [I-001](#i-001), [I-003](#i-003), [I-005](#i-005), [I-012](#i-012), [I-014](#i-014), [I-024](#i-024), [I-028](#i-028), [I-039](#i-039), [I-040](#i-040), [I-041](#i-041), [I-043](#i-043), [I-044](#i-044), [I-045](#i-045), [I-046](#i-046), [I-073](#i-073) | [us-13f-nport-holdings](notes/data/us-13f-nport-holdings.md) |
| นักวิเคราะห์: ใครวิเคราะห์หุ้นไหน ประมาณการ และคำแนะนำ | ยังต้องหาแหล่ง | [I-007](#i-007), [I-019](#i-019), [I-020](#i-020), [I-021](#i-021), [I-022](#i-022), [I-023](#i-023), [I-033](#i-033), [I-055](#i-055), [I-061](#i-061), [I-068](#i-068), [I-073](#i-073) | [us-analyst-coverage](notes/data/us-analyst-coverage.md) |
| คู่ลูกค้า–ซัพพลายเออร์ | ผู้ช่วยน่าจะดึงได้ (เว็บเข้าได้ ยังไม่ได้เปิดไฟล์) | [I-003](#i-003), [I-007](#i-007), [I-008](#i-008), [I-010](#i-010), [I-016](#i-016), [I-019](#i-019), [I-022](#i-022), [I-023](#i-023), [I-027](#i-027), [I-028](#i-028), [I-029](#i-029), [I-030](#i-030), [I-067](#i-067), [I-068](#i-068), [I-070](#i-070) | [us-customer-supplier-links](notes/data/us-customer-supplier-links.md) |
| วันประกาศงบและ earnings surprise | ผู้ใช้ต้องดึง | [I-007](#i-007), [I-012](#i-012), [I-016](#i-016), [I-019](#i-019), [I-020](#i-020), [I-021](#i-021), [I-029](#i-029), [I-039](#i-039), [I-047](#i-047), [I-051](#i-051), [I-053](#i-053), [I-057](#i-057), [I-063](#i-063), [I-071](#i-071) | [us-earnings-dates](notes/data/us-earnings-dates.md) |
| ETF: holdings จำนวนหน่วย turnover และเงินไหลเข้าออก | ยังต้องหาแหล่ง | [I-013](#i-013), [I-015](#i-015), [I-016](#i-016), [I-017](#i-017), [I-026](#i-026), [I-032](#i-032), [I-040](#i-040), [I-054](#i-054), [I-058](#i-058) | [us-etf-holdings-flows](notes/data/us-etf-holdings-flows.md) |
| กองทุนรวมสหรัฐฯ: เงินไหลเข้าออก สไตล์ และการเปลี่ยนผู้จัดการ | ผู้ใช้ต้องดึง | [I-012](#i-012), [I-014](#i-014), [I-024](#i-024), [I-040](#i-040), [I-045](#i-045) | [us-mutual-fund-flows](notes/data/us-mutual-fund-flows.md) |
| ราคาและผลตอบแทนหุ้นสหรัฐฯ รายวันหรือรายเดือน ที่ปรับ corporate actions มีสมาชิกตามเวลาจริง และรวมหุ้นที่เลิกจดทะเบียน | ผู้ใช้ต้องดึง | [I-001](#i-001), [I-002](#i-002), [I-003](#i-003), [I-004](#i-004), [I-005](#i-005), [I-006](#i-006), [I-007](#i-007), [I-008](#i-008), [I-009](#i-009), [I-010](#i-010), [I-012](#i-012), [I-013](#i-013), [I-014](#i-014), [I-015](#i-015), [I-016](#i-016), [I-017](#i-017), [I-019](#i-019), [I-020](#i-020), [I-021](#i-021), [I-022](#i-022), [I-023](#i-023), [I-024](#i-024), [I-026](#i-026), [I-027](#i-027), [I-028](#i-028), [I-029](#i-029), [I-030](#i-030), [I-031](#i-031), [I-032](#i-032), [I-033](#i-033), [I-034](#i-034), [I-035](#i-035), [I-036](#i-036), [I-037](#i-037), [I-038](#i-038), [I-039](#i-039), [I-040](#i-040), [I-041](#i-041), [I-043](#i-043), [I-044](#i-044), [I-045](#i-045), [I-046](#i-046), [I-047](#i-047), [I-048](#i-048), [I-049](#i-049), [I-050](#i-050), [I-051](#i-051), [I-052](#i-052), [I-053](#i-053), [I-054](#i-054), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-058](#i-058), [I-059](#i-059), [I-060](#i-060), [I-061](#i-061), [I-063](#i-063), [I-065](#i-065), [I-067](#i-067), [I-068](#i-068), [I-070](#i-070), [I-071](#i-071), [I-072](#i-072), [I-073](#i-073), [I-074](#i-074) | [us-stock-prices](notes/data/us-stock-prices.md) |
| ข้อความเว็บไซต์ย้อนหลัง | ผู้ใช้ต้องดึง | [I-051](#i-051), [I-052](#i-052), [I-053](#i-053), [I-054](#i-054) | [website-archive](notes/data/website-archive.md) |
<!-- data:end -->

## ไอเดีย

### I-001

**คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md), Strategy 3 ของคอร์ส (13F + Word2Vec)
- **ตัวช่วยคิดที่ใช้:** ข้อขัดแย้งเป็นการทดสอบ, กลับทิศ
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** กองทุนที่ถือหุ้นชุดเดียวกันเจอเงินไหลเข้าออกพร้อมกัน จึงซื้อหรือขายหุ้นเหล่านั้นพร้อมกัน ราคาหุ้นในกลุ่มถูกดันไปทางเดียวกันเกินกว่าที่พื้นฐานเปลี่ยน เมื่อแรงซื้อขายนั้นหมด ราคาจะกลับ หุ้นที่ขึ้นหรือลงไปพร้อมกลุ่มถือร่วมจึงมีแนวโน้มกลับตัวในเดือนต่อๆ ไป ซึ่งเป็นทิศตรงข้ามกับ Strategy 3 ที่รอให้ spread ของคู่กลับมาบรรจบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ขึ้นพร้อมกลุ่มเพื่อนบ้านจาก 13F ในช่วง 3 เดือนก่อน ให้ผลตอบแทนต่ำกว่าหุ้นที่ลงพร้อมกลุ่ม ในช่วง 1–6 เดือนถัดไป
  2. ผลแรงกว่าเมื่อกองทุนผู้ถือร่วมมีเงินไหลเข้าหรือออกมากผิดปกติ
  3. คู่ที่เชื่อมด้วยนักวิเคราะห์ร่วมไม่กลับตัวแบบเดียวกัน แต่ตามกัน ข้อนี้แยกกลไก flow ออกจากกลไกข่าวเดินช้า
- **ทดสอบเล็กสุด:** ทุกเดือน หาเพื่อนบ้านของแต่ละหุ้นจาก 13F ฉบับล่าสุดที่ยื่นแล้ว คำนวณผลตอบแทน 3 เดือนของกลุ่มเพื่อนบ้าน แบ่งหุ้นเป็นห้ากลุ่มตามผลตอบแทนนั้นและห้ากลุ่มตามผลตอบแทนของตัวเอง แล้วดูผลตอบแทน 1–6 เดือนถัดไปของแต่ละช่อง ยังไม่ต้องสร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** 13F (SEC EDGAR ฟรี แต่ environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงมา) และราคารายเดือนของหุ้นในจักรวาล
- **คำถามตอนทดสอบ:**
  - หน่วงตามวันยื่น 13F จริงแล้วยังเห็นไหม
  - ชนะกลุ่มเพื่อนบ้านแบบสุ่มไหม
  - Anton & Polk ใช้เส้นเชื่อมที่ตัดผลของตัวแปรควบคุมรวมทั้งนักวิเคราะห์ร่วมออกแล้ว (FCAPO*) ถ้าใช้การถือร่วมดิบ ผลยังเห็นไหม ในงานของเขาเหลือ 0.48% ต่อเดือน (Table V)
  - ต้นทุนของการปรับพอร์ตรายเดือนกับโบรกเกอร์ของผู้ใช้เท่าไร
  - ที่กรอบเวลารายวันของคอร์ส (z-score 60 วัน) ทิศที่ได้กำไรเป็นแบบไหน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-002

**เทรดเฉพาะคู่ที่ตัวหาเส้นเชื่อมแบบใหม่เชื่อม แต่กลุ่มอุตสาหกรรมไม่เชื่อม**

- **ที่มา:** [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md), [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md), Strategy 3 ของคอร์ส
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** นักลงทุนและนักวิเคราะห์ส่วนใหญ่จัดคู่เปรียบเทียบตามกลุ่มอุตสาหกรรม ความเชื่อมโยงข้ามอุตสาหกรรมจึงถูกจับตาน้อยกว่า ข่าวหรือแรงซื้อขายที่วิ่งผ่านเส้นเหล่านี้ถูกสะท้อนในราคาช้ากว่า ส่วนที่วิธีใหม่ชนะกลุ่มอุตสาหกรรมโดยเฉลี่ยอาจมาจากคู่กลุ่มนี้เป็นหลัก Cohen & Frazzini รายงานว่าความสัมพันธ์ลูกค้า–ซัพพลายเออร์ราว 78% อยู่คนละอุตสาหกรรม
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัญญาณจากคู่ที่อยู่คนละอุตสาหกรรมแรงกว่า หรือคงอยู่นานกว่า คู่ที่อยู่อุตสาหกรรมเดียวกัน
  2. ถ้าตัดคู่ข้ามอุตสาหกรรมออก ส่วนที่วิธีใหม่ชนะกลุ่มอุตสาหกรรมหายไปเกือบหมด
  3. คู่ข้ามอุตสาหกรรมมีนักวิเคราะห์ร่วมน้อยกว่าคู่ในอุตสาหกรรมเดียวกัน ข้อนี้บอกว่าความสนใจที่จำกัดเป็นตัวการ
- **ทดสอบเล็กสุด:** เอาคู่จากตัวหาเส้นเชื่อมหนึ่งแบบ เช่น ความคล้ายของ 10-K หรือ 13F แบ่งเป็นคู่ใน SIC เดียวกันกับคู่ต่าง SIC แล้ววัดตัวชี้วัดเดียวกันแยกสองกลุ่ม เช่น correlation ของผลตอบแทนปีถัดไป หรือผลตอบแทนของสัญญาณตามกันในเดือนถัดไป
- **ข้อมูลที่ต้องใช้:** รหัส SIC (มีใน EDGAR), คู่จากตัวหาเส้นเชื่อมหนึ่งแบบ, ราคารายเดือน
- **คำถามตอนทดสอบ:**
  - จำนวนคู่ข้ามอุตสาหกรรมพอให้วัดได้ไหม
  - หุ้นในคู่ข้ามอุตสาหกรรมเล็กกว่าหรือสภาพคล่องต่ำกว่าไหม ถ้าใช่ ต้นทุนจริงเท่าไร
  - ชนะคู่ข้ามอุตสาหกรรมแบบสุ่มไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-003

**ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรดรายคู่**

- **ที่มา:** [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md), [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md), [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q1, Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** เส้นเชื่อมแต่ละแบบส่งของต่างกัน ซัพพลายเชนและนักวิเคราะห์ร่วมส่งข่าวจริงที่คนรับรู้ช้า ตัวที่ตามหลังจึงไล่ตาม การถือร่วมส่ง flow ที่ดันราคาไปด้วยกันเกินจริงแล้วกลับตัว ธุรกิจที่คล้ายกันส่งปัจจัยร่วม ถ้าแยกกันเพราะ noise ก็บรรจบ แต่ถ้าเป็นคู่แข่งที่แย่งตลาดกัน การแยกอาจเป็นเรื่องพื้นฐานและไม่กลับมา Huang & Fan ใช้ LLM จำแนกประเภทเส้นเชื่อมเพื่อตัดคู่แข่งทิ้ง ไอเดียนี้ใช้ประเภทเดียวกันเลือกทิศแทน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เมื่อแยกคู่ตามประเภทเส้นเชื่อม ทิศที่ได้กำไรต่างกันตามประเภท คือซัพพลายเชนตามกัน การถือร่วมกลับตัว ธุรกิจคล้ายบรรจบ
  2. พอร์ตที่เลือกทิศตามประเภท ชนะพอร์ตที่ใช้ทิศเดียวกันกับทุกคู่
  3. คู่แข่งโดยตรงไม่บรรจบในกรอบเวลาที่คู่ธุรกิจคล้ายแบบอื่นบรรจบ
- **ทดสอบเล็กสุด:** รอบแรกยังไม่ต้องใช้ LLM ใช้แหล่งข้อมูลเป็นป้ายประเภท: ลูกค้ารายใหญ่จาก 10-K เป็นซัพพลายเชน 13F เป็นการถือร่วม ความคล้ายของ 10-K Item 1 เป็นธุรกิจคล้าย แล้ววัดผลตอบแทนของช่องว่าง (ผลตอบแทนกลุ่มที่เชื่อมลบผลตอบแทนตัวเอง) ในเดือนถัดไปแยกตามป้าย
- **ข้อมูลที่ต้องใช้:** 10-K (ลูกค้ารายใหญ่และ Item 1), 13F, ราคารายเดือน
- **คำถามตอนทดสอบ:**
  - คู่ที่อยู่หลายประเภทพร้อมกันจะจัดอย่างไร
  - แต่ละประเภทอาจมีกรอบเวลาของตัวเอง ต้องวัดหลายกรอบไหม
  - ถ้าใช้ LLM จำแนกประเภท ต้องตรวจ lookahead bias ตามวิธีของ Gao et al. (ดู I-006)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-004

**ใช้กราฟ residual ของ Zhu กับการถือที่นานขึ้น หรือเป็นตัวกรองของคู่**

- **ที่มา:** [Graph-Informed Deep Factor Model for Statistical Arbitrage](papers/cards/2026-zhu-graph-informed-deep-factor.md), Strategy 1 และ 2 ของคอร์ส
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q3, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ส่วนที่มีค่าของงานอาจเป็นตัวกราฟ คือกลุ่มหุ้นที่ residual เคลื่อนไหวด้วยกันหลังตัดปัจจัยหลักออก มากกว่าสัญญาณรายวัน กราฟเปลี่ยนช้ากว่าสัญญาณ จึงใช้กับสัญญาณที่ถือนานขึ้นได้ และต้นทุนลดลงตาม turnover อีกทางหนึ่งคือใช้กราฟยืนยันว่าคู่ยังอยู่กลุ่มเดียวกันก่อนเข้าเทรด spread แบบในคอร์ส
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. กลุ่มในกราฟค่อนข้างคงที่จากสัปดาห์หนึ่งไปอีกสัปดาห์ และจากเดือนหนึ่งไปอีกเดือน
  2. z-score ของ residual ที่ normalize ด้วย σ ของกลุ่ม ยังกลับตัวในกรอบ 1–4 สัปดาห์
  3. เมื่อใช้เป็นตัวกรอง spread ของคอร์สที่ผ่านกราฟให้ผลต่อหน่วย turnover ดีกว่า spread ที่ไม่ผ่าน
- **ทดสอบเล็กสุด:** สร้างกราฟ residual correlation แบบง่ายทุกเดือน โดยตัด eigenmode หลักออกก่อน วัดความคงที่ของกลุ่มระหว่างเดือน แล้ววัดการกลับตัวของ z-score ที่กรอบ 5, 10 และ 20 วัน เทียบกับ z-score ธรรมดาที่ไม่มีกราฟ
- **ข้อมูลที่ต้องใช้:** ราคารายวันของหุ้นในจักรวาล
- **คำถามตอนทดสอบ:**
  - ใช้ข้อมูลถึงวันก่อนหน้าเท่านั้นไหม
  - turnover และต้นทุนต่อรอบที่กรอบเวลาแต่ละแบบเท่าไร
  - ชนะ z-score ธรรมดาและกราฟสุ่มไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-005

**หุ้นที่เพิ่งย้ายกลุ่มเพื่อนบ้านใน 13F เป็นสัญญาณ flow**

- **ที่มา:** [Institutional Co-Holdings Geometries](papers/cards/2026-donets-coholdings-geometries.md), [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Donets พบว่าโครงสร้างการถือร่วมของสถาบันโดยรวมนิ่งมากจากไตรมาสหนึ่งไปอีกไตรมาส ถ้าโครงสร้างนิ่ง การที่หุ้นตัวหนึ่งย้ายไปอยู่กับเพื่อนบ้านกลุ่มใหม่ แปลว่ามีผู้จัดการกลุ่มใหม่เข้ามาซื้อ หรือกลุ่มเดิมขายออก การซื้อขายนี้อาจยังดำเนินต่อและดันราคาไปทางเดียวกับ flow หรือเป็นการขายบังคับที่จะกลับตัว และหุ้นนั้นน่าจะเริ่มเคลื่อนไหวไปกับกลุ่มใหม่
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ชุดเพื่อนบ้านเปลี่ยนมาก มีผลตอบแทนผิดปกติในไตรมาสถัดไป (ทิศใดทิศหนึ่ง) มากกว่าหุ้นที่ชุดเพื่อนบ้านคงที่
  2. correlation ของหุ้นนั้นกับกลุ่มเพื่อนบ้านใหม่เพิ่มขึ้นในไตรมาสถัดไป
  3. ผลแรงกว่าเมื่อการย้ายมาจากผู้จัดการที่มีเงินไหลเข้าหรือออกมาก
- **ทดสอบเล็กสุด:** ทุกไตรมาส หาเพื่อนบ้าน K ตัวของแต่ละหุ้นด้วยวิธีที่ให้ผลเหมือนเดิมทุกครั้ง เช่น นับการถือร่วมหรือ SVD วัด Jaccard ของชุดเพื่อนบ้านไตรมาสนี้กับไตรมาสก่อน เรียงหุ้นตาม Jaccard แล้วดูผลตอบแทนและ correlation กับกลุ่มใหม่ในไตรมาสถัดไป
- **ข้อมูลที่ต้องใช้:** 13F หลายไตรมาสติดกัน และราคารายวันหรือรายเดือน
- **คำถามตอนทดสอบ:**
  - หน่วงตามวันยื่น 13F จริงแล้วยังเห็นไหม
  - Word2Vec ให้ชุดเพื่อนบ้านเปลี่ยนตาม seed ต้องใช้วิธีที่ให้ผลคงที่ ไม่อย่างนั้นการเปลี่ยนจะมาจาก seed ไม่ใช่จาก flow
  - แยกการเปลี่ยนที่มาจากราคาขยับเฉยๆ ออกจากการซื้อขายจริงได้ไหม เช่น ใช้จำนวนหุ้นที่ถือแทนมูลค่า
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-006

**ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน**

- **ที่มา:** [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md), [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md), [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md), [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/cards/2026-yilki-supply-chain-text-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q4, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** สัญญาณจาก LLM มีสองส่วน ส่วนหนึ่งมาจากการเข้าใจข้อความ อีกส่วนมาจากการจำผลที่เกิดขึ้นแล้ว ถ้าวัดส่วนที่จำได้เป็นรายบริษัทและรายปี ก็แยกส่วนแรกออกมาใช้ได้ แทนที่จะทิ้ง LLM ทั้งหมดหรือเชื่อทั้งหมด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในช่วงก่อนวันตัดข้อมูลของโมเดล สัญญาณแรงกว่าในบริษัท-ปีที่โมเดลจำได้มาก
  2. ในช่วงหลังวันตัดข้อมูล สัญญาณยังเหลืออยู่บางส่วน ซึ่งเป็นส่วนที่มาจากการเข้าใจข้อความ Gao et al. รายงานว่าในงานพาดหัวข่าว สัญญาณหลังวันตัดข้อมูลยังมีนัยสำคัญ (Table VI)
  3. โมเดลที่ฝึกด้วยข้อมูลตามลำดับเวลาให้ผลใกล้กับส่วนที่เหลือนี้
- **ทดสอบเล็กสุด:** เลือกงานหนึ่งชิ้น เช่น ความคล้ายจาก 10-K แล้ววัดผลแบบเดียวกันในช่วงก่อนและหลังวันตัดข้อมูลของโมเดลที่ใช้ ถ้าใช้โมเดลที่คืนค่า logprob ได้ ให้วัดความจำด้วยคำถามที่มีแค่ชื่อบริษัทกับปีตามวิธีของ Gao et al.
- **ข้อมูลที่ต้องใช้:** 10-K, ราคา, LLM ที่รู้วันตัดข้อมูล (และคืนค่า logprob ถ้าจะใช้วิธีเต็ม)
- **คำถามตอนทดสอบ:**
  - ช่วงหลังวันตัดข้อมูลสั้น จำนวนตัวอย่างพอไหม
  - วันตัดข้อมูลของโมเดลต้องยืนยันจากเอกสารของผู้พัฒนา ไม่ใช่จากความจำ
  - Gao et al. ทดสอบเฉพาะการพยากรณ์ด้วยข้อความ การใช้กับ embedding เป็นการดัดแปลงของเรา จะใช้คำทำนายข้อ 1 กับ embedding อย่างไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-09 สร้างในบทสนทนาระหว่างทบทวนว่า model ตอบคำถามได้จริงไหม (ขั้นขยาย)
- **บทเรียนและไอเดียลูก:** –

### I-007

**ซัพพลายเออร์รู้ก่อน: ใช้งบของซัพพลายเออร์ที่ประกาศก่อน ทำนายวันประกาศงบของลูกค้ารายใหญ่**

- **ที่มา:** [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md), [Customer Momentum](papers/cards/2023-pinchuk-customer-momentum.md)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ซัพพลายเออร์เห็นคำสั่งซื้อของลูกค้ารายใหญ่ก่อนที่ลูกค้าจะรายงานงบ เพราะยอดสั่งซื้อสะท้อนแผนการผลิตและยอดขายของลูกค้า เมื่อซัพพลายเออร์ที่ประกาศงบก่อนในฤดูงบเดียวกันรายงานยอดขายหรือ guidance ข่าวนั้นจึงเป็นข่าวล่วงหน้าของลูกค้า แต่นักลงทุนและนักวิเคราะห์ของลูกค้ารายใหญ่ติดตามตัวบริษัทเอง ไม่ได้ไล่อ่านงบของซัพพลายเออร์เล็กหลายราย ข่าวจึงไหลจากหุ้นเล็กไปหุ้นใหญ่ ซึ่งเป็นทิศกลับกับ customer momentum ของ Cohen & Frazzini และช่องว่างปิดในวันที่ลูกค้าประกาศงบเอง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ค่าเฉลี่ยของ CAR3 (ผลตอบแทนผิดปกติสะสมสามวันรอบวันประกาศ) ของซัพพลายเออร์ที่ประกาศงบก่อนลูกค้าในไตรมาสเดียวกัน มีความสัมพันธ์เป็นบวกกับ CAR3 และ SUE (กำไรที่ต่างจากที่คาดเทียบกับส่วนเบี่ยงเบน) ของลูกค้าเมื่อลูกค้าประกาศงบ
  2. ความสัมพันธ์นี้ไม่มีเมื่อใช้ซัพพลายเออร์หลอก (บริษัทขนาดและอุตสาหกรรมเดียวกับซัพพลายเออร์ที่ไม่ได้ขายให้ลูกค้ารายนี้) และแรงขึ้นตามยอดขายที่ซัพพลายเออร์ขายให้ลูกค้าเทียบกับต้นทุนขายของลูกค้า ข้อนี้คำอธิบายแบบ lead-lag จากขนาดที่ Pinchuk เสนอไม่ทำนาย เพราะคำอธิบายนั้นให้หุ้นใหญ่นำหุ้นเล็ก ไม่ใช่หุ้นเล็กนำหุ้นใหญ่
  3. ราคาของลูกค้าระหว่างวันที่ซัพพลายเออร์ประกาศกับวันที่ลูกค้าประกาศ สะท้อนข่าวของซัพพลายเออร์เพียงบางส่วน ส่วนที่เหลือเห็นใน CAR3 ของลูกค้า
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน ในแต่ละไตรมาสและสำหรับลูกค้าแต่ละราย คำนวณค่าเฉลี่ย CAR3 ของซัพพลายเออร์ที่ประกาศงบก่อนลูกค้าอย่างน้อย 5 วันทำการ แบ่งเหตุการณ์ประกาศงบของลูกค้าเป็น 5 กลุ่มตามค่านี้ แล้วเทียบ CAR3 ของลูกค้าระหว่างกลุ่มบนกับกลุ่มล่าง baseline มีสองตัว คือค่าเดียวกันที่คำนวณจากซัพพลายเออร์หลอก และค่าเฉลี่ย CAR3 ของทุกบริษัทในอุตสาหกรรมของซัพพลายเออร์ที่ประกาศก่อน (ใช้คุม intra-industry information transfer) ยังไม่ต้องสร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** คู่ลูกค้า–ซัพพลายเออร์: Compustat segment files (ต้องซื้อ ตามการ์ด) หรือชุดข้อมูลของ Andrea Frazzini ที่การ์ด Ali & Hirshleifer ระบุว่าเปิดให้ฟรีถึง 2006:05 · วันประกาศงบ: Quarterly Compustat (RDQ) ที่ Pinchuk ใช้ หรือแหล่งอื่นที่ยังต้องหา · SUE ต้องใช้ประมาณการจาก I/B/E/S (ต้องซื้อ ตามการ์ด) ถ้าไม่มีให้ใช้ CAR3 อย่างเดียว · ราคารายวัน: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - ในคู่ส่วนใหญ่ ซัพพลายเออร์ประกาศงบก่อนหรือหลังลูกค้า ลูกค้าในตัวอย่างของ Cohen & Frazzini ใหญ่กว่าเปอร์เซ็นไทล์ที่ 90 ของขนาดหุ้นและอาจประกาศเร็ว เหตุการณ์ที่ซัพพลายเออร์ประกาศก่อนมีพอทดสอบไหม (การ์ด Cohen & Frazzini, Table I)
  - Pinchuk (2023) พบว่าส่วนหนึ่งของ customer momentum มาจากหุ้นใหญ่นำหุ้นเล็ก ถ้าทิศเล็กไปใหญ่ก็มีผลด้วย สองผลอยู่ร่วมกันได้อย่างไร และผลทิศกลับยังอยู่ไหมเมื่อคุมค่าเฉลี่ย CAR3 ของอุตสาหกรรม (การ์ด Pinchuk)
  - นักวิเคราะห์ของลูกค้าอาจปรับประมาณการตามงบของซัพพลายเออร์อยู่แล้ว ถ้าใช่ SUE ที่วัดจากประมาณการล่าสุดจะเล็กลง ควรวัดจากประมาณการก่อนวันที่ซัพพลายเออร์ประกาศไหม (ข้อสังเกตของผู้ช่วย)
  - หลักฐานต้นทางเป็นหุ้นสหรัฐฯ ช่วง 1981–2004 และ Pinchuk พบว่า customer momentum อ่อนลงหลังปี 2004 ทิศกลับในช่วงหลังยังเห็นไหม (การ์ด Cohen & Frazzini, การ์ด Pinchuk)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2008-cohen-economic-links.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ใช้ข้อโต้แย้งเรื่อง lead-lag จากขนาดในส่วนบรรยายของการ์ด 2023-pinchuk-customer-momentum.md
- **บทเรียนและไอเดียลูก:** –

### I-008

**ลูกค้ารายใหญ่หายจากรายชื่อ: การเปลี่ยนรายชื่อลูกค้าในรายงานประจำปีเป็นข่าวที่ตลาดอ่านช้า**

- **ที่มา:** [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Cohen & Frazzini ใช้รายชื่อลูกค้าเป็นท่อส่งข่าวจากลูกค้าไปซัพพลายเออร์ แต่การเปลี่ยนรายชื่อเองก็เป็นข่าว เมื่อลูกค้าที่เคยเกิน 10% ของยอดขายหายไปจากรายชื่อในรายงานปีถัดมา หรือมีลูกค้ารายใหม่โผล่ขึ้น ข้อมูลนี้อยู่ในหมายเหตุงบส่วน segment ที่นักลงทุนที่มีความสนใจจำกัดไม่ได้อ่าน ผู้ที่อ่านเอกสารละเอียดรู้ก่อน ส่วนราคาค่อยๆ ปรับเมื่อผลของการเสียหรือได้ลูกค้าปรากฏในยอดขายรายไตรมาสถัดๆ ไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ซัพพลายเออร์ที่ลูกค้ารายใหญ่หายไปจากรายชื่อ (ไม่นับกรณีลูกค้าถูกซื้อกิจการหรือเลิกจดทะเบียน) มีผลตอบแทนผิดปกติติดลบในเดือน +1 ถึง +6 หลังวันยื่นรายงาน และซัพพลายเออร์ที่มีลูกค้ารายใหม่มีผลตอบแทนผิดปกติเป็นบวก
  2. ปฏิกิริยาในเดือนที่ยื่นรายงานเป็นส่วนน้อยของผลรวม 6 เดือน (URC ของ Cohen & Frazzini ต่ำกว่า 1) และผลยังอยู่หลังคุมผลตอบแทนของลูกค้าเอง ข้อนี้ customer momentum แบบเดิมไม่ทำนาย เพราะเหตุการณ์นี้เกิดได้แม้ราคาของลูกค้าไม่ขยับ
  3. ผลแรงกว่าในกรณีที่การเปลี่ยนรายชื่อไม่เคยถูกพูดถึงในข่าวประกาศผลประกอบการหรือ 8-K ก่อนหน้า เทียบกับกรณีที่ประกาศชัดเจน
- **ทดสอบเล็กสุด:** ใช้รายชื่อลูกค้ารายปีกับราคารายเดือน หาเหตุการณ์ลูกค้าหายและลูกค้าใหม่ด้วยการเทียบรายชื่อปีนี้กับปีก่อน ตั้งวันเหตุการณ์เป็นวันยื่น 10-K แล้วทำ event study ผลตอบแทนสะสมผิดปกติเทียบพอร์ตอ้างอิงตามขนาดและ B/M ช่วงเดือน 0 ถึง +6 แยกสามกลุ่ม คือลูกค้าหาย ลูกค้าใหม่ และรายชื่อไม่เปลี่ยน baseline คือกลุ่มที่รายชื่อไม่เปลี่ยน ยังไม่ต้องเลือกช่วงถือ
- **ข้อมูลที่ต้องใช้:** รายชื่อลูกค้ารายปี: Compustat segment files (ต้องซื้อ ตามการ์ด) ชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) หรือดึงจากข้อความ 10-K ด้วย LLM · วันยื่น 10-K และข้อความ 8-K: SEC EDGAR ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ประวัติการควบรวมและเลิกจดทะเบียนของลูกค้า: CRSP (ต้องซื้อ) หรือแหล่งอื่นที่ยังต้องหา · ปัจจัย Fama-French จากเว็บ Ken French (ฟรี ตามการ์ด)
- **คำถามตอนทดสอบ:**
  - การเสียลูกค้ารายใหญ่มักประกาศผ่าน 8-K หรือข่าวก่อนวันยื่น 10-K หรือไม่ ถ้าใช่ วันเหตุการณ์ควรเป็นวันข่าวแรก และผลที่วัดจากวันยื่น 10-K อาจเป็นแค่ drift หลังข่าวเดิม (ข้อสังเกตของผู้ช่วย)
  - ลูกค้าที่หายจากรายชื่ออาจแค่ยอดขายตกต่ำกว่าเกณฑ์ 10% เล็กน้อย ซึ่งเป็นข่าวเบากว่าการเลิกค้าขาย แยกสองกรณีได้ไหมจากตัวเลขยอดขายปีก่อน (ข้อสังเกตของผู้ช่วย)
  - ก่อนปี 1998 ชื่อลูกค้ามักเป็นตัวย่อและต้องจับคู่ด้วย soundex กับมือ การจับคู่ชื่อผิดจะสร้างเหตุการณ์ลูกค้าหายปลอมกี่ราย (การ์ด Cohen & Frazzini, Section II)
  - ถ้าใช้ LLM ดึงรายชื่อลูกค้า โมเดลอาจรู้ผลในอนาคตจากข้อมูลฝึก ควรทดสอบแยกกับรายงานที่ยื่นหลังวันตัดข้อมูลฝึกไหม (การ์ด Gao)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2008-cohen-economic-links.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-009

**Customer momentum ข้ามเขตเวลา: ลูกค้าที่จดทะเบียนในสหรัฐฯ นำซัพพลายเออร์ใน SET**

- **ที่มา:** [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md), ความรู้ทั่วไปของผู้ช่วยเรื่องเวลาทำการของตลาดสหรัฐฯ และ SET (ต้องตรวจกับแหล่งทางการ)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]], [[thai-equity]]
- **กลไกที่สมมติ:** บริษัทใน SET หลายแห่ง เช่นกลุ่มชิ้นส่วนอิเล็กทรอนิกส์และชิ้นส่วนยานยนต์ที่ส่งออก ขายให้ลูกค้ารายใหญ่ที่จดทะเบียนในสหรัฐฯ ตลาดสหรัฐฯ ปิดก่อน SET เปิดหลายชั่วโมง ข่าวเฉพาะตัวของลูกค้าจึงรู้ครบก่อนตลาดไทยเปิด แต่นักลงทุนรายย่อยไทยซึ่งซื้อขายหุ้นเหล่านี้มากไม่ได้ติดตามหุ้นของลูกค้าต่างประเทศรายตัว และนักลงทุนต่างชาติที่ติดตามอาจซื้อได้ช้าเพราะเพดานการถือหุ้นต่างชาติหรือต้องผ่าน NVDR ช่องว่างปิดเมื่อข่าวไปถึงสื่อไทย เมื่อนักวิเคราะห์ไทยเขียนถึง หรือเมื่อซัพพลายเออร์ประกาศงบเอง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนเฉพาะตัวของลูกค้าในสหรัฐฯ วัน t (ส่วนที่เหลือหลังหัก S&P 500 และ ETF อุตสาหกรรม) ทำนายผลตอบแทนของซัพพลายเออร์ไทยตั้งแต่ราคาเปิดถึงราคาปิดของวันทำการถัดไป และผลตอบแทนสะสมอีกหลายวันต่อมา ในทิศเดียวกัน
  2. หุ้นไทยอุตสาหกรรมเดียวกันและขนาดใกล้กันที่ไม่ได้ขายให้ลูกค้ารายนั้น ไม่ตอบสนองต่อผลตอบแทนเฉพาะตัวของลูกค้า ข้อนี้คำอธิบายแบบ ‘ตลาดไทยตามตลาดสหรัฐฯ ข้ามคืน’ ไม่ทำนาย เพราะคำอธิบายนั้นให้หุ้นตอบสนองต่อดัชนี ไม่ใช่ต่อหุ้นลูกค้ารายตัว
  3. การตอบสนองช้ากว่า (สัดส่วนที่เกิดหลังวันแรกสูงกว่า) ในซัพพลายเออร์ที่สัดส่วนต่างชาติต่ำและไม่มีนักวิเคราะห์ติดตาม
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน เลือกคู่ลูกค้าสหรัฐฯ–ซัพพลายเออร์ไทยที่ยืนยันได้จากแบบ 56-1 One Report เลือกวันที่ผลตอบแทนเฉพาะตัวของลูกค้าอยู่ในช่วงบนหรือล่าง 5% (เช่นวันประกาศงบของลูกค้า) วัดผลตอบแทนผิดปกติของซัพพลายเออร์จากราคาเปิดวันทำการถัดไปถึงราคาปิดวันเดียวกัน และสะสมถึงวัน +5 และ +20 เทียบกับกลุ่มหุ้นไทยอุตสาหกรรมเดียวกันที่ไม่ใช่ซัพพลายเออร์ของลูกค้ารายนั้น baseline คือการตอบสนองของซัพพลายเออร์ต่อผลตอบแทน S&P 500 คืนเดียวกัน
- **ข้อมูลที่ต้องใช้:** ความสัมพันธ์ลูกค้า: แบบ 56-1 One Report หรือรายงานประจำปีของบริษัทไทย แหล่งรวบรวมยังต้องหา และบางบริษัทอาจไม่ระบุชื่อลูกค้า · ราคาเปิดและปิดรายวันของหุ้นไทย: แหล่งยังต้องหา ผู้ใช้ต้องดึงเอง · ราคารายวันของหุ้นสหรัฐฯ และ ETF อุตสาหกรรม: Yahoo หรือ stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · สัดส่วนต่างชาติและ NVDR รายหุ้น: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - บริษัทไทยระบุชื่อลูกค้ารายใหญ่ในเอกสารที่เปิดเผยมากน้อยแค่ไหน ถ้าไม่ระบุ จะได้คู่เพิ่มจากข่าวหรือจากรายชื่อซัพพลายเออร์ที่ลูกค้าเปิดเผยเองได้กี่คู่ (ข้อสังเกตของผู้ช่วย)
  - ราคาเปิดของ SET ดูดซับข่าวข้ามคืนไปแล้วเท่าไร ถ้าดูดซับเกือบหมด ส่วนที่เหลือระหว่างวันจะชนะค่าธรรมเนียมและ spread ของรายย่อยไทยไหม (ข้อสังเกตของผู้ช่วย, Q3)
  - ซัพพลายเออร์ไทยบางรายมีบริษัทแม่จดทะเบียนในไต้หวันหรือญี่ปุ่นซึ่งปิดตลาดก่อนช่วงบ่ายของ SET การนำของบริษัทแม่จะปนกับการนำของลูกค้าไหม ควรคุมผลตอบแทนบริษัทแม่ด้วยไหม (ข้อสังเกตของผู้ช่วย)
  - หลักฐานต้นทางเป็นหุ้นสหรัฐฯ รายเดือนช่วง 1981–2004 กลไกเดียวกันข้ามประเทศในกรอบรายวันยังเห็นไหม (การ์ด Cohen & Frazzini)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2008-cohen-economic-links.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-010

**ชื่อลูกค้าที่อ่านยาก: ความคลุมเครือของการเปิดเผยเป็นตัววัดว่าข่าวจะเดินช้าแค่ไหน**

- **ที่มา:** [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Cohen & Frazzini ต้องใช้ soundex และจับคู่ด้วยมือเพราะชื่อลูกค้าก่อนปี 1998 มักเป็นตัวย่อ และตัดลูกค้าที่จับคู่ไม่ได้แน่ชัดทิ้ง ความยากในการจับคู่นี้เกิดขึ้นระหว่างทางแต่ไม่ได้ถูกใช้ ถ้านักวิจัยยังต้องจับคู่ด้วยมือ นักลงทุนทั่วไปและฐานข้อมูลเชิงพาณิชย์ก็เชื่อมคู่นั้นได้ยากเช่นกัน ข่าวของลูกค้าที่ชื่อถูกเขียนเป็นตัวย่อ สะกดต่าง หรือไม่ระบุชื่อ จึงไหลไปหาซัพพลายเออร์ช้ากว่าคู่ที่ชื่อชัด และช่องว่างปิดเมื่อเอกสารปีต่อมาเขียนชื่อเต็มหรือเมื่อมีนักวิเคราะห์ดูทั้งคู่
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. customer momentum (ผลตอบแทนลูกค้าเดือนก่อนทำนายผลตอบแทนซัพพลายเออร์เดือนนี้) แรงกว่าในคู่ที่ชื่อลูกค้าในเอกสารเป็นตัวย่อหรือต้องจับคู่ด้วยมือ เทียบกับคู่ที่ชื่อตรงกับชื่อบริษัทในตลาดทันที
  2. ในคู่เดิม เมื่อเอกสารปีต่อมาเปลี่ยนจากตัวย่อเป็นชื่อเต็ม customer momentum ของคู่นั้นลดลงหลังการเปลี่ยน ข้อนี้คำอธิบายแบบ lead-lag จากขนาดของ Pinchuk ไม่ทำนาย เพราะขนาดสัมพัทธ์ของสองบริษัทไม่ได้เปลี่ยนตามวิธีเขียนชื่อ
  3. ความต่างในข้อ 1 ยังอยู่หลังคุมขนาดสัมพัทธ์ลูกค้า ÷ ซัพพลายเออร์ สัดส่วนยอดขาย และจำนวนนักวิเคราะห์ของซัพพลายเออร์
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน ให้คะแนนความชัดของชื่อลูกค้าแต่ละคู่เป็นสามระดับด้วยกฎตายตัว (ชื่อตรงกับชื่อบริษัทในตลาด / ตัวย่อหรือสะกดต่าง / ไม่ระบุชื่อหรือระบุแค่ประเภทลูกค้า) เรียงซัพพลายเออร์เป็น 5 กลุ่มตามผลตอบแทนลูกค้าเดือนก่อน แยกตามระดับความชัด วัดผลต่างกลุ่มบนลบกลุ่มล่างและ alpha 4 ปัจจัย baseline คือ customer momentum ของทั้งตัวอย่าง สำหรับข้อ 2 ใช้ panel ของคู่ที่เปลี่ยนวิธีเขียนชื่อ เทียบช่วงก่อนกับหลังการเปลี่ยน
- **ข้อมูลที่ต้องใช้:** ชื่อลูกค้าตามที่บริษัทเขียน: Compustat segment files (ต้องซื้อ ตามการ์ด) หรือข้อความ 10-K จาก SEC EDGAR ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ยังต้องตรวจว่าชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) เก็บชื่อดิบไว้หรือไม่ · ราคารายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง · ปัจจัยจากเว็บ Ken French (ฟรี ตามการ์ด)
- **คำถามตอนทดสอบ:**
  - ชื่อแบบตัวย่อกระจุกก่อนปี 1998 ถ้าคู่ชื่อคลุมเครือส่วนใหญ่อยู่ช่วงต้นตัวอย่าง ผลจะปนกับการเปลี่ยนช่วงเวลา ควรเทียบภายในปีเดียวกันไหม (การ์ด Cohen & Frazzini, Section II)
  - Cohen & Frazzini ตัดลูกค้าที่จับคู่ไม่ได้แน่ชัดออก กลุ่มที่ถูกตัดคือกลุ่มที่คลุมเครือที่สุด ถ้าเก็บกลับมาด้วยการจับคู่ที่ดีขึ้น ผลจะเปลี่ยนไหม (การ์ด Cohen & Frazzini, เชิงอรรถ 7)
  - ความครอบคลุมของ Pinchuk (1%–16% ของมูลค่าตลาด) ต่างจากของ Cohen & Frazzini (ราว 50%) และการ์ดบอกว่ายังไม่ได้ตรวจสาเหตุ วิธีจับคู่ชื่อที่ต่างกันเป็นส่วนหนึ่งของคำตอบไหม (การ์ด Pinchuk)
  - ถ้าใช้ LLM ช่วยให้คะแนนความชัดหรือจับคู่ชื่อ โมเดลอาจรู้ความสัมพันธ์จากข้อมูลฝึก ซึ่งทำให้ชื่อคลุมเครือดูชัดเกินจริง จะตรวจอย่างไร (การ์ด Gao)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2008-cohen-economic-links.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-011

**เงินกองทุนลดหย่อนภาษีปลายปีของไทย: หุ้นที่กองทุนกลุ่มนี้ถือร่วมกันขึ้นด้วยกันในธันวาคมแล้วกลับในต้นปี**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), ความรู้ทั่วไปของผู้ช่วยเรื่องกองทุนลดหย่อนภาษีของไทย (ThaiESG, SSF, RMF) ต้องตรวจกติกากับเอกสารทางการ
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** นักลงทุนรายย่อยไทยซื้อกองทุนลดหย่อนภาษี เช่น ThaiESG, SSF และ RMF กระจุกในช่วงปลายธันวาคมเพื่อใช้สิทธิ์ของปีภาษีนั้น ผู้จัดการกองทุนหุ้นกลุ่มนี้ได้เงินก้อนใหญ่ในไม่กี่สัปดาห์และต้องลงทุนในหุ้นไทยตามนโยบาย จึงซื้อหุ้นที่ถืออยู่แล้วพร้อมกันโดยไม่สนราคา ตามกลไก price pressure ของ Coval & Stafford ที่ Anton & Polk อ้าง หุ้นที่กองทุนกลุ่มนี้ถือร่วมกันมากจะถูกดันขึ้นด้วยกัน และเมื่อเงินหยุดไหลเข้าในเดือนมกราคม ราคาค่อยๆ กลับ ผู้ที่ปิดช่องว่างคือนักลงทุนที่ขายให้กองทุนช่วงปลายปีแล้วซื้อคืนภายหลัง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่กองทุนลดหย่อนภาษีถือร่วมกันสูง (มูลค่าที่กองทุนกลุ่มนี้ถือ ÷ free float) มีผลตอบแทนผิดปกติเป็นบวกในสองสัปดาห์สุดท้ายของธันวาคม และติดลบในมกราคมถึงกุมภาพันธ์ เทียบกับหุ้นขนาดและหมวดเดียวกันที่กองทุนกลุ่มนี้ถือน้อย
  2. ขนาดของรูปแบบนี้แปรตามยอดเงินไหลเข้าสุทธิของกองทุนลดหย่อนภาษีในธันวาคมของแต่ละปี และหลังมีกองทุน ThaiESG รูปแบบแรงขึ้นในหุ้นที่อยู่ในรายชื่อที่ ThaiESG ลงทุนได้ ข้อนี้คำอธิบายแบบ window dressing หรือ January effect ทั่วไปไม่ทำนาย เพราะคำอธิบายเหล่านั้นไม่ขึ้นกับรายชื่อหุ้นที่กองทุนกลุ่มนี้ลงทุนได้หรือขนาดเงินไหลเข้าของปีนั้น
  3. สัดส่วนที่กองทุนหุ้นทั่วไป (ไม่ใช่กองทุนลดหย่อนภาษี) ถือ ไม่ทำนายรูปแบบธันวาคม–มกราคมนี้ หลังคุมสัดส่วนที่กองทุนลดหย่อนภาษีถือแล้ว
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวันหลายปี ทุกสิ้นพฤศจิกายนแบ่งหุ้นใน SET100 เป็น 5 กลุ่มตามสัดส่วนที่กองทุนลดหย่อนภาษีถือต่อ free float (จาก holdings ล่าสุดที่เปิดเผยแล้ว ณ วันนั้น) คุมขนาดด้วยการแบ่งซ้อน วัดผลตอบแทนสะสมกลุ่มบนลบกลุ่มล่างช่วง 15–31 ธันวาคม และ 1 มกราคม–28 กุมภาพันธ์ เทียบกับผลต่างเดียวกันในช่วงอื่นของปีเป็น baseline แล้วถดถอยผลต่างรายปีกับยอดเงินไหลเข้าธันวาคมของปีนั้น
- **ข้อมูลที่ต้องใช้:** การถือครองของกองทุนลดหย่อนภาษีรายหุ้น: fund factsheet รายเดือน (มักเปิดเผยแค่หุ้นใหญ่ 5 ตัวแรก) หรือรายงานพอร์ตครึ่งปีและรายปีของกองทุน แหล่งรวบรวมยังต้องหา · ยอดเงินไหลเข้ารายเดือนแยกประเภทกองทุน: สมาคมบริษัทจัดการลงทุน (AIMC) หรือ ก.ล.ต. แหล่งยังต้องหา · รายชื่อหุ้นที่ ThaiESG ลงทุนได้ (เช่นหุ้นที่มี SET ESG Ratings): แหล่งยังต้องหา · ราคาและ free float รายวันของหุ้นไทย: แหล่งยังต้องหา ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - ผู้จัดการกองทุนอาจทยอยลงทุนเงินใหม่หรือถือเงินสดไว้ช่วงหนึ่ง เงินที่ไหลเข้าในธันวาคมถูกลงทุนจริงเมื่อไร ดูได้จากสัดส่วนเงินสดของกองทุนต้นมกราคมไหม (ข้อสังเกตของผู้ช่วย)
  - ตามที่ผู้ช่วยเข้าใจ กำไรจากการขายหุ้นใน SET ของบุคคลธรรมดาได้รับยกเว้นภาษี ถ้าจริง การขายเพื่อลดภาษี (tax-loss selling) ไม่ใช่คำอธิบายคู่แข่งในไทย ควรยืนยันกฎภาษีก่อนใช้ข้อนี้เป็นตัวแยก (ความเข้าใจของผู้ช่วย ยังไม่ได้ตรวจ)
  - Anton & Polk ใช้เฉพาะหุ้นที่ใหญ่กว่ามัธยฐาน NYSE เพราะหุ้นเล็กมีสถาบันถือน้อย การจำกัดที่ SET100 เพียงพอไหม หรือควรจำกัดที่ SET50 (การ์ด Anton & Polk, Section II.A)
  - กองทุนลดหย่อนภาษีกับกองทุนหุ้นทั่วไปถือหุ้นชุดเดียวกันมากแค่ไหน ถ้าเกือบเหมือนกัน จะแยกแรงซื้อจากเงินภาษีออกจากแรงซื้อทั่วไปได้ไหม (ข้อสังเกตของผู้ช่วย)
  - หลักฐานต้นทางเป็นกองทุนรวมสหรัฐฯ ช่วง 1980–2008 กลไกเดียวกันในตลาดไทยหลังปี 2020 ยังเห็นไหม (การ์ด Anton & Polk)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-anton-connected-stocks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-012

**มุมที่ไม่ไปด้วยกัน: หุ้นที่ขยับสวนกลุ่มที่เชื่อมด้วยเจ้าของร่วม ไปต่อแทนที่จะกลับ**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), ต่อยอดจาก [I-001](#i-001)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** กลยุทธ์ของ Anton & Polk ใช้แค่มุมบนเส้นทแยงของตาราง 5×5 คือหุ้นที่ขยับทางเดียวกับกลุ่มหุ้นที่มีกองทุนถือร่วม ซึ่งผู้เขียนตีความว่าเป็นแรงกดดันจาก flow ที่จะกลับตัว ถ้า flow ของกองทุนร่วมผลักหุ้นทุกตัวในกลุ่มไปทางเดียวกัน ส่วนที่หุ้นตัวหนึ่งขยับสวนกลุ่มของมันก็ไม่ได้มาจาก flow นั้น ไอเดียนี้สมมติว่าส่วนนี้คือข่าวเฉพาะบริษัทที่นักลงทุนที่มีความสนใจจำกัดตอบสนองช้า หุ้นในมุมนอกเส้นทแยง (ตัวเองขึ้นแต่กลุ่มลง หรือตัวเองลงแต่กลุ่มขึ้น) จึงไปต่อในทิศของตัวเองแทนที่จะกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. พอร์ต long ช่อง (ผลตอบแทนตัวเองสูง, connected return ต่ำ) และ short ช่อง (ผลตอบแทนตัวเองต่ำ, connected return สูง) ให้ผลตอบแทนเป็นบวกในช่วงถือ 1–5 เดือน ขณะที่พอร์ต CS บนเส้นทแยงยังให้ผลแบบกลับตัว
  2. หลังคุม short-term reversal และ momentum สองเส้นทแยงมีเครื่องหมายตรงข้ามกัน ข้อนี้ short-term reversal ทั่วไปไม่ทำนาย เพราะ reversal ทั่วไปให้ทุกช่องกลับตัวตามผลตอบแทนของตัวเองโดยไม่ขึ้นกับ connected return
  3. ผลของมุมนอกเส้นทแยงกระจุกในหุ้นที่มีประกาศงบในช่วงจัดอันดับ ส่วนผลกลับตัวบนเส้นทแยงกระจุกในไตรมาสที่กองทุนร่วมมี flow สุทธิมาก (PFLOW สูง)
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือนตามวิธีเดิมของ Anton & Polk (connected return 3 เดือนถ่วงด้วยอันดับการถือร่วมส่วนผิดปกติ, ข้ามหนึ่งเดือน, ถือห้าเดือนแบบ overlapping) แต่รายงานผลตอบแทนครบทั้ง 25 ช่อง แล้วเทียบพอร์ตมุมนอกเส้นทแยงกับพอร์ต CS ด้วย alpha 5 ปัจจัย (FF3 + UMD + STR) baseline คือการเรียงตามผลตอบแทนตัวเองอย่างเดียว ยังไม่ต้องปรับน้ำหนักหรือช่วงถือ
- **ข้อมูลที่ต้องใช้:** การถือครองของกองทุน: CDA/Spectrum กับ CRSP Mutual Fund ผ่าน MFLINKS (ต้องซื้อ ตามการ์ด) หรือ 13F/N-PORT จาก SEC EDGAR ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ราคารายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง · ปัจจัย FF, UMD, STR จากเว็บ Ken French (ฟรี ตามการ์ด) · วันประกาศงบ: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - จำนวนหุ้นในมุมนอกเส้นทแยงพอให้พอร์ตกระจายไหม ถ้าผลตอบแทนตัวเองกับ connected return มี correlation สูง มุมเหล่านี้จะมีหุ้นน้อย (ข้อสังเกตของผู้ช่วย)
  - Anton & Polk พบว่าฝั่ง long (ขายบังคับ) ให้ผลมากกว่า ถ้ามุมนอกเส้นทแยงขับด้วยข่าวแทน flow ความไม่สมมาตรนี้ควรหายไปหรือกลับด้าน ผลเป็นอย่างไร (การ์ด Anton & Polk)
  - ไอเดีย [I-001](#i-001) ใช้คู่จาก 13F เทรดกลับตัวข้ามหุ้น ถ้าใช้ข้อมูลชุดเดียวกัน ผลตอบแทนของมุมนอกเส้นทแยงกับพอร์ตของ [I-001](#i-001) สัมพันธ์กันแค่ไหน ([I-001](#i-001))
  - หลักฐานต้นทางคือหุ้นใหญ่สหรัฐฯ ช่วง 1980–2008 ช่วงหลังยังเห็นไหม (การ์ด Anton & Polk)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-anton-connected-stocks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-001](#i-001)
- **บทเรียนและไอเดียลูก:** –

### I-013

**Holdings รายวันของ ETF เชิงรุก: แยกการขายตามการไถ่ถอนออกจากการขายที่ผู้จัดการเลือกเอง**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Anton & Polk ต้องใช้ holdings รายไตรมาสและใช้ connected return แทน flow เพราะวัด flow โดยตรงไม่ได้ ETF เชิงรุกบางกลุ่ม เช่นกองทุนในตระกูล ARK เปิดเผย holdings ทุกวัน และจำนวนหน่วยคงค้างรายวันบอกเงินไหลเข้าออก เมื่อนักลงทุนไถ่ถอนมาก ผู้จัดการต้องลดหุ้นทุกตัวตามสัดส่วนโดยไม่สนราคา หุ้นที่กองทุนถือเป็นสัดส่วนสูงของหุ้นทั้งหมดจึงถูกกดลงพร้อมกัน และผู้ให้สภาพคล่องที่รับซื้อได้ส่วนชดเชยเมื่อราคากลับในวันต่อๆ ไป ส่วนการขายที่ผู้จัดการเลือกเองเป็นรายตัวมีมุมมองหรือข้อมูลอยู่ จึงไม่จำเป็นต้องกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่จำนวนหน่วยคงค้างลดลงมาก หุ้นที่กองทุนถือเป็นสัดส่วนสูงของหุ้นทั้งหมดมีผลตอบแทนผิดปกติติดลบในวันนั้นหรือวันถัดไป และกลับขึ้นในวัน +1 ถึง +10 ขนาดของการกลับตัวแปรตาม (สัดส่วนที่ถือ × ขนาดการไถ่ถอน)
  2. การขายที่ผู้จัดการเลือกเอง (น้ำหนักหุ้นตัวนั้นลดลงมากกว่าสัดส่วนการไถ่ถอน) ไม่ตามด้วยการกลับตัวแบบเดียวกัน ข้อนี้คำอธิบายแบบ ‘หุ้นเติบโตถูกเทขายทั้งกลุ่ม’ ไม่ทำนาย เพราะคำอธิบายนั้นไม่แยกการขายตามสัดส่วนกับการขายที่เลือก
  3. หุ้นเติบโตขนาดใกล้กันที่กองทุนไม่ได้ถือ ไม่มีรูปแบบลงแล้วกลับในวันเดียวกัน
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน แยกการเปลี่ยนจำนวนหุ้นที่กองทุนถือของแต่ละตัวเป็นส่วนตามสัดส่วนการไถ่ถอนกับส่วนที่เหลือ เลือกวันที่การไถ่ถอนอยู่ในช่วงบน 10% ทำ event study ผลตอบแทนผิดปกติวัน 0 ถึง +10 ของหุ้นที่กองทุนถือเกิน 5% ของหุ้นทั้งหมด เทียบกับหุ้นที่จับคู่ด้วยขนาด อุตสาหกรรม และผลตอบแทนย้อนหลัง baseline คือวันที่ไม่มีการไถ่ถอนมาก
- **ข้อมูลที่ต้องใช้:** holdings รายวันและจำนวนหน่วยคงค้างของ ETF เชิงรุก: เว็บของผู้ออกกองทุน แหล่งและการเข้าถึงไฟล์ย้อนหลังยังต้องตรวจ ถ้าไม่มีคลังข้อมูลเก่าต้องเริ่มเก็บเอง · จำนวนหุ้นทั้งหมดและราคารายวันของหุ้นสหรัฐฯ: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - ETF ไถ่ถอนได้ทั้งแบบเงินสดและแบบ in-kind ที่ส่งหุ้นให้ผู้ร่วมค้า (AP) แทนการขายในตลาด แรงขายจริงเกิดเมื่อไรและโดยใคร (ข้อสังเกตของผู้ช่วย)
  - ช่วงที่กองทุนถือหุ้นเป็นสัดส่วนสูงและไถ่ถอนแรงอาจกระจุกไม่กี่ปี จำนวนเหตุการณ์อิสระพอไหม (ข้อสังเกตของผู้ช่วย)
  - Anton & Polk พบว่าฝั่งขายบังคับให้ผลมากกว่าฝั่งซื้อบังคับ ในข้อมูลรายวันความไม่สมมาตรนี้ยังเห็นไหม (การ์ด Anton & Polk)
  - ไฟล์ holdings ที่เผยแพร่ในวัน t สะท้อนพอร์ต ณ สิ้นวัน t หรือต้นวัน t ต้องตรวจเวลาเผยแพร่ก่อน เพื่อไม่ใช้ข้อมูลที่ยังไม่มีในวันนั้น (เช็กลิสต์บัญชีหน้างานข้อ 1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-anton-connected-stocks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-014

**ผู้จัดการดาวเด่นลาออก: แรงขายที่รู้ล่วงหน้าในหุ้นที่กองทุนถือกระจุก**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Anton & Polk ใช้เหตุการณ์อื้อฉาวปี 2003 ครั้งเดียวเป็นการทดลองธรรมชาติ ซึ่งกองทุนที่เกี่ยวข้องเสียเงินทุน 14.1% ในหนึ่งปี แต่เหตุการณ์ที่ทำให้เงินไหลออกแบบคาดได้ล่วงหน้าเกิดซ้ำได้ เช่นผู้จัดการกองทุนที่มีชื่อเสียงลาออก นักลงทุนทยอยไถ่ถอนเป็นเดือน ไม่ใช่วันเดียว กองทุนต้องขายหุ้นที่ถือตามสัดส่วน หุ้นที่กองทุนถือเป็นสัดส่วนสูงของหุ้นทั้งหมดจึงเจอแรงขายต่อเนื่อง ผู้ที่อ่านประกาศเปลี่ยนผู้จัดการรู้ก่อนว่าแรงขายจะมา และราคากลับเมื่อแรงขายหมด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังประกาศเปลี่ยนผู้จัดการของกองทุนขนาดใหญ่ เงินไหลออกของกองทุนนั้นในเดือน +1 ถึง +6 มากกว่ากองทุนเทียบเคียงที่ไม่ได้เปลี่ยนผู้จัดการ
  2. หุ้นที่กองทุนนั้นถือเป็นสัดส่วนสูงของหุ้นทั้งหมดมีผลตอบแทนผิดปกติติดลบในช่วงเงินไหลออก และกลับขึ้นหลังเงินไหลออกหยุด ข้อนี้คำอธิบายที่ว่า ‘ผู้จัดการลาออกเพราะพอร์ตแย่’ ไม่ทำนาย เพราะถ้าหุ้นแย่จริง ราคาไม่ควรกลับขึ้น
  3. ผลไม่มีเมื่อกองทุนเล็ก หรือเมื่อมูลค่าที่กองทุนถือเทียบกับปริมาณซื้อขายรายวันของหุ้นต่ำ
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน รวบรวมประกาศเปลี่ยนผู้จัดการของกองทุนหุ้นเชิงรุกที่สินทรัพย์อยู่ในกลุ่มบนสุด 10% ของตัวอย่าง ใช้ holdings ล่าสุดที่เปิดเผยก่อนประกาศ เลือกหุ้นที่กองทุนถือเกิน 1% ของหุ้นทั้งหมด วัดผลตอบแทนสะสมผิดปกติเดือน 0 ถึง +12 เทียบกับหุ้นจับคู่ด้วยขนาด B/M และผลตอบแทนย้อนหลัง baseline คือหุ้นที่กองทุนเทียบเคียง (ไม่มีการเปลี่ยนผู้จัดการ) ถือในสัดส่วนใกล้กัน
- **ข้อมูลที่ต้องใช้:** ประกาศเปลี่ยนผู้จัดการ: เอกสารแก้ไขหนังสือชี้ชวน (prospectus supplement) บน SEC EDGAR ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง หรือข่าว แหล่งรวบรวมยังต้องหา · holdings: N-PORT/13F จาก SEC EDGAR (ผู้ใช้ต้องดึงเอง) หรือ CDA/Spectrum (ต้องซื้อ ตามการ์ด) · เงินไหลเข้าออก: CRSP Mutual Fund (ต้องซื้อ ตามการ์ด) หรือคำนวณจาก TNA ตามสูตร Coval–Stafford ที่การ์ดให้ไว้
- **คำถามตอนทดสอบ:**
  - ประกาศลาออกมักมาพร้อมข่าวอื่นของกองทุน เช่นผลงานแย่ต่อเนื่อง เงินไหลออกเริ่มก่อนประกาศแล้วหรือไม่ ถ้าเริ่มก่อน วันเหตุการณ์ควรเป็นวันไหน (ข้อสังเกตของผู้ช่วย)
  - กองทุนอาจขายหุ้นสภาพคล่องสูงก่อนแทนการขายตามสัดส่วน ซึ่งต่างจากภาพที่ flow ผลักหุ้นทุกตัวพร้อมกัน holdings ไตรมาสถัดไปแสดงแบบไหน (การ์ด Anton & Polk, กลไกที่ผู้เขียนอ้าง)
  - เหตุการณ์ที่กองทุนใหญ่พอจะกระทบราคามีกี่ครั้งต่อปี (ข้อสังเกตของผู้ช่วย)
  - ในตลาดไทย มีเหตุการณ์คล้ายกัน เช่นกองทุนใหญ่เปลี่ยนผู้จัดการหรือเลิกกองทุน ที่ข้อมูลเปิดเผยพอทดสอบไหม (ข้อสังเกตของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-anton-connected-stocks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-015

**ETF หุ้นไทยที่ซื้อขายในสหรัฐฯ: แรงซื้อขายช่วงที่ SET ปิดถูกส่งมาที่ราคาเปิด แล้วกลับตัวระหว่างวัน**

- **ที่มา:** [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md), ความรู้ทั่วไปของผู้ช่วยเรื่อง ETF หุ้นไทยที่จดทะเบียนในสหรัฐฯ เช่น iShares MSCI Thailand ETF (ticker THD) ต้องตรวจรายละเอียดกับผู้ออกกองทุน
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]], [[thai-equity]]
- **กลไกที่สมมติ:** ETF ที่ถือหุ้นไทยแต่ซื้อขายในสหรัฐฯ เช่น THD ซื้อขายตอนที่ SET ปิด นักลงทุนต่างชาติที่อยากเพิ่มหรือลดน้ำหนักไทยซื้อขาย ETF ตัวนี้ในเวลาสหรัฐฯ ผู้ดูแลสภาพคล่องที่รับฝั่งตรงข้ามต้องปิดความเสี่ยงด้วยการซื้อขายหุ้นในตะกร้าเมื่อ SET เปิดเช้าวันถัดไป แรงกดดันจึงไปถึงราคาเปิดของหุ้นในตะกร้าพร้อมกัน ตามกลไก arbitrage ที่ Da & Shive อธิบาย ถ้าแรงซื้อขายนั้นไม่ได้มาจากข่าวพื้นฐาน ราคาที่ถูกดันตอนเปิดจะกลับระหว่างวันหรือวันถัดไปเมื่อผู้ให้สภาพคล่องในไทยรับส่วนเกินไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนส่วนเกินของ THD ในเวลาสหรัฐฯ (หลังหักส่วนที่อธิบายได้ด้วย EEM, S&P 500 และค่าเงินบาท) ทำนาย gap ตอนเปิดของหุ้นในตะกร้า MSCI Thailand ในทิศเดียวกัน
  2. ส่วนของ gap ที่ทำนายได้จาก THD กลับตัวในช่วงราคาเปิดถึงราคาปิดของวันเดียวกันหรือวันถัดไป และกลับตัวมากในหุ้นที่ THD ถือเป็นสัดส่วนสูงของ free float ข้อนี้คำอธิบายแบบ ‘นักลงทุนสหรัฐฯ รู้ข่าวก่อน’ ไม่ทำนาย เพราะถ้าเป็นข่าว gap ไม่ควรกลับ
  3. หุ้นไทยขนาดและหมวดใกล้กันที่ไม่อยู่ในตะกร้าไม่มีการกลับตัวแบบนี้ และผลแรงขึ้นในวันที่จำนวนหน่วยคงค้างของ THD เปลี่ยนมาก (มีการสร้างหรือไถ่ถอนหน่วย)
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน คำนวณผลตอบแทนของ THD จากราคาปิดถึงราคาปิดในเวลาสหรัฐฯ ถดถอยกับ EEM, S&P 500 และค่าเงินบาท เก็บ residual แบ่งวันเป็น 5 กลุ่มตาม residual แล้ววัดผลตอบแทนเฉลี่ยจากราคาปิดถึงราคาเปิด และจากราคาเปิดถึงราคาปิดของวันทำการถัดไปใน SET ของพอร์ตหุ้นในตะกร้า (ถ่วงตามน้ำหนักใน THD) เทียบกับพอร์ตหุ้นที่ไม่อยู่ในตะกร้า baseline คือวันที่ residual อยู่กลุ่มกลาง
- **ข้อมูลที่ต้องใช้:** ราคา NAV จำนวนหน่วยคงค้าง และ holdings ของ THD: เว็บผู้ออกกองทุน หรือ Yahoo ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ราคาเปิดและปิดรายวันของหุ้นไทยและ free float: แหล่งยังต้องหา ผู้ใช้ต้องดึงเอง · EEM, S&P 500 และ USD/THB รายวัน: Yahoo หรือ stooq ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - Da & Shive เลือกไม่ใช้ส่วนต่างราคา ETF กับ NAV เพราะวัดคนละเวลา สำหรับ THD ช่องว่างเวลานี้ยาวราวครึ่งวัน ส่วนต่างจึงรวมข่าวโลกหลัง SET ปิดด้วย การหักด้วย EEM, S&P 500 และค่าเงินบาทแยกข่าวออกได้พอไหม (การ์ด Da & Shive, เชิงอรรถ 6)
  - ข่าวการเมืองหรือนโยบายของไทยที่ออกนอกเวลาทำการทำให้ส่วนเกินของ THD เป็นข่าวจริง ควรตัดวันที่มีข่าวใหญ่ออก หรือใช้วันเหล่านั้นเป็นกลุ่มเทียบ (ข้อสังเกตของผู้ช่วย)
  - THD มีขนาดเท่าไรเทียบกับ free float ของหุ้นไทยแต่ละตัว ถ้าเล็กมาก แรงกดดันอาจเล็กกว่าค่าธรรมเนียมและ spread ของรายย่อยไทย ขนาดผลที่วัดได้ชนะต้นทุนไหม (ข้อสังเกตของผู้ช่วย, Q3)
  - หลักฐานต้นทางเป็น ETF หุ้นในประเทศสหรัฐฯ ช่วง 2006–2013 ที่ซื้อขายพร้อมกับหุ้นในตะกร้า กลไกข้ามเขตเวลายังเป็นแบบเดียวกันไหม (การ์ด Da & Shive)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-da-etf-comovement.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-016

**หุ้นอื่นเต้นตาม bellwether: วันประกาศงบของหุ้นยักษ์ดันหุ้นอื่นใน ETF เดียวกันผ่าน arbitrage แล้วกลับตัว**

- **ที่มา:** [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q2, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Da & Shive ดูแรงที่ส่งจาก ETF ไปหาหุ้น ไอเดียนี้ดูทิศกลับ คือข่าวของหุ้นใหญ่ตัวหนึ่งไหลเข้า ETF แล้วไหลออกไปหาหุ้นอื่นในตะกร้า เมื่อหุ้นยักษ์ที่มีน้ำหนักสูงใน ETF อุตสาหกรรมประกาศงบ นักลงทุนที่อยากปรับ exposure เร็วซื้อขาย ETF แทนหุ้นตัวนั้น ผู้ทำ arbitrage ต้องซื้อขายหุ้นทุกตัวในตะกร้าตามน้ำหนัก หุ้นอื่นจึงขยับตามแม้ข่าวไม่เกี่ยวกับธุรกิจของมัน ส่วนที่ขยับตามโดยไม่มีพื้นฐานกลับในไม่กี่วัน ขณะที่หุ้นที่เกี่ยวข้องทางธุรกิจกับหุ้นยักษ์จริงไม่กลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันประกาศงบของหุ้นยักษ์ หุ้นอื่นใน ETF ขยับทิศเดียวกันตามสัดส่วน (น้ำหนักใน ETF × turnover ของ ETF วันนั้น) มากกว่าหุ้นอุตสาหกรรมเดียวกันที่ไม่อยู่ใน ETF หรืออยู่ใน ETF น้อยกว่า
  2. ส่วนที่ขยับตามกลับตัวในวัน +1 ถึง +5 เฉพาะในหุ้นที่ไม่มีความเกี่ยวข้องทางธุรกิจกับหุ้นยักษ์ (ไม่ใช่ลูกค้า ซัพพลายเออร์ หรือคู่แข่งโดยตรง) ข้อนี้คำอธิบายแบบ read-through ของข่าวพื้นฐานไม่ทำนาย เพราะ read-through ไม่ควรกลับและไม่ควรขึ้นกับน้ำหนักใน ETF
  3. lagged beta ของหุ้นที่ไม่เกี่ยวข้องต่อหุ้นยักษ์ในช่วงประกาศงบเป็นลบ (ขยับเกินแล้วกลับ) ตามตรรกะของ Da & Shive
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน เลือกหุ้นยักษ์ที่มีน้ำหนักสูงสุดใน ETF อุตสาหกรรมใหญ่ไม่กี่กอง ทำ event study รอบวันประกาศงบ วัดผลตอบแทนผิดปกติวัน 0 และวัน +1 ถึง +5 ของหุ้นอื่นในตะกร้า แบ่งตามน้ำหนักรวมในกลุ่ม ETF ที่ถือหุ้นยักษ์ และตามว่ามีความเกี่ยวข้องทางธุรกิจหรือไม่ เทียบกับหุ้นอุตสาหกรรมเดียวกันนอกตะกร้า baseline คือวันปกติที่หุ้นยักษ์ขยับขนาดใกล้กันโดยไม่มีประกาศงบ
- **ข้อมูลที่ต้องใช้:** holdings และปริมาณซื้อขายรายวันของ ETF: การ์ดใช้ CRSP (ต้องซื้อ) แหล่งทางเลือกเช่นเว็บผู้ออกกองทุนยังต้องหา · วันประกาศงบ: แหล่งยังต้องหา · ราคารายวัน: Yahoo หรือ stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ความเกี่ยวข้องทางธุรกิจ: คู่ลูกค้า–ซัพพลายเออร์ของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) หรือความคล้ายของ 10-K ซึ่งแหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - Da & Shive ประมาณ holdings รายวันจาก holdings รายไตรมาส โดยอ้างว่า ETF ค่ามัธยฐานเปลี่ยนพอร์ตปีละ 0.25 ครั้ง กับ ETF อุตสาหกรรมที่น้ำหนักหุ้นยักษ์เปลี่ยนเร็วตามราคา วิธีนี้ยังพอใช้ไหม (การ์ด Da & Shive, หน้า 5)
  - การแยก ‘เกี่ยวข้องทางธุรกิจ’ กับ ‘ไม่เกี่ยวข้อง’ ขึ้นกับข้อมูลความสัมพันธ์ที่มี ถ้าข้อมูลพลาดความเกี่ยวข้องจริง ผลกลับตัวจะถูกลดทอนแค่ไหน (ข้อสังเกตของผู้ช่วย)
  - หุ้นยักษ์ช่วงหลังมีน้ำหนักใน ETF มากกว่าช่วง 2006–2013 ที่ Da & Shive ศึกษา ผลแปรตามน้ำหนักตามที่ทำนายไหม (การ์ด Da & Shive)
  - ในตลาดไทย หุ้นใหญ่ที่มีน้ำหนักสูงใน SET50 กับ SET50 Index Futures สร้างรูปแบบคล้ายกันไหม (ข้อสังเกตของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-da-etf-comovement.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-017

**ใช้เครื่องหมายของ lagged beta เป็นลายนิ้วมือของ flow เพื่อเลือกหุ้นให้ triangulated stat arb**

- **ที่มา:** [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md), [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Da & Shive ใช้เครื่องหมายของ lagged market beta แยกแรงกดดันราคาที่กลับตัว (ลบ) ออกจากข่าวที่เข้าช้า (บวก) แต่ใช้เพื่อยืนยันกลไกเท่านั้น ไม่ได้ใช้เลือกหุ้น ส่วนโพสต์ The Wisdom of Very Small Crowds ของ Robot Wealth บอกว่าจุดอ่อนใหญ่ที่สุดของ triangulated stat arb คือ network ของ z-score แยก flow ออกจากข่าวพื้นฐานไม่ได้ ถ้าหุ้นบางตัวถูก flow จาก ETF และกองทุนที่ซื้อขายเป็นตะกร้าผลักเป็นประจำ การเบี่ยงของมันจากเครือข่ายมักเป็น flow ที่กลับตัว ส่วนหุ้นที่ข่าวเข้าช้า การเบี่ยงมักเป็นข่าวที่ยังไปต่อ เครื่องหมายของ lagged beta ย้อนหลังจึงบอกล่วงหน้าได้ว่าสัญญาณกลับตัวของหุ้นตัวไหนควรใช้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เครื่องหมายของผลรวม lagged beta (lag 1–4 วัน) ของหุ้นแต่ละตัวคงอยู่ข้ามเดือน หุ้นที่ลบในเดือน t เป็นลบในเดือน t+1 บ่อยกว่าที่การสุ่มให้
  2. ผลตอบแทน 1–5 วันของสัญญาณกลับตัวแบบ triangulated (z-score ของหุ้นเทียบเครือข่ายคู่) ในหุ้นที่ lagged beta ลบ สูงกว่าในหุ้นที่ lagged beta บวก และในหุ้นที่ lagged beta บวก สัญญาณให้ผลกลับทิศ (หุ้นไปต่อ)
  3. ความต่างในข้อ 2 ยังอยู่หลังคุมขนาด turnover และ Wtd ETF turnover ข้อนี้คำอธิบายที่ว่า lagged beta เป็นแค่ตัวแทนสภาพคล่องไม่ทำนาย
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน ทุกสิ้นเดือนประมาณ lagged beta ของแต่ละหุ้นจากสมการแบบ Da & Shive (ผลตอบแทนตลาดวันเดียวกันและย้อนหลัง 1–4 วัน) ด้วยข้อมูล 6 เดือนก่อนหน้า แบ่งหุ้นเป็นสามกลุ่มตามผลรวม lagged beta ในเดือนถัดไปสร้างสัญญาณกลับตัวแบบง่าย (ผลต่างผลตอบแทน 5 วันของหุ้นกับค่าเฉลี่ยของคู่ในเครือข่าย แปลงเป็น z-score) แล้ววัดผลตอบแทน 1 และ 5 วันของพอร์ต long–short ในแต่ละกลุ่ม baseline คือสัญญาณเดียวกันกับทุกหุ้นโดยไม่แบ่งกลุ่ม ยังไม่ต้องจูน threshold
- **ข้อมูลที่ต้องใช้:** ราคารายวันของหุ้นและดัชนีตลาด: CRSP (ต้องซื้อ ตามการ์ด) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · Wtd ETF turnover ต้องใช้ holdings และปริมาณซื้อขายของ ETF ซึ่งการ์ดใช้ CRSP Mutual Fund (ต้องซื้อ) แหล่งทางเลือกยังต้องหา · เครือข่ายคู่หุ้นแบบ Robot Wealth สร้างจากราคาได้
- **คำถามตอนทดสอบ:**
  - lagged beta จากข้อมูล 6 เดือนมี noise สูง เครื่องหมายคงอยู่จริงไหม (ข้อ 1 ตอบได้ก่อนทำส่วนอื่น) (ข้อสังเกตของผู้ช่วย)
  - Da & Shive วัด lagged beta ต่อผลตอบแทนตลาด ส่วน stat arb ใช้การเบี่ยงจากเครือข่ายคู่ ควรวัด lagged beta ต่อตลาดหรือต่อค่าเฉลี่ยของเครือข่ายของหุ้นตัวนั้น (การ์ด Da & Shive, สมการ 12)
  - หุ้นที่ซื้อขายบางมีราคาค้าง ซึ่งทำให้ lagged beta เป็นบวกจากการซื้อขายไม่พร้อมกัน ไม่ใช่จากข่าวเข้าช้า กลุ่ม ‘ข่าวเข้าช้า’ จะปนกับหุ้นสภาพคล่องต่ำไหม โดยเฉพาะถ้าใช้กับหุ้นไทย (ข้อสังเกตของผู้ช่วย)
  - ไอเดีย [I-003](#i-003) ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรด ข้อนี้ใช้พฤติกรรมราคาของหุ้นเองแทน ถ้าทดสอบทั้งสองแบบ ผลสอดคล้องกันไหม ([I-003](#i-003))
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-da-etf-comovement.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วน “ทำอะไร” ของการ์ด 2026-robotwealth-small-crowds.md
- **บทเรียนและไอเดียลูก:** –

### I-018

**วันหมดอายุ SET50 Index Futures: หุ้นใน SET50 ถูกดันตอนปิดตลาดด้วยการปิดสถานะ arbitrage แล้วกลับวันถัดไป**

- **ที่มา:** [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md), ความรู้ทั่วไปของผู้ช่วยเรื่อง SET50 Index Futures ใน TFEX ต้องตรวจวิธีคำนวณราคาที่ใช้ชำระราคาวันหมดอายุกับเอกสารของ TFEX
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** Da & Shive แสดงว่าการทำ arbitrage ระหว่าง ETF กับตะกร้าส่งแรงกดดันไปยังหุ้นทุกตัวในตะกร้าพร้อมกัน ในตลาดไทย เครื่องมือหลักที่ใช้ทำ arbitrage กับตะกร้าหุ้นคือ SET50 Index Futures ผู้ที่ถือตะกร้าหุ้นคู่กับ short futures (หรือกลับกัน) ต้องปิดหรือโรลสถานะเมื่อสัญญาหมดอายุ และมักซื้อขายตะกร้าในช่วงเวลาที่ใช้คำนวณราคาชำระโดยไม่สนราคา หุ้นใน SET50 จึงถูกดันพร้อมกันตอนปิดในวันหมดอายุ แล้วกลับในวันถัดไปเมื่อแรงนี้หายไป ทิศของแรงเดาได้จาก basis ก่อนหมดอายุ ถ้า futures แพงกว่ามูลค่ายุติธรรม (หลังหักเงินปันผลที่คาด) แปลว่ามีคนถือตะกร้าคู่กับ short futures ซึ่งต้องขายตะกร้าตอนหมดอายุ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันหมดอายุ ผลต่างผลตอบแทนระหว่างหุ้น SET50 อันดับท้าย (ราวอันดับ 41–50) กับหุ้นนอก SET50 ขนาดใกล้กัน (ราวอันดับ 51–60) มีทิศตามที่ basis ก่อนหมดอายุทำนาย และผลต่างนี้กลับในวันทำการถัดไป
  2. วันที่ไม่ใช่วันหมดอายุแต่ตลาดขยับขนาดใกล้กันไม่มีรูปแบบนี้ และหุ้นนอก SET50 สองกลุ่ม (เช่นอันดับ 61–70 กับ 71–80) ไม่มีผลต่างแบบนี้ ข้อนี้คำอธิบายแบบข่าวไม่ทำนาย เพราะข่าวไม่ได้มาตามปฏิทินหมดอายุและไม่แยกตามการเป็นสมาชิก SET50
  3. ถ้าการยืมหุ้นมาขายในไทยทำยากกว่าการถือหุ้น แรงขายตอนหมดอายุหลัง basis สูงเห็นชัดกว่าแรงซื้อหลัง basis ต่ำ และขนาดของผลแปรตาม open interest ก่อนหมดอายุ
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวันหลายปี ทุกวันหมดอายุแบ่งหุ้นเป็นกลุ่ม A (SET50 อันดับ 41–50), B (นอก SET50 อันดับ 51–60) และ C (SET50 ส่วนที่เหลือ) ตามแนว A/B/C ของ Da & Shive วัด R_A − R_B ในวันหมดอายุและในวันถัดไป แบ่งวันหมดอายุตามเครื่องหมายของ basis เทียบมูลค่ายุติธรรมเมื่อวันทำการก่อนหน้า baseline คือ R_A − R_B ในวันที่ไม่ใช่วันหมดอายุ ถ้ามีราคาระหว่างวันให้แยกช่วงปิดตลาดออกมาดู
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวัน open interest และวันหมดอายุของ SET50 Index Futures: TFEX แหล่งยังต้องหา · ดัชนี SET50 รายวัน เงินปันผลที่คาด และรายชื่อสมาชิกตามช่วงเวลา: แหล่งยังต้องหา · ราคาหุ้นไทยรายวัน (และระหว่างวันถ้ามี): แหล่งยังต้องหา ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - ราคาชำระของ SET50 Index Futures คำนวณจากช่วงเวลาไหนของวันหมดอายุ ถ้าเป็นค่าเฉลี่ยช่วงท้ายตลาด ราคาปิดรายวันจะเห็นแรงนี้ไหม หรือต้องใช้ราคาระหว่างวัน (ข้อสังเกตของผู้ช่วย)
  - ผู้ทำ arbitrage อาจโรลไปสัญญาถัดไปแทนการปิดสถานะ ถ้าโรลเป็นส่วนใหญ่ แรงซื้อขายตะกร้าในวันหมดอายุจะเล็กลง ดูสัดส่วนการโรลได้จาก open interest ของสัญญาถัดไปไหม (ข้อสังเกตของผู้ช่วย)
  - หุ้นอันดับ 41–50 กับ 51–60 อาจต่างกันในเรื่องอื่น เช่นสัดส่วนต่างชาติหรือ NVDR ควรคุมไหม (ข้อสังเกตของผู้ช่วย)
  - หลักฐานต้นทางเป็น ETF ของ S&P 400 ในสหรัฐฯ ช่วง 2006–2013 ตลาดไทยที่ใช้ futures เป็นเครื่องมือหลักเห็นกลไกเดียวกันไหม (การ์ด Da & Shive, Section 3.2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-da-etf-comovement.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-019

**เส้นทางเต็มของ spillover: ตามดูตั้งแต่เดือนแรกถึงเดือนที่ 36 ว่า connected-stock momentum หยุดหรือกลับตัว**

- **ที่มา:** [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Ali & Hirshleifer วัดผลแค่เดือนถัดไป และอธิบายว่าเป็นข่าวพื้นฐานที่ไหลช้าเพราะนักลงทุนและนักวิเคราะห์มีความสนใจจำกัด ไอเดียนี้ยึดคำอธิบายนั้นแล้วตามดูเส้นทางเต็ม ถ้าเป็นข่าวจริงที่เข้าช้า ราคาหุ้นที่เชื่อมกันจะไล่ตามแล้วหยุด ไม่ย้อนกลับ และกำไรที่ประกาศครั้งถัดไปจะยืนยันทิศเดียวกัน คำอธิบายคู่แข่งคือนักลงทุนไล่ซื้อหุ้นที่เพื่อนบ้านขึ้นเกินพื้นฐาน ซึ่งทำให้ราคากลับในระยะยาว แบบเดียวกับที่ Anton & Polk เห็นในหุ้นที่มีเจ้าของร่วม
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนสะสมของพอร์ต long–short ตาม CS RET (ผลตอบแทนเดือนก่อนของหุ้นที่เชื่อมด้วยนักวิเคราะห์ร่วม ถ่วงด้วยจำนวนนักวิเคราะห์ร่วม) เพิ่มในเดือนที่ 1 ค่อยๆ แบนในเดือน 2–12 และไม่ลดลงในเดือน 13–36
  2. CS RET ทำนาย SUE (กำไรที่ต่างจากที่คาดเทียบกับส่วนเบี่ยงเบน) ของหุ้นเป้าหมายในการประกาศงบครั้งถัดไปในทิศเดียวกัน ข้อนี้คำอธิบายแบบไล่ซื้อเกินพื้นฐานไม่ทำนาย เพราะคำอธิบายนั้นไม่ให้ CS RET มีข้อมูลเรื่องกำไรจริง และให้ราคากลับในระยะยาว
  3. สัดส่วนของผลตอบแทนที่เกิดในเดือนแรกสูงกว่าในคู่ที่การเชื่อมโยงซ้อนกับความเชื่อมโยงแบบเดิม (อุตสาหกรรม ลูกค้า–ซัพพลายเออร์) ซึ่งตลาดคุ้นเคยกว่า
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน เรียงหุ้นเป็น 5 กลุ่มตาม CS RET เดือนก่อนตามวิธีของการ์ด แล้วติดตามผลตอบแทนสะสมของพอร์ตกลุ่มบนลบกลุ่มล่างในเวลาเหตุการณ์เดือน +1 ถึง +36 แบบไม่ปรับพอร์ต พร้อมถดถอย SUE ไตรมาสถัดไปกับ CS RET แบบ Fama-MacBeth baseline คือเส้นเวลาเดียวกันของ industry momentum และของ price momentum ของหุ้นตัวเอง
- **ข้อมูลที่ต้องใช้:** การวิเคราะห์ร่วม: I/B/E/S detail file (ต้องซื้อ ตามการ์ด) · ราคารายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง · SUE ต้องใช้ประมาณการหรือกำไรรายไตรมาสจาก I/B/E/S หรือ Compustat (ต้องซื้อ ตามการ์ด) · ความเชื่อมโยงแบบเดิม: คู่ลูกค้า–ซัพพลายเออร์ของ Frazzini และ text-based industry ของ Hoberg (ฟรี ตามการ์ด)
- **คำถามตอนทดสอบ:**
  - การ์ดบอกว่าราวครึ่งหนึ่งของความเชื่อมโยงซ้อนกับความเชื่อมโยงแบบเดิม ส่วนที่ไม่ซ้อนมีพอให้แยกทดสอบข้อ 3 ไหม (การ์ด Ali & Hirshleifer, Table 1)
  - พอร์ตที่ติดตามนาน 36 เดือนปนกับ momentum และ long-term reversal ของหุ้นตัวเอง ต้องคุมด้วย factor อะไรบ้าง (ข้อสังเกตของผู้ช่วย)
  - Ali & Hirshleifer ตั้งสมมติฐานคู่แข่งไว้ว่าผลอาจหายภายในเดือนเดียวเพราะนักวิเคราะห์ส่งข่าวเร็ว ถ้าผลกระจุกในไม่กี่วันแรกของเดือน ขนาดผลพอชนะค่าธรรมเนียมรายย่อยไหม (การ์ด Ali & Hirshleifer, Section 1, Q3)
  - หลักฐานต้นทางคือหุ้นสหรัฐฯ 1984–2015 ช่วงหลังยังเห็นไหม (การ์ด Ali & Hirshleifer)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-ali-shared-analyst-coverage.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-020

**นักวิเคราะห์ยุ่ง ข่าวเดินช้า: วันที่บริษัทในความดูแลของนักวิเคราะห์ร่วมประกาศงบพร้อมกันหลายตัว**

- **ที่มา:** [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ถ้านักวิเคราะห์ที่ดูทั้งสองบริษัทเป็นคนส่งข่าวจากบริษัทหนึ่งไปอีกบริษัท ความเร็วของการส่งขึ้นกับเวลาว่างของเขา ในฤดูประกาศงบ นักวิเคราะห์คนหนึ่งอาจมีบริษัทในความดูแลประกาศงบหลายตัวในวันเดียว เมื่อบริษัท A ประกาศงบในวันที่นักวิเคราะห์ร่วมของ A กับ B ยุ่ง เขาจะปรับประมาณการของ B ช้าลง และนักลงทุนที่อาศัยรายงานของนักวิเคราะห์ก็รู้ช้าตาม ข่าวของ A จึงไหลไปถึงราคาของ B ช้ากว่าปกติ ช่องว่างปิดเมื่อนักวิเคราะห์ว่างพอจะปรับประมาณการของ B
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังบริษัท A ประกาศงบ ผลตอบแทนผิดปกติของหุ้น B ที่เชื่อมด้วยนักวิเคราะห์ร่วมในวัน +2 ถึง +40 (drift ในทิศข่าวของ A) ใหญ่กว่าเมื่อนักวิเคราะห์ร่วมยุ่ง (จำนวนบริษัทอื่นในความดูแลของเขาที่ประกาศงบภายใน ±2 วันสูง)
  2. ระยะเวลาก่อนนักวิเคราะห์ร่วมปรับประมาณการของ B หลังข่าวของ A ยาวขึ้นในวันที่ยุ่ง ซึ่งวัดได้โดยตรงจาก I/B/E/S
  3. ผลข้อ 1 ยังอยู่หลังคุมจำนวนบริษัททั้งตลาดที่ประกาศงบในวันเดียวกัน ข้อนี้คำอธิบายแบบนักลงทุนทั้งตลาดว่อกแว่กในวันที่ข่าวเยอะไม่ทำนาย เพราะคำอธิบายนั้นขึ้นกับข่าวทั้งตลาด ไม่ใช่ภาระของนักวิเคราะห์คนที่เชื่อมคู่นั้น
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน สำหรับทุกการประกาศงบของบริษัท A หาหุ้น B ที่มีนักวิเคราะห์ร่วม คำนวณภาระของนักวิเคราะห์ร่วมเป็นจำนวนบริษัทอื่นในความดูแลที่ประกาศภายใน ±2 วัน แบ่งเหตุการณ์เป็นสามกลุ่มตามภาระ (แบ่งซ้อนกับจำนวนประกาศทั้งตลาด) แล้ววัดผลตอบแทนผิดปกติสะสมของ B วัน +2 ถึง +40 คูณด้วยเครื่องหมายของ CAR3 ของ A baseline คือกลุ่มภาระต่ำ
- **ข้อมูลที่ต้องใช้:** นักวิเคราะห์รายคนและเวลาปรับประมาณการ: I/B/E/S detail file (ต้องซื้อ ตามการ์ด) · วันประกาศงบ: I/B/E/S หรือ Compustat (ต้องซื้อ ตามการ์ด) หรือแหล่งอื่นที่ยังต้องหา · ราคารายวัน: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - นักวิเคราะห์ที่ดูบริษัทในอุตสาหกรรมเดียวกันมักมีบริษัทประกาศงบวันใกล้กันอยู่แล้ว ภาระสูงจึงอาจเป็นแค่ตัวแทนของ ‘ข่าวในอุตสาหกรรมเยอะ’ จะแยกด้วยอะไร (ข้อสังเกตของผู้ช่วย)
  - ถ้าคู่หนึ่งมีนักวิเคราะห์ร่วมหลายคน ภาระควรวัดจากคนที่ว่างที่สุดหรือค่าเฉลี่ย (ข้อสังเกตของผู้ช่วย)
  - Ali & Hirshleifer พบว่าการปรับประมาณการของนักวิเคราะห์เองก็ตามกันช้า ข้อ 2 แยกผลนั้นตามภาระ ถ้า Table 9 ของงานไม่แยกตามภาระ ผลใหม่จะต่างจากผลเดิมแค่ไหน (การ์ด Ali & Hirshleifer, Table 9)
  - drift 40 วันในหุ้นรายตัวต้องชนะค่าธรรมเนียมและ spread ของรายย่อย ขนาดผลขั้นต่ำที่ต้องการคือเท่าไร (ข้อสังเกตของผู้ช่วย, Q3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-ali-shared-analyst-coverage.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-021

**นักวิเคราะห์ปรับคำแนะนำทั้งกลุ่มในวันเดียว: ส่วนที่หุ้นในความดูแลขยับด้วยกันกลับตัว**

- **ที่มา:** [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, กลับทิศ
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Ali & Hirshleifer ใช้เส้นเชื่อมจากนักวิเคราะห์เป็นท่อของข่าวพื้นฐานที่เดินช้า แต่เส้นเดียวกันอาจเป็นท่อของแรงซื้อขายร่วมด้วย เมื่อนักวิเคราะห์ปรับคำแนะนำหุ้นหลายตัวในความดูแลพร้อมกันในวันเดียว (เช่นลดน้ำหนักทั้งกลุ่ม) ลูกค้าของโบรกเกอร์ที่ทำตามจะขายหุ้นทุกตัวในรายการพร้อมกัน คำแนะนำแบบนี้มักสะท้อนมุมมองต่ออุตสาหกรรมหรือเศรษฐกิจ ไม่ใช่ข่าวเฉพาะบริษัท หุ้นที่ไม่มีข่าวของตัวเองจึงถูกดันเกินพื้นฐานและกลับ ต่างจากการปรับคำแนะนำหุ้นตัวเดียวที่มักมีข่าวเฉพาะบริษัทและไปต่อ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันที่นักวิเคราะห์คนเดียวปรับคำแนะนำหุ้นตั้งแต่ 3 ตัวขึ้นไปในทิศเดียวกัน ผลตอบแทนผิดปกติวัน 0 ของหุ้นเหล่านั้นกลับตัวบางส่วนในวัน +1 ถึง +20
  2. หลังการปรับคำแนะนำหุ้นตัวเดียว ผลตอบแทนไปต่อในทิศเดิม ข้อ 1 คำอธิบายแบบข่าวเดินช้าของ Ali & Hirshleifer ไม่ทำนาย เพราะคำอธิบายนั้นให้การเคลื่อนไหวที่ผ่านเส้นเชื่อมนักวิเคราะห์ไปต่อ ไม่ใช่กลับ
  3. การกลับตัวในข้อ 1 ใหญ่ขึ้นในหุ้นที่ไม่มีข่าวอื่นในวันนั้นและในหุ้นสภาพคล่องต่ำ
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน แยกการปรับคำแนะนำเป็นแบบหลายตัวในวันเดียวโดยนักวิเคราะห์คนเดียว (ตั้งแต่ 3 ตัว ทิศเดียวกัน) กับแบบตัวเดียว ทำ event study ผลตอบแทนผิดปกติวัน 0 และสะสมวัน +1 ถึง +20 เทียบพอร์ตอ้างอิงตามขนาดและอุตสาหกรรม ตัดเหตุการณ์ที่ตรงกับวันประกาศงบของหุ้นตัวนั้นออก baseline คือผลของการปรับแบบตัวเดียว
- **ข้อมูลที่ต้องใช้:** ประวัติคำแนะนำรายนักวิเคราะห์: I/B/E/S recommendations (การ์ดใช้ I/B/E/S detail ซึ่งต้องซื้อ ไฟล์คำแนะนำต้องตรวจว่ารวมอยู่หรือต้องซื้อแยก) · วันประกาศงบ: แหล่งยังต้องหา · ราคารายวัน: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · ถ้าทดสอบในไทย บทวิเคราะห์ของโบรกเกอร์ที่ปรับน้ำหนักทั้งกลุ่ม: แหล่งรวบรวมยังต้องหา
- **คำถามตอนทดสอบ:**
  - การปรับคำแนะนำหลายตัวพร้อมกันอาจเกิดตอนนักวิเคราะห์ย้ายสังกัดหรือเริ่มดูแลใหม่ ซึ่งมีเหตุผลต่างกัน ควรแยกกรณีเหล่านี้ออกไหม (ข้อสังเกตของผู้ช่วย)
  - ถ้าการปรับทั้งกลุ่มสะท้อนข่าวอุตสาหกรรมจริง ผลควรไปต่อเหมือนการปรับตัวเดียว เมื่อคุม industry return วันเดียวกันแล้ว ข้อ 1 ยังแยกสองกรณีได้แค่ไหน (ข้อสังเกตของผู้ช่วย)
  - Ali & Hirshleifer นิยามเส้นเชื่อมจากการประมาณกำไร FY1/FY2 ไม่ใช่จากคำแนะนำ ชุดนักวิเคราะห์ที่ออกคำแนะนำกับชุดที่ออกประมาณการตรงกันแค่ไหน (การ์ด Ali & Hirshleifer, Section 2)
  - หลักฐานต้นทางคือหุ้นสหรัฐฯ 1984–2015 ช่วงหลังยังเห็นไหม (การ์ด Ali & Hirshleifer)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-ali-shared-analyst-coverage.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-022

**คู่ลูกค้า–ซัพพลายเออร์ที่ไม่มีนักวิเคราะห์ร่วม: ใช้สองการ์ดแยกสองสมมติฐานของ Ali & Hirshleifer**

- **ที่มา:** [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md), [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Ali & Hirshleifer ตั้งสมมติฐานไว้สองทาง ไอเดียนี้ยึดทางที่สอง คือนักวิเคราะห์ที่ดูทั้งสองบริษัทเป็นคนส่งข่าวข้ามบริษัทได้เร็ว ในข้อมูลทั่วไปผลของการส่งข่าวปนกับการที่นักวิเคราะห์ร่วมเป็นตัวแทนความเกี่ยวข้อง แต่ในคู่ลูกค้า–ซัพพลายเออร์ของ Cohen & Frazzini ความเกี่ยวข้องทางเศรษฐกิจถูกกำหนดจากสัญญาแล้ว สิ่งที่ต่างกันระหว่างคู่คือมีนักวิเคราะห์ร่วมหรือไม่ ถ้าไม่มีใครดูทั้งคู่ ข่าวของลูกค้าต้องรอนักลงทุนที่มีความสนใจจำกัดค้นพบเอง จึงไหลช้ากว่า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เมื่อสัดส่วนยอดขายและขนาดสัมพัทธ์ใกล้กัน customer momentum แรงกว่าในคู่ที่ไม่มีนักวิเคราะห์ร่วม (ถ้าผลออกมาตรงข้าม จะสนับสนุนสมมติฐานแรกว่านักวิเคราะห์ร่วมเป็นตัวแทนความเกี่ยวข้องที่คมกว่า)
  2. ในคู่เดิม หลังจากนักวิเคราะห์คนแรกเริ่มดูทั้งสองบริษัท ผลตอบแทนลูกค้าเดือนก่อนทำนายผลตอบแทนซัพพลายเออร์ได้น้อยลง และส่วนที่ซัพพลายเออร์ตอบสนองในเดือนเดียวกับลูกค้าเพิ่มขึ้น ข้อนี้คำอธิบายแบบ lead-lag จากขนาดไม่ทำนาย เพราะขนาดของสองบริษัทไม่ได้เปลี่ยนตามการเริ่มดูแลของนักวิเคราะห์
  3. หลังข่าวของลูกค้า นักวิเคราะห์ร่วมปรับประมาณการของซัพพลายเออร์เร็วกว่านักวิเคราะห์ที่ดูแค่ซัพพลายเออร์
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน ทุกเดือนแบ่งคู่ลูกค้า–ซัพพลายเออร์เป็นสองกลุ่ม คือมีและไม่มีนักวิเคราะห์ร่วมในรอบ 12 เดือน (นิยามเดียวกับการ์ด Ali & Hirshleifer) เรียงซัพพลายเออร์ในแต่ละกลุ่มเป็น 5 กลุ่มตามผลตอบแทนลูกค้าเดือนก่อน วัดผลต่างกลุ่มบนลบกลุ่มล่าง และทำ Fama-MacBeth ที่มี interaction ระหว่างผลตอบแทนลูกค้ากับ dummy นักวิเคราะห์ร่วม คุมขนาดสัมพัทธ์และสัดส่วนยอดขาย baseline คือ customer momentum ของทุกคู่ สำหรับข้อ 2 ใช้ event time รอบเดือนที่เริ่มมีนักวิเคราะห์ร่วม
- **ข้อมูลที่ต้องใช้:** คู่ลูกค้า–ซัพพลายเออร์: ชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) หรือ Compustat segment files (ต้องซื้อ ตามการ์ด Cohen & Frazzini) · การวิเคราะห์ร่วมและเวลาปรับประมาณการ: I/B/E/S detail file (ต้องซื้อ ตามการ์ด) · ราคารายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง
- **คำถามตอนทดสอบ:**
  - คู่ที่ไม่มีนักวิเคราะห์ร่วมมักเป็นคู่ที่ซัพพลายเออร์เล็กและไม่มีนักวิเคราะห์เลย ผลจะปนกับขนาดและการไม่มีนักวิเคราะห์ของซัพพลายเออร์ ควรจำกัดเฉพาะซัพพลายเออร์ที่มีนักวิเคราะห์อย่างน้อยหนึ่งคนไหม (ข้อสังเกตของผู้ช่วย)
  - นักวิเคราะห์มักเริ่มดูแลบริษัทหลังมีข่าวหรือราคาขึ้น การเริ่มดูแลจึงไม่สุ่ม ข้อ 2 แยกผลของนักวิเคราะห์ออกจากเหตุที่ทำให้เขาเริ่มดูแลได้ไหม (ข้อสังเกตของผู้ช่วย)
  - Pinchuk (2023) พบว่า customer momentum อ่อนลงหลังปี 2004 ถ้าคู่ที่มีนักวิเคราะห์ร่วมเพิ่มขึ้นหลังปี 2004 ข้อนี้อธิบายการอ่อนลงได้บางส่วนไหม (การ์ด Pinchuk)
  - Cohen & Frazzini ใช้ COMOWN (สัดส่วนกองทุนที่ถือทั้งคู่) เป็นตัววัดความสนใจ นักวิเคราะห์ร่วมกับ COMOWN ให้คำตอบเดียวกันไหม (การ์ด Cohen & Frazzini, Section VI)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-ali-shared-analyst-coverage.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนบรรยายของการ์ด 2008-cohen-economic-links.md
- **บทเรียนและไอเดียลูก:** –

### I-023

**Lagged embeddings: ให้บริบทของหุ้นวันนี้มาจากหุ้นที่ขยับเหมือนมันเมื่อวาน**

- **ที่มา:** [Stock Embeddings: Learning Distributed Representations for Financial Assets](papers/cards/2022-dolphin-stock-embeddings.md), ตัวอย่าง ‘lagged embeddings ที่ Dolphin เสนอไว้แต่ไม่ได้ทำ’ ในตารางตัวช่วยคิดของสกิล idea-lab
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Dolphin นิยามบริบทของหุ้นด้วยหุ้นที่ผลตอบแทนใกล้กันในวันเดียวกัน จึงจับได้แค่การขยับพร้อมกัน ถ้าเปลี่ยนเป็นหุ้นที่ผลตอบแทนเมื่อวานใกล้กับผลตอบแทนวันนี้ของหุ้นเป้าหมาย embedding จะเรียนว่าใครนำใคร ถ้าข่าวไหลช้าจากหุ้นที่นักลงทุนตามมากไปหาหุ้นที่ตามน้อย ตามที่ Cohen & Frazzini และ Ali & Hirshleifer อธิบาย ผู้นำที่โมเดลเรียนได้จะเป็นหุ้นที่เกี่ยวข้องทางธุรกิจกับหุ้นเป้าหมาย และคนที่ปิดช่องว่างคือผู้ที่ซื้อขายหุ้นตามช้าในวันถัดไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ค่าเฉลี่ยผลตอบแทนเมื่อวานของผู้นำที่ embedding เลือก ทำนายผลตอบแทนวันนี้ของหุ้นเป้าหมายในทิศเดียวกันในช่วงทดสอบหลังช่วงฝึก
  2. ผู้นำที่ embedding เลือกซ้อนกับคู่ลูกค้า–ซัพพลายเออร์หรือคู่ที่มีนักวิเคราะห์ร่วมมากกว่าที่คาดจากการสุ่มเลือกหุ้นใหญ่ขนาดใกล้กัน ข้อนี้คำอธิบายแบบ lead-lag จากขนาดอย่างเดียวไม่ทำนาย เพราะคำอธิบายนั้นให้หุ้นใหญ่ตัวไหนก็นำได้เท่ากัน
  3. พลังทำนายยังอยู่หลังคุมผลตอบแทนเมื่อวานของพอร์ตหุ้นใหญ่และของหุ้นในอุตสาหกรรมเดียวกัน
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวันชุดเดียวกับของ Dolphin (611 หุ้น 2000–2018) และค่าที่ผู้เขียนใช้ (บริบท 3 ตัว 20 มิติ ตัดวันที่ผลตอบแทนอยู่ใน interquartile range) เปลี่ยนแค่นิยามบริบทเป็นผลตอบแทนวัน t−1 ฝึกด้วย 70% แรก ทดสอบใน 30% หลัง ทุกวันเรียงหุ้นเป็น 5 กลุ่มตามค่าเฉลี่ยผลตอบแทนเมื่อวานของผู้นำ 5 ตัว วัดผลตอบแทนวันถัดไปของกลุ่มบนลบกลุ่มล่าง baseline คือผู้นำที่เลือกจาก lagged Pearson correlation และผลตอบแทนเมื่อวานของพอร์ตหุ้นใหญ่
- **ข้อมูลที่ต้องใช้:** ราคารายวัน 611 หุ้นและโค้ด: GitHub ของผู้เขียน (ฟรี ตามการ์ด) · ข้อมูลความเกี่ยวข้องสำหรับข้อ 2: คู่ลูกค้า–ซัพพลายเออร์ของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) และ I/B/E/S สำหรับนักวิเคราะห์ร่วม (ต้องซื้อ ตามการ์ด Ali & Hirshleifer)
- **คำถามตอนทดสอบ:**
  - ส่วนบรรยายของการ์ด Dolphin ไม่ได้พูดถึง lagged embeddings ข้อนี้มาจากตารางตัวช่วยคิดในสกิล ควรตรวจกับเปเปอร์ว่าผู้เขียนเสนอไว้ในรูปแบบใด (ตารางตัวช่วยคิด, SKILL.md)
  - การ์ดบอกว่าไม่รู้ว่าเลือกหุ้น 611 ตัวนี้อย่างไร ถ้าเป็นหุ้นที่ยังอยู่ถึงปี 2018 จะมี survivorship bias ผลข้อ 1 จะเกินจริงแค่ไหน (การ์ด Dolphin, Section IV-A)
  - ผลตอบแทนเมื่อวานของหุ้นใหญ่ที่ซื้อขายถี่ทำนายหุ้นที่ซื้อขายบางได้จากราคาค้าง (nonsynchronous trading) ไม่ใช่จากข่าวเดินช้า ถ้าเข้าเทรดที่ราคาเปิดวันถัดไปแทนราคาปิด ผลยังเหลือไหม (ข้อสังเกตของผู้ช่วย)
  - สัญญาณรายวันต้องชนะค่าธรรมเนียมของรายย่อย ขนาดผลต่างต่อวันพอไหม (ข้อสังเกตของผู้ช่วย, Q3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2022-dolphin-stock-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-024

**บริบทที่ผิดปกติ: วันที่หุ้นขยับไปกับหุ้นที่ปกติไม่ขยับด้วย และเพื่อนกลุ่มนั้นมีเจ้าของร่วมกัน**

- **ที่มา:** [Stock Embeddings: Learning Distributed Representations for Financial Assets](papers/cards/2022-dolphin-stock-embeddings.md), [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, รวมสองงาน
- **คำถาม:** Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** embedding ของ Dolphin บอกว่าหุ้นแต่ละตัวปกติขยับไปกับใคร วันที่หุ้นตัวหนึ่งขยับแรงพร้อมกับหุ้นที่อยู่ไกลกันใน embedding คือวันที่มีอะไรผิดปกติ ถ้าหุ้นกลุ่มนั้นไม่เกี่ยวกันทางธุรกิจแต่มีนักลงทุนกลุ่มเดียวกันถือ คือใกล้กันใน embedding ที่เรียนจาก holdings แบบ Gabaix การขยับพร้อมกันมักมาจากกองทุนที่ถือร่วมซื้อหรือขายทั้งพอร์ต ซึ่งเป็น flow ที่ไม่มีพื้นฐานและกลับตัวเมื่อแรงซื้อขายหมด ส่วนการขยับไปกับเพื่อนปกติมักเป็นข่าวร่วมของธุรกิจ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การขยับแรงที่เกิดพร้อมเพื่อนผิดปกติ (ระยะห่างใน embedding จากราคาสูง) กลับตัวในวัน +1 ถึง +5 มากกว่าการขยับแรงที่เกิดพร้อมเพื่อนปกติ
  2. ในกลุ่มการขยับพร้อมเพื่อนผิดปกติ การกลับตัวใหญ่ขึ้นเมื่อเพื่อนเหล่านั้นอยู่ใกล้กันใน embedding จาก holdings ข้อนี้คำอธิบายแบบ short-term reversal จากสภาพคล่องทั่วไปไม่ทำนาย เพราะคำอธิบายนั้นไม่ขึ้นกับว่าเพื่อนที่ขยับด้วยมีเจ้าของร่วมหรือไม่
  3. วันที่มีการขยับพร้อมเพื่อนผิดปกติจำนวนมากทั้งตลาดตรงกับช่วงที่กองทุนมีเงินไหลเข้าออกมาก
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน ฝึก embedding แบบ Dolphin ด้วยข้อมูลย้อนหลังแบบ rolling ทุกวันสำหรับหุ้นที่ผลตอบแทนอยู่นอก interquartile range ของวันนั้น วัดระยะเฉลี่ยใน embedding ระหว่างหุ้นกับบริบท 3 ตัวของวันนั้น แบ่งเหตุการณ์เป็นสามกลุ่มตามระยะ แล้ววัดผลตอบแทนสะสมวัน +1 ถึง +5 คูณด้วยเครื่องหมายของผลตอบแทนวัน 0 สำหรับข้อ 2 แบ่งซ้อนตามระยะใน embedding ที่เรียนจาก holdings รายไตรมาส (ใช้ holdings ที่เปิดเผยแล้ว ณ วันนั้น) baseline คือ short-term reversal ของหุ้นที่ขยับขนาดเดียวกัน
- **ข้อมูลที่ต้องใช้:** ราคารายวัน: GitHub ของ Dolphin (ฟรี ตามการ์ด ถึงปี 2018) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · holdings สำหรับ embedding แบบ Gabaix: 13F จาก SEC EDGAR (ผู้ใช้ต้องดึงเอง) และยังต้องตรวจว่าผู้เขียนเปิดเผย embedding หรือโค้ดหรือไม่ · flow ของกองทุนสำหรับข้อ 3: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - embedding จาก holdings เป็นรายไตรมาสและ 13F มาช้าราว 45 วัน ต้องหน่วงตามวันยื่นจริง ระยะใน holdings จะเก่าเกินไปสำหรับเหตุการณ์รายวันไหม (เช็กลิสต์บัญชีหน้างานข้อ 1)
  - วันที่ทั้งตลาดขยับแรงจากข่าวมหภาคอาจทำให้บริบทผิดปกติเกิดจากปัจจัยร่วมทั้งตลาด ควรหักผลตอบแทนตลาดหรือปัจจัยก่อนสร้างบริบทไหม (ข้อสังเกตของผู้ช่วย)
  - ไอเดีย [I-003](#i-003) ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรดรายคู่ ข้อนี้จำแนกเป็นรายเหตุการณ์แทน ผลของสองแบบซ้อนกันแค่ไหน ([I-003](#i-003))
  - Dolphin ใช้หุ้น 611 ตัวที่ยังไม่รู้วิธีเลือก ถ้าใช้ข้อมูลชุดนี้ survivorship จะกระทบผลการกลับตัวไหม (การ์ด Dolphin, Section IV-A)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2022-dolphin-stock-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วน “ทำอะไร” ของการ์ด 2025-gabaix-asset-embeddings.md ใกล้เคียงกับ [I-003](#i-003)
- **บทเรียนและไอเดียลูก:** –

### I-025

**หุ้นที่ถูกดันด้วยกลุ่มเดียวกัน: ใช้ embedding จากวันที่หุ้นเล็กไทยขยับผิดปกติพร้อมกัน**

- **ที่มา:** [Stock Embeddings: Learning Distributed Representations for Financial Assets](papers/cards/2022-dolphin-stock-embeddings.md), ความรู้ทั่วไปของผู้ช่วยเรื่องตลาดหุ้นไทย (การกล่าวโทษคดีปั่นหุ้นของ ก.ล.ต. และมาตรการกำกับการซื้อขายของ SET) ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** วิธีลด noise ของ Dolphin เก็บเฉพาะวันที่หุ้นขยับต่างจากตลาดชัด ซึ่งในหุ้นเล็กของไทยมักเป็นวันที่มีแรงซื้อขายผิดปกติ ถ้าผู้ดันราคากลุ่มเดียวกันเล่นหุ้นหลายตัวสลับกัน หุ้นเหล่านั้นจะขยับแรงในวันใกล้กันแม้อยู่คนละอุตสาหกรรม embedding จึงจับกลุ่มที่ผูกกันด้วยผู้เล่น ไม่ใช่ด้วยธุรกิจ นักลงทุนรายย่อยที่ไล่ตามรู้ช้าที่สุด และเมื่อผู้ดันขายออก หรือเมื่อหุ้นติดมาตรการกำกับการซื้อขายจนบัญชีเครดิตต้องเลิกซื้อ ราคาของทั้งกลุ่มกลับลงพร้อมกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ถูกระบุในคดีปั่นหุ้นคดีเดียวกันของ ก.ล.ต. อยู่ใกล้กันใน embedding ที่ฝึกด้วยข้อมูลก่อนวันกล่าวโทษ มากกว่าคู่หุ้นขนาดและอุตสาหกรรมเดียวกันที่สุ่มมา
  2. เมื่อหุ้นตัวหนึ่งในกลุ่มขยับแรงโดยไม่มีข่าว หุ้นอื่นในกลุ่มมีผลตอบแทนผิดปกติทิศเดียวกันในวันถัดไป และกลุ่มทั้งหมดกลับตัวในช่วง 1–3 เดือน
  3. กลุ่มที่ embedding หาได้ข้ามอุตสาหกรรมมากกว่ากลุ่มจากความคล้ายทางธุรกิจ ข้อนี้กับข้อ 2 คำอธิบายแบบข่าวอุตสาหกรรมไม่ทำนาย เพราะข่าวอุตสาหกรรมให้กลุ่มตามอุตสาหกรรมและไม่ให้การกลับตัวระยะยาว
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวันของหุ้นทุกตัวใน SET และ mai ฝึก embedding ตามวิธีของ Dolphin (บริบท 3 ตัว 20 มิติ ตัดวันที่อยู่ใน interquartile range) ด้วยข้อมูลก่อนวันกล่าวโทษแต่ละคดี ทดสอบข้อ 1 โดยเทียบระยะของคู่ในคดีกับคู่สุ่ม 1,000 ชุดที่ขนาดและอุตสาหกรรมเดียวกัน สำหรับข้อ 2 จัดกลุ่มด้วย k-nearest neighbors ใน embedding แล้วทำ event study วันที่สมาชิกหนึ่งตัวขยับเกิน 3 ส่วนเบี่ยงเบนมาตรฐานโดยไม่มีข่าว baseline คือหุ้นอุตสาหกรรมเดียวกันนอกกลุ่ม
- **ข้อมูลที่ต้องใช้:** ราคาและปริมาณรายวันของหุ้นไทยทุกตัว: แหล่งยังต้องหา ผู้ใช้ต้องดึงเอง · ข่าวกล่าวโทษคดีปั่นหุ้น: เว็บ ก.ล.ต. แหล่งรวบรวมยังต้องหา · ประวัติหุ้นที่ติดมาตรการกำกับการซื้อขาย เช่น Cash Balance: SET แหล่งยังต้องหา · ข่าวของบริษัทรายวัน: SET แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - คดีปั่นหุ้นที่ ก.ล.ต. กล่าวโทษมีจำนวนน้อย และบางคดีระบุหุ้นแค่ตัวเดียว ข้อ 1 จะมีคู่พอทดสอบไหม (ข้อสังเกตของผู้ช่วย)
  - หุ้นเล็กที่ขยับแรงพร้อมกันอาจมาจากธีมที่นักลงทุนรายย่อยไล่ตามพร้อมกัน เช่นข่าวนโยบาย ไม่ใช่ผู้เล่นกลุ่มเดียว จะแยกสองแบบนี้ได้ไหม (ข้อสังเกตของผู้ช่วย)
  - ถ้าใช้จริง หุ้นกลุ่มนี้สภาพคล่องต่ำ ติดมาตรการ Cash Balance ได้ทุกเมื่อ และในทางปฏิบัติรายย่อย short ไม่ได้ การใช้ผลแบบ long-only กับการใช้เป็นตัวกรองหุ้นที่ควรหลีกเลี่ยงให้ผลต่างกันอย่างไร (ข้อสังเกตของผู้ช่วย, Q3)
  - การ์ด Dolphin ทดสอบกับหุ้นสหรัฐฯ 611 ตัว วิธีเดียวกันกับหุ้นเล็กที่ซื้อขายบางและมีหลายวันที่ราคาไม่ขยับ ยังเรียนได้ไหม (การ์ด Dolphin, Section IV-A)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2022-dolphin-stock-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-026

**embedding เคลื่อนออกจากกลุ่มเดิม: ทำนายการเปลี่ยนรหัส GICS และแรงซื้อขายของ ETF รายกลุ่มที่ตามมา**

- **ที่มา:** [Stock Embeddings: Learning Distributed Representations for Financial Assets](papers/cards/2022-dolphin-stock-embeddings.md), ต่อยอดจาก [I-005](#i-005)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Dolphin แสดงว่า embedding จากราคาหาหุ้นที่ป้าย sector ไม่ตรงกับพฤติกรรมราคาได้ ถ้าบริษัทค่อยๆ เปลี่ยนธุรกิจ ราคาจะเริ่มขยับเหมือนกลุ่มใหม่ก่อนที่ผู้ให้รหัสอุตสาหกรรมจะเปลี่ยนป้าย เมื่อป้ายเปลี่ยนอย่างเป็นทางการ กองทุนดัชนีและ ETF รายกลุ่มต้องขายหุ้นออกจากกลุ่มเดิมและซื้อเข้ากลุ่มใหม่ในวันมีผลโดยไม่สนราคา คนที่เห็นการเคลื่อนของ embedding ก่อนรู้ล่วงหน้าว่าแรงซื้อขายนี้จะมา ราคาถูกดันก่อนวันมีผลแล้วกลับหลังจากนั้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ embedding เคลื่อนจากศูนย์กลางของ sector เดิมไปใกล้ sector อื่น มีโอกาสถูกเปลี่ยนรหัสอย่างเป็นทางการใน 12 เดือนถัดไปสูงกว่าหุ้นที่ embedding ไม่เคลื่อน
  2. รอบวันมีผลของการเปลี่ยนรหัส หุ้นที่ย้ายเข้ากลุ่มที่ ETF รายกลุ่มถือรวมกันมาก (เทียบ free float ของหุ้น) มีผลตอบแทนผิดปกติเป็นบวกก่อนวันมีผลและกลับหลังวันมีผล ข้อนี้คำอธิบายที่ว่ารหัสเป็นแค่ป้ายไม่ทำนาย เพราะถ้าไม่มี flow ราคาไม่ควรขยับรอบวันมีผล
  3. ขนาดของการขยับรอบวันมีผลแปรตามส่วนต่างของน้ำหนัก ETF รายกลุ่มระหว่างกลุ่มใหม่กับกลุ่มเดิม
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน ฝึก embedding แบบ Dolphin ด้วยหน้าต่าง 2 ปี ปรับทุกเดือน คำนวณระยะของหุ้นถึงศูนย์กลางของแต่ละ sector ตามป้ายปัจจุบัน ทำ logit ว่าการเคลื่อนของระยะทำนายการเปลี่ยนรหัสใน 12 เดือนได้ไหม เทียบกับ baseline ที่ใช้ correlation กับดัชนี sector สำหรับข้อ 2 ทำ event study ผลตอบแทนผิดปกติวัน −20 ถึง +20 รอบวันมีผลของการเปลี่ยนรหัสทุกครั้งในตัวอย่าง
- **ข้อมูลที่ต้องใช้:** ประวัติรหัส GICS และวันมีผล: แหล่งยังต้องหา (ชุดข้อมูลบน GitHub ของ Dolphin มีป้าย sector แต่อาจไม่มีประวัติการเปลี่ยน) · holdings ของ ETF รายกลุ่ม: เว็บผู้ออกกองทุน แหล่งยังต้องหา · ราคารายวัน: GitHub ของ Dolphin (ฟรี ตามการ์ด) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - การเปลี่ยนรหัสครั้งใหญ่ เช่นการปรับโครงสร้าง GICS ทั้งระบบ เกิดไม่กี่ครั้งและประกาศล่วงหน้านาน ราคาจะปรับตั้งแต่วันประกาศแทนวันมีผลไหม ควรใช้วันประกาศเป็นวันเหตุการณ์ด้วย (ข้อสังเกตของผู้ช่วย)
  - การเปลี่ยนรหัสรายบริษัทเกิดกี่ครั้งต่อปี พอสำหรับข้อ 1 ไหม (ข้อสังเกตของผู้ช่วย)
  - ไอเดีย [I-005](#i-005) ใช้การย้ายกลุ่มเพื่อนบ้านใน 13F เป็นสัญญาณ flow ข้อนี้ใช้ embedding จากราคาและเหตุการณ์เปลี่ยนรหัสอย่างเป็นทางการ สองสัญญาณซ้อนกันไหม ([I-005](#i-005))
  - Dolphin จัด sector ได้ถูก 60% จาก 11 กลุ่ม หุ้นที่ถูก ‘จัดผิด’ ส่วนใหญ่เป็นการเปลี่ยนธุรกิจจริง หรือเป็น noise ของ embedding (การ์ด Dolphin)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2022-dolphin-stock-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-005](#i-005)
- **บทเรียนและไอเดียลูก:** –

### I-027

**ลูกค้าหลอก: ถ้า customer momentum เป็นแค่หุ้นใหญ่นำหุ้นเล็ก ลูกค้าปลอมที่ขนาดเท่ากันต้องทำนายได้เท่ากัน**

- **ที่มา:** [Customer Momentum](papers/cards/2023-pinchuk-customer-momentum.md), [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md)
- **ตัวช่วยคิดที่ใช้:** ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Cohen & Frazzini บอกว่าซัพพลายเออร์ตามลูกค้าช้าเพราะนักลงทุนไม่ใส่ใจเส้นเชื่อมทางสัญญา ส่วน Pinchuk บอกว่าส่วนหนึ่งเป็นแค่หุ้นใหญ่สะท้อนข่าวก่อนหุ้นเล็กตาม Lo and MacKinlay เพราะลูกค้าที่ต้องเปิดเผยมักใหญ่กว่าซัพพลายเออร์มาก ไอเดียนี้ยึดคำอธิบายแบบเส้นเชื่อม และแยกสองเรื่องด้วยลูกค้าหลอก คือบริษัทที่ขนาดและอุตสาหกรรมเดียวกับลูกค้าจริงแต่ไม่ได้ซื้อของจากซัพพลายเออร์ ถ้ากลไกคือเส้นเชื่อม เฉพาะลูกค้าจริงที่ทำนายได้ และทำนายได้มากขึ้นเมื่อซัพพลายเออร์พึ่งลูกค้ารายนั้นมาก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนเดือนก่อนของลูกค้าจริงทำนายผลตอบแทนซัพพลายเออร์ได้ หลังใส่ผลตอบแทนของลูกค้าหลอกในสมการเดียวกัน
  2. ส่วนต่างระหว่างลูกค้าจริงกับลูกค้าหลอกเพิ่มตามสัดส่วนยอดขายที่ซัพพลายเออร์ขายให้ลูกค้าจริง ข้อนี้คำอธิบายแบบขนาดไม่ทำนาย เพราะขนาดสัมพัทธ์ของลูกค้าหลอกถูกตั้งให้เท่ากับลูกค้าจริงแล้ว
  3. ในคู่ที่ลูกค้าเล็กกว่าซัพพลายเออร์ ซึ่งกลไกขนาดไม่ให้ลูกค้าเป็นฝ่ายนำ ลูกค้าจริงยังทำนายได้ ขณะที่ลูกค้าหลอกทำนายไม่ได้
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน สำหรับลูกค้าจริงแต่ละราย เลือกลูกค้าหลอก 1–3 รายจากอุตสาหกรรมเดียวกัน (เช่น Fama-French 48 กลุ่ม) ที่มูลค่าตลาดใกล้ที่สุดและไม่อยู่ในรายชื่อลูกค้าของซัพพลายเออร์ สร้างผลตอบแทนพอร์ตลูกค้าหลอกแบบถ่วงเท่ากันเหมือนลูกค้าจริง แล้วทำ Fama-MacBeth ของผลตอบแทนซัพพลายเออร์บนผลตอบแทนลูกค้าจริงและหลอกเดือนก่อน พร้อม interaction กับสัดส่วนยอดขาย ใช้จุดตัดกลุ่มแบบรายเดือนไม่ใช่ทั้งตัวอย่าง baseline คือแบบที่มีแต่ลูกค้าหลอก
- **ข้อมูลที่ต้องใช้:** คู่ลูกค้า–ซัพพลายเออร์และสัดส่วนยอดขาย: Compustat Segments (ต้องซื้อ ตามการ์ด) หรือชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer ต้องตรวจว่ามีสัดส่วนยอดขายไหม) · มูลค่าตลาด รหัสอุตสาหกรรม และผลตอบแทนรายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง
- **คำถามตอนทดสอบ:**
  - Pinchuk ใช้จุดตัดกลุ่มจากทั้งตัวอย่างเพราะหุ้นช่วงต้นมีน้อย ซึ่งใช้ข้อมูลที่ยังไม่มี ณ วันนั้น ผลเดิมเปลี่ยนไหมถ้าใช้จุดตัดรายเดือน (การ์ด Pinchuk, Section 4.1)
  - ลูกค้าหลอกในอุตสาหกรรมเดียวกันอาจเป็นลูกค้าจริงที่ไม่ได้เปิดเผยเพราะต่ำกว่า 10% ของยอดขาย ซึ่งทำให้ลูกค้าหลอกทำนายได้ด้วยเหตุผลเรื่องเส้นเชื่อม ไม่ใช่ขนาด จะคัดกรองอย่างไร (ข้อสังเกตของผู้ช่วย)
  - ในช่วงหลังปี 2004 ที่ Pinchuk พบว่าผลอ่อนลง ลูกค้าจริงและลูกค้าหลอกอ่อนลงพร้อมกันไหม (การ์ด Pinchuk, Section 4.2)
  - Cohen & Frazzini คุม lead-lag ภายในอุตสาหกรรมของ Hou (2006) ไว้แล้ว ลูกค้าหลอกให้ข้อมูลเพิ่มจากตัวคุมนั้นแค่ไหน (การ์ด Cohen & Frazzini, Table VI)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-pinchuk-customer-momentum.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-028

**customer momentum ไปไหนหลังปี 2004: ดูว่ามันเร็วขึ้นจนอยู่ในกรอบรายวัน หรือหายไปจริง**

- **ที่มา:** [Customer Momentum](papers/cards/2023-pinchuk-customer-momentum.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Pinchuk พบว่าผลรายเดือนอ่อนลงและเสียนัยสำคัญหลังปี 2004 ไอเดียนี้สมมติว่าผลไม่ได้หายไปแต่เร็วขึ้น หลังงานของ Cohen & Frazzini เผยแพร่ ผู้ทำ arbitrage และระบบซื้อขายอัตโนมัติไล่ปิดช่องว่างเร็วขึ้น ข่าวยังไหลจากลูกค้าไปซัพพลายเออร์ แต่ภายในไม่กี่วันแทนการข้ามเดือน ตัวเลขรายเดือนจึงไม่เห็น คำอธิบายคู่แข่งคือผลเดิมเป็นความบังเอิญของตัวอย่าง ซึ่งไม่ควรเหลือการตอบสนองล่าช้าที่กรอบเวลาไหนเลย
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังปี 2004 ผลตอบแทนลูกค้าวัน t ทำนายผลตอบแทนซัพพลายเออร์วัน t+1 ถึง t+5 ได้ไม่น้อยกว่าช่วงก่อน ขณะที่ส่วนข้ามเดือนลดลง
  2. URC แบบ Cohen & Frazzini (ผลตอบแทนเดือนที่เกิดข่าว ÷ ผลรวมเดือน t ถึง t+6) เข้าใกล้ 1 หลังปี 2004 และความล่าช้าเฉลี่ยของการตอบสนองรายวันสั้นลงตามปี ข้อนี้คำอธิบายแบบความบังเอิญไม่ทำนาย เพราะคำอธิบายนั้นไม่ให้มีการตอบสนองล่าช้าเหลืออยู่ที่กรอบเวลาสั้น
  3. การเปลี่ยนเป็นเร็วขึ้นกระจุกในคู่ที่ซัพพลายเออร์มีสถาบันถือมากหรือซื้อขายถี่
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวัน แยกช่วง 1979–2004 กับ 2005 เป็นต้นไป ถดถอยผลตอบแทนซัพพลายเออร์วัน t+k (k = 0 ถึง 20) บนผลตอบแทนพอร์ตลูกค้าวัน t แบบ Fama-MacBeth รายวัน คุมผลตอบแทนตลาดและอุตสาหกรรมของซัพพลายเออร์วันเดียวกัน แล้ววาดค่าสัมประสิทธิ์สะสมตาม k ของสองช่วง baseline คือเส้นเดียวกันที่ใช้ลูกค้าหลอกซึ่งขนาดและอุตสาหกรรมเดียวกับลูกค้าจริง ไม่ต้องสร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** คู่ลูกค้า–ซัพพลายเออร์: ชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) สำหรับช่วงต้น และ Compustat Segments (ต้องซื้อ ตามการ์ด) สำหรับช่วงหลัง · ราคารายวัน: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · สัดส่วนการถือของสถาบัน: 13F จาก SEC EDGAR (ผู้ใช้ต้องดึงเอง) หรือ Thomson (ต้องซื้อ ตามการ์ด Cohen & Frazzini)
- **คำถามตอนทดสอบ:**
  - ข้อมูลคู่ที่ฟรีหยุดที่ 2006:05 ช่วงหลังต้องซื้อหรือสร้างเองจาก 10-K ถ้าสร้างเองด้วย LLM ต้องตรวจ lookahead ตามวิธีของการ์ด Gao ไหม (การ์ด Ali & Hirshleifer, การ์ด Gao)
  - ถ้าผลย้ายไปอยู่ในวัน t+1 ถึง t+5 ขนาดผลต่อวันพอชนะค่าธรรมเนียมและ spread ของรายย่อยไหม (ข้อสังเกตของผู้ช่วย, Q3)
  - การ์ดบอกว่าความครอบคลุมของตัวอย่าง Pinchuk (1%–16% ของมูลค่าตลาด) ต่ำกว่าของ Cohen & Frazzini มาก ผลที่อ่อนลงหลังปี 2004 มาจากตัวอย่างที่ต่างกันบางส่วนไหม (การ์ด Pinchuk, Section 3)
  - หลังปี 2004 โครงสร้างตลาดเปลี่ยนหลายอย่างในช่วงเดียวกัน เช่นการซื้อขายอัตโนมัติ จะแยกผลของการเผยแพร่งานวิจัยออกจากการเปลี่ยนโครงสร้างตลาดได้ไหม (ข้อสังเกตของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-pinchuk-customer-momentum.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-029

**ตลาดเรียนรู้เส้นเชื่อมทีละคู่: ใช้ปริมาณซื้อขายผิดปกติของซัพพลายเออร์ในวันลูกค้าประกาศงบ ติดตามว่าคู่ไหนถูกค้นพบแล้ว**

- **ที่มา:** [Customer Momentum](papers/cards/2023-pinchuk-customer-momentum.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Pinchuk ใช้ NAV ซึ่งในงานนี้หมายถึงปริมาณซื้อขายผิดปกติของซัพพลายเออร์ในวันที่ลูกค้าประกาศงบ (ไม่ใช่ NAV ของกองทุน) แบ่งกลุ่มความสนใจแบบตัดขวาง แต่ตัวเลขเดียวกันวัดได้ด้วยว่าตลาดเรียนรู้เส้นเชื่อมของแต่ละคู่เมื่อไร คู่หนึ่งอาจถูกค้นพบเมื่อมีข่าว บทวิเคราะห์ หรือเมื่อเข้าไปอยู่ในฐานข้อมูลซัพพลายเชนเชิงพาณิชย์ หลังจากนั้นนักลงทุนซื้อขายซัพพลายเออร์ทันทีในวันที่ลูกค้าประกาศงบ NAV ของคู่นั้นจึงสูงขึ้นและการตามหลังข้ามเดือนหายไป ส่วนคู่ที่ NAV ยังต่ำคือคู่ที่ยังไม่ถูกค้นพบ ซึ่งยังมี customer momentum แม้หลังปี 2004
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในคู่ที่ NAV เพิ่มขึ้นชัดตามเวลา customer momentum ของคู่นั้นลดลงหลังจุดที่ NAV เพิ่ม ส่วนคู่ที่ NAV ต่ำต่อเนื่องยังมี customer momentum ในช่วงหลังปี 2004
  2. การอ่อนลงของ customer momentum หลังปี 2004 สัมพันธ์กับการเพิ่มของ NAV ไม่ใช่กับการลดลงของสัดส่วนยอดขายที่ซัพพลายเออร์ขายให้ลูกค้า ข้อนี้คำอธิบายที่ว่าเส้นเชื่อมทางเศรษฐกิจอ่อนลงเองไม่ทำนาย เพราะคำอธิบายนั้นให้การอ่อนลงไปตามสัดส่วนยอดขาย
  3. NAV ของคู่ที่ถูกรวมในฐานข้อมูลซัพพลายเชนเชิงพาณิชย์กระโดดขึ้นหลังวันที่ฐานข้อมูลนั้นเปิดให้บริการ ถ้าหาวันที่ได้
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายวันรอบวันประกาศงบของลูกค้า คำนวณ NAV ของแต่ละคู่ทุกปีแบบเดียวกับ Pinchuk ในแต่ละปีแบ่งคู่เป็นสองกลุ่มตาม NAV เฉลี่ย 3 ปีก่อนหน้า (ใช้แค่ข้อมูลในอดีต) แล้ววัด customer momentum รายเดือนของปีถัดไปในแต่ละกลุ่ม แยกช่วงก่อนและหลังปี 2004 และทำแบบที่แบ่งตามการเปลี่ยนสัดส่วนยอดขายเป็นตัวเทียบ baseline คือ customer momentum ของทุกคู่ในปีเดียวกัน
- **ข้อมูลที่ต้องใช้:** คู่ลูกค้า–ซัพพลายเออร์และสัดส่วนยอดขาย: Compustat Segments (ต้องซื้อ ตามการ์ด) · วันประกาศงบของลูกค้า: Quarterly Compustat RDQ (ตามการ์ด) · ปริมาณซื้อขายและราคารายวัน: CRSP (ต้องซื้อ) หรือ Yahoo/stooq ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · วันเปิดให้บริการของฐานข้อมูลซัพพลายเชนเชิงพาณิชย์: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - NAV ของซัพพลายเออร์ในวันที่ลูกค้าประกาศงบอาจสูงเพราะข่าวอุตสาหกรรมในวันเดียวกัน ไม่ใช่เพราะเส้นเชื่อม ควรหักค่าเฉลี่ยของหุ้นอุตสาหกรรมเดียวกันที่ไม่ใช่ซัพพลายเออร์ไหม (ข้อสังเกตของผู้ช่วย)
  - ลูกค้าประกาศงบปีละ 4 ครั้ง NAV รายคู่ต่อปีจึงมีแค่ 4 จุด หน้าต่าง 3 ปีพอลด noise ไหม (ข้อสังเกตของผู้ช่วย)
  - คู่ที่ NAV ต่ำต่อเนื่องอาจเป็นซัพพลายเออร์ที่ซื้อขายบางมาก ผลตอบแทนที่วัดได้ชนะต้นทุนของรายย่อยไหม (ข้อสังเกตของผู้ช่วย, Q3)
  - Pinchuk ใช้จุดตัดกลุ่มจากทั้งตัวอย่าง ถ้าใช้จุดตัดรายปี ผลการแบ่งตาม NAV เดิมเปลี่ยนไหม (การ์ด Pinchuk, Section 4.1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-pinchuk-customer-momentum.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-030

**ลูกค้านิรนาม: ให้ LLM ระบุตัวลูกค้าที่บริษัทไม่เปิดชื่อ แล้วตรวจ lookahead ด้วยวิธีของ Gao**

- **ที่มา:** [Customer Momentum](papers/cards/2023-pinchuk-customer-momentum.md), [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md), ต่อยอดจาก [I-006](#i-006)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อจำกัดเป็นไอเดีย, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Pinchuk จับคู่เฉพาะลูกค้าที่ระบุชื่อได้ชัด และตัวอย่างครอบคลุมแค่ 1%–16% ของมูลค่าตลาด ลูกค้าที่บริษัทเขียนแค่ว่า ‘ลูกค้ารายหนึ่ง’ หรือ ‘ผู้ผลิตรถยนต์รายใหญ่’ หลุดไป เส้นเชื่อมเหล่านี้คือเส้นที่นักลงทุนทั่วไปมองไม่เห็นที่สุด ถ้าความสนใจจำกัดเป็นกลไก ข่าวจะเดินช้าที่สุดบนเส้นเหล่านี้ LLM ที่อ่านคำบรรยายใน 10-K ของซัพพลายเออร์เทียบกับ 10-K ของลูกค้าที่เป็นไปได้อาจระบุตัวลูกค้าได้ แต่ LLM อาจ ‘จำ’ คำตอบจากข่าวในอนาคตที่อยู่ในข้อมูลฝึก ตัววัด Lookahead Propensity (LAP) ของ Gao จึงใช้แยกการระบุตัวที่มาจากการอ่านเอกสารออกจากการระบุที่มาจากความจำ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. customer momentum บนเส้นที่ LLM ระบุตัวได้ (ลูกค้าไม่ถูกเปิดชื่อ) แรงกว่าบนเส้นที่เปิดชื่อ เมื่อขนาดสัมพัทธ์และสัดส่วนยอดขายใกล้กัน
  2. ผลข้อ 1 ยังเห็นในเอกสารที่ยื่นหลังวันตัดข้อมูลฝึกของโมเดล และในตัวอย่างที่ค่า LAP ต่ำ ข้อนี้คำอธิบายแบบ lookahead ไม่ทำนาย เพราะคำอธิบายนั้นให้ผลเฉพาะเมื่อโมเดลจำคำตอบได้
  3. ความแม่นของการระบุตัว (เทียบกับชื่อที่บริษัทเปิดเผยในปีต่อมา ถ้ามี) ใกล้กันระหว่างช่วงก่อนและหลังวันตัดข้อมูลฝึก
- **ทดสอบเล็กสุด:** ใช้ข้อมูลรายเดือน เลือก 10-K ที่มีลูกค้าเกิน 10% แต่ไม่ระบุชื่อ ให้ LLM เลือกลูกค้าจากรายชื่อผู้สมัครที่จำกัด (บริษัทจดทะเบียนในอุตสาหกรรมที่ 10-K บรรยาย) โดยให้อ่านเฉพาะข้อความในเอกสาร ณ วันยื่น และถามคำถามแบบ LAP ที่ให้แค่ชื่อบริษัท ticker และวันที่ แยกตัวอย่างตามค่า LAP และตามช่วงก่อนหรือหลังวันตัดข้อมูลฝึก แล้วเรียงซัพพลายเออร์เป็น 5 กลุ่มตามผลตอบแทนเดือนก่อนของลูกค้าที่ระบุได้ baseline คือ customer momentum บนเส้นที่เปิดชื่อในช่วงเดียวกัน
- **ข้อมูลที่ต้องใช้:** ข้อความ 10-K ของซัพพลายเออร์และลูกค้าที่เป็นไปได้: SEC EDGAR ซึ่ง environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง · คู่ที่เปิดชื่อเป็นตัวเทียบ: Compustat Segments (ต้องซื้อ ตามการ์ด) หรือชุดของ Frazzini (ฟรีถึง 2006:05 ตามการ์ด Ali & Hirshleifer) · LLM ที่รู้วันตัดข้อมูลฝึก: ยังต้องเลือกโมเดล · ราคารายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรีที่ผู้ใช้ดึงเอง
- **คำถามตอนทดสอบ:**
  - การ์ด Cohen & Frazzini อ้างข้อความว่า SFAS 131 กำหนดให้รายงานตัวตนของลูกค้าที่เกิน 10% ของยอดขาย ในทางปฏิบัติมีกี่เปอร์เซ็นต์ของรายการที่ไม่ระบุชื่อ ถ้าน้อยมาก ตัวอย่างของไอเดียนี้จะเล็ก (การ์ด Cohen & Frazzini, บทนำ หน้า 1978)
  - ถ้าเอกสารที่ยื่นหลังวันตัดข้อมูลฝึกมีน้อย การทดสอบข้อ 2 จะมีกำลังพอไหม (การ์ด Gao)
  - LLM อาจระบุผิดเป็นคู่แข่งของลูกค้าจริงในอุตสาหกรรมเดียวกัน ซึ่งทำให้ผลกลายเป็น industry momentum ควรคุม industry momentum ในการทดสอบไหม (ข้อสังเกตของผู้ช่วย)
  - ไอเดีย [I-006](#i-006) ใช้การทดสอบ lookahead เลือกว่าจะเชื่อสัญญาณจาก LLM ตัวไหนในช่วงไหน ข้อนี้ใช้หลักเดียวกันกับการสร้างเส้นเชื่อม ผลของ [I-006](#i-006) ใช้ตั้งค่าที่นี่ได้ไหม ([I-006](#i-006))
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-pinchuk-customer-momentum.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วน “ทำอะไร” ของการ์ด 2026-gao-llm-lookahead-bias.md ต่อยอดจาก [I-006](#i-006)
- **บทเรียนและไอเดียลูก:** –

### I-031

**Soft GICS: ราคาตามข่าวของ sector แฝงช้ากว่าข่าวของ sector ตามป้าย**

- **ที่มา:** [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** บริษัทที่ทำหลายธุรกิจถูกติดป้าย GICS ได้เพียง sector เดียว นักวิเคราะห์ กองทุนรายอุตสาหกรรม และ sector ETF จึงตอบสนองต่อข่าวของ sector ตามป้ายทันที แต่ไม่มีใครในกลุ่มนี้รับผิดชอบติดตามข่าวของ sector อื่นที่บริษัทมีส่วนอยู่จริง (sector ที่ soft GICS ใน Section 5 ให้ความน่าจะเป็นสูงแต่ไม่ใช่ป้าย) ราคาจึงปรับตามข่าวของ sector แฝงช้ากว่า ช่องว่างปิดเมื่อบริษัทรายงานงบที่แสดงผลของธุรกิจส่วนนั้น หรือเมื่อนักลงทุนที่ดูหลายอุตสาหกรรมเข้ามาเก็บ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนเดือน t ของพอร์ต sector แฝง (ไม่รวมตัวบริษัทเอง) ทำนายผลตอบแทนเดือน t+1 ของบริษัทได้ หลังคุมผลตอบแทนเดือน t ของ sector ตามป้าย ผลตอบแทนของหุ้นเอง และขนาด
  2. สัมประสิทธิ์ lead-lag เพิ่มตามความน่าจะเป็นของ sector แฝงใน soft GICS เช่น บริษัทที่ sector แฝงได้ 20% มีสัมประสิทธิ์สูงกว่าบริษัทที่ได้ 5% ข้อนี้ industry momentum และ lead-lag ระหว่างหุ้นใหญ่กับหุ้นเล็กไม่ทำนาย เพราะทั้งสองไม่ขึ้นกับสัดส่วนของธุรกิจที่ไม่ได้อยู่บนป้าย
  3. ผลตอบแทนของ sector ตามป้ายสะท้อนในราคาภายในเดือนเดียวกัน สัมประสิทธิ์ lead-lag ของ sector ตามป้ายจึงใกล้ศูนย์
- **ทดสอบเล็กสุด:** ทุกปีสร้าง embedding ด้วย SBERT แบบไม่ finetune จาก Item 1 ของ 10-K แล้วทำ logistic regression ทาย sector ตามวิธีของงาน โดยฝึกด้วยข้อมูลปีก่อนหน้าเท่านั้น นิยาม sector แฝงเป็น sector ที่ความน่าจะเป็นสูงสุดซึ่งไม่ใช่ป้าย ทำ Fama-MacBeth รายเดือน: ผลตอบแทนเดือน t+1 ถดถอยบนผลตอบแทนเดือน t ของพอร์ต sector แฝงแบบ value-weighted, ของ sector ตามป้าย, ของหุ้นเอง และขนาด แล้วแบ่งตัวอย่างเป็นห้ากลุ่มตามความน่าจะเป็นของ sector แฝง baseline คือแบบเดียวกันที่สุ่ม sector มาแทน sector แฝง
- **ข้อมูลที่ต้องใช้:** Item 1 ของ 10-K จาก SEC EDGAR (ฟรีตามการ์ด แต่ environment นี้เข้า EDGAR ไม่ได้ ผู้ใช้ต้องดึงมาให้) ป้าย GICS เป็นข้อมูลของ MSCI และ S&P ที่ต้องซื้อ ถ้าไม่มีให้ใช้ SIC จาก EDGAR แทน ผลตอบแทนรายเดือนยังต้องหาแหล่ง (Yahoo และ stooq เข้าจาก environment นี้ไม่ได้) SBERT all-mpnet-base-v2 เป็นโมเดลเปิด
- **คำถามตอนทดสอบ:**
  - Vamvourellis et al. (2023) ใช้ 10-K ปี 2022 ชุดเดียว soft GICS ที่สร้างจาก 10-K ปีอื่นนิ่งพอจะใช้ทุกปีไหม
  - ความน่าจะเป็นจาก classifier วัดสัดส่วนธุรกิจจริง หรือวัดแค่คำที่บริษัทเลือกใช้ ถ้าเทียบกับรายได้ตาม segment ในงบการเงิน สองอย่างนี้ไปทางเดียวกันไหม
  - Pinchuk (2023) พบว่าส่วนหนึ่งของ customer momentum มาจาก lead-lag ระหว่างหุ้นใหญ่กับหุ้นเล็ก ถ้าคุมขนาดของพอร์ต sector แฝงเทียบกับหุ้นตัวตามแล้ว ผลยังเหลือไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-vamvourellis-company-similarity-llm.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-032

**บริษัทที่อยู่ผิดกลุ่ม: ถูก sector ETF ตามป้ายลากไป และการย้ายกลุ่มที่ทายล่วงหน้าได้**

- **ที่มา:** [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** บริษัทที่ embedding อยู่ไกลจากแกนกลางของ sector ตามป้าย (เช่น MASS ที่ GICS จัดเป็น IT แต่ embedding อยู่ใกล้ Healthcare ใน Figure 2) ถูก sector ETF และกองทุนที่มี mandate ตาม sector ถือไว้เพราะป้าย ไม่ใช่เพราะธุรกิจ เมื่อเงินไหลเข้าออก ETF ของ sector ตามป้าย ผู้ดูแลกองทุนถูกบังคับให้ซื้อขายหุ้นตัวนี้ไปพร้อมทั้ง sector ราคาจึงเคลื่อนตาม sector ตามป้ายเกินกว่าที่ธุรกิจอธิบาย และกลับตัวเมื่อ flow หยุด เมื่อผู้จัดทำ GICS ย้ายบริษัทไป sector ที่ embedding ชี้ กองทุนฝั่งเดิมถูกบังคับขาย และกองทุนฝั่งใหม่ถูกบังคับซื้อในวันเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ห่างจากแกนกลางของ sector ตามป้ายมาก มี beta ต่อผลตอบแทนรายวันของ sector ETF ตามป้ายสูงเกินกว่า beta ของคู่ใกล้ที่สุดใน embedding และส่วนเกินนี้กลับตัวภายในไม่กี่วันถึงไม่กี่สัปดาห์
  2. ระยะจากแกนกลางที่วัดก่อนวันประกาศ ทำนายได้ว่าบริษัทไหนจะถูกย้าย sector ในการปรับ GICS ครั้งถัดไป ข้อนี้คำอธิบายแบบ flow ทั่วไปไม่ทำนาย เพราะไม่ได้ใช้ข้อความของบริษัท
  3. รอบวันที่การย้ายมีผล หุ้นที่ ETF ฝั่งใหม่ต้องซื้อมากกว่าที่ฝั่งเดิมต้องขาย มีผลตอบแทนผิดปกติเป็นบวก แล้วกลับตัวบางส่วนหลังวันนั้น
- **ทดสอบเล็กสุด:** ขั้นแรก คำนวณระยะ cosine ระหว่าง embedding ของแต่ละบริษัทกับค่าเฉลี่ยของ sector ตามป้าย แบ่งเป็นห้ากลุ่มภายในแต่ละ sector แล้วประมาณ beta รายวันต่อ sector ETF ในปีถัดไป เทียบกับ beta ต่อค่าเฉลี่ยผลตอบแทนของคู่ใกล้ 10 ตัวใน embedding และวัด autocorrelation ของส่วนเกิน ขั้นสอง ทำ event study รอบการปรับโครงสร้าง GICS ที่หารายชื่อได้: logit ทายการถูกย้ายด้วยระยะจากแกนกลางที่วัดก่อนวันประกาศ และผลตอบแทนผิดปกติรายวันจากวันประกาศถึง 20 วันหลังวันมีผล baseline คือบริษัทใน sector เดียวกันที่ไม่ถูกย้าย
- **ข้อมูลที่ต้องใช้:** Item 1 ของ 10-K จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึงเพราะ environment นี้เข้าไม่ได้) ป้าย GICS และประวัติการย้าย sector เป็นข้อมูลของ MSCI และ S&P ที่ต้องซื้อ หรือต้องหาแหล่งที่เปิดเผยรายชื่อการย้าย ผลตอบแทนรายวันของหุ้นและ sector ETF ยังต้องหาแหล่ง น้ำหนักของหุ้นใน ETF ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - การ์ดยก MASS เป็นตัวอย่างเดียวของบริษัทที่อยู่ผิดที่ (Figure 2) ถ้านับทั้งจักรวาล Russell 3000 มีบริษัทแบบนี้มากพอให้แบ่งห้ากลุ่มไหม
  - บริษัทที่อยู่ไกลแกนกลางอาจแค่เขียน Item 1 ด้วยภาษาแปลก ไม่ได้อยู่ผิดกลุ่มจริง ถ้าตรวจด้วยรายได้ตาม segment ยังเห็นผลเดิมไหม
  - การปรับโครงสร้าง GICS ครั้งใหญ่มีไม่กี่ครั้ง จำนวน event พอแยกผลจาก noise ไหม และประกาศล่วงหน้ากี่วัน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-vamvourellis-company-similarity-llm.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-033

**ความคล้ายส่วนที่การ finetune ด้วยป้ายอุตสาหกรรมลบทิ้ง คือเส้นทางที่ข่าวเดินช้า**

- **ที่มา:** [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md), [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md), ต่อยอดจาก [I-002](#i-002)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อขัดแย้งเป็นการทดสอบ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Vamvourellis et al. พบว่าการ finetune ด้วยป้าย GICS ทำให้ embedding แย่ลงในโจทย์ความคล้ายของผลตอบแทน แปลว่าการ finetune ลบความคล้ายบางส่วนที่ราคาเห็น ส่วนที่ถูกลบคือความเชื่อมโยงที่ข้ามเส้นแบ่งอุตสาหกรรม เช่น ลูกค้าร่วม เทคโนโลยีร่วม หรือวัตถุดิบร่วม ซึ่งนักวิเคราะห์ที่ถูกจัดทีมตามอุตสาหกรรมมักไม่ได้ดูทั้งสองฝั่ง ข่าวจึงข้ามเส้นนี้ช้า และผู้ปิดช่องว่างคือนักลงทุนที่ดูหลายอุตสาหกรรมซึ่งมาถึงทีหลัง ส่วน Ali (2020) สรุปว่า spillover ทั้งหมดจับได้ด้วยนักวิเคราะห์ร่วม ไอเดียนี้ทดสอบตรงจุดที่สองงานชี้คนละทาง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. นิยามความคล้ายส่วนเหลือ = cosine ใน SBERT ที่ไม่ finetune ลบ cosine ใน SBERT ที่ finetune ด้วยป้ายอุตสาหกรรม ผลตอบแทนเดือน t ของเพื่อนบ้านตามความคล้ายส่วนเหลือทำนายผลตอบแทนเดือน t+1 ของหุ้นในทิศเดียวกัน
  2. พลังทำนายนี้ยังอยู่หลังคุมสัญญาณ connected-stock ของ Ali (2020) และแรงที่สุดในคู่ที่ไม่มีนักวิเคราะห์ร่วม ถ้าข้อสรุปของ Ali ถูกทั้งหมด สัมประสิทธิ์นี้ต้องเป็นศูนย์หลังคุม ข้อนี้จึงแยกสองคำอธิบายออกจากกัน
  3. คู่ที่ความคล้ายส่วนเหลือสูงมี correlation ในเดือนเดียวกันต่ำกว่าคู่ใน industry เดียวกัน แต่มี lead-lag สูงกว่า
- **ทดสอบเล็กสุด:** ใช้ 10-K ปีละฉบับ ทำ SBERT สองแบบตามวิธีในงาน คือแบบไม่ finetune และแบบ finetune ด้วยคู่ข้อความที่ติดป้าย 1 ถ้าอยู่ industry เดียวกัน (ใช้ SIC แทน GICS ได้) เลือกเพื่อนบ้าน 10 ตัวต่อหุ้นตามความคล้ายส่วนเหลือ โดยตัดคู่ใน industry เดียวกันออก ทำ Fama-MacBeth รายเดือน: ผลตอบแทนเดือน t+1 บนผลตอบแทนเฉลี่ยเดือน t ของเพื่อนบ้านกลุ่มนี้ คุมผลตอบแทนเดือน t ของ industry ตัวเอง ของหุ้นเอง และของเพื่อนบ้านแบบนักวิเคราะห์ร่วม baseline คือเพื่อนบ้านตาม cosine ของ SBERT ที่ไม่ finetune โดยไม่ลบ
- **ข้อมูลที่ต้องใช้:** 10-K จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึงเพราะ environment นี้เข้าไม่ได้) ข้อมูลว่านักวิเคราะห์คนไหนวิเคราะห์หุ้นไหนยังต้องหาแหล่ง และยังไม่ทราบว่าฟรีหรือต้องซื้อ ผลตอบแทนรายเดือนยังต้องหาแหล่ง SBERT เป็นโมเดลเปิด
- **คำถามตอนทดสอบ:**
  - ผลที่ว่า finetune แล้วแย่ลงมาจาก 10-K ปี 2022 และ correlation ปี 2019–2022 ใน Vamvourellis et al. (2023) ในปีอื่นยังเห็นไหม
  - ความคล้ายส่วนเหลืออาจเป็นแค่ noise ของการ finetune ถ้าสุ่ม seed ของการ finetune หลายครั้ง คู่ที่ได้ซ้ำกันแค่ไหน
  - Ali (2020) สรุปว่ามี spillover แบบเดียว ถ้าหาข้อมูลนักวิเคราะห์ร่วมไม่ได้ จะใช้ตัวแทนอะไร และตัวแทนนั้นยังแยกสองคำอธิบายได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-vamvourellis-company-similarity-llm.md และ 2020-ali-shared-analyst-coverage.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-002](#i-002) แต่ใช้ความคล้ายส่วนที่การ finetune ลบออกเป็นตัวหาเส้น และทดสอบ lead-lag แทนการบรรจบของคู่
- **บทเรียนและไอเดียลูก:** –

### I-034

**เครื่องอ่านที่ตัดข้อความที่ 512 tokens: เพื่อนบ้านปลอมที่เกิดจากการตัด**

- **ที่มา:** [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q4, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** งานนี้ทดลอง embedding จาก 512, 1024 และ 1536 tokens แรกของ Item 1 และโมเดลหลายตัวรับข้อความได้จำกัด ถ้ากองทุน quant จำนวนมากสร้างกลุ่มเพื่อนบ้านจากข้อความที่ถูกตัด บริษัทที่ย่อหน้าแรกเล่าเรื่องต่างจากธุรกิจส่วนใหญ่ (เช่น เปิดด้วยวิสัยทัศน์ด้านเทคโนโลยี แต่รายได้มาจากธุรกิจเดิม) จะถูกเครื่องจัดเข้ากลุ่มผิด แล้วถูกซื้อขายไปพร้อมกลุ่มนั้นในกลยุทธ์ที่ใช้เพื่อนบ้านเป็นตัวอ้างอิง ผู้ถูกบังคับคือกลยุทธ์ที่ทำตามเพื่อนบ้านจากข้อความที่ถูกตัด ผู้ปิดช่องว่างคือนักลงทุนที่อ่านทั้งฉบับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในบริษัทที่ embedding ของ 512 tokens แรกต่างจาก embedding ของทั้งเอกสารมาก ผลตอบแทนรายวันเคลื่อนร่วมกับเพื่อนบ้านตามข้อความที่ถูกตัด เกินกว่าที่เพื่อนบ้านตามข้อความเต็มอธิบาย
  2. ส่วนเกินนี้เพิ่มขึ้นในช่วงที่โมเดลแบบ BERT ถูกใช้แพร่หลายในอุตสาหกรรม เทียบกับช่วงก่อนหน้า ความคล้ายทางธุรกิจไม่ทำนายการเปลี่ยนตามเวลาแบบนี้ เพราะธุรกิจของบริษัทไม่ได้เปลี่ยนตามการใช้โมเดล
  3. เมื่อหุ้นเบี่ยงตามเพื่อนบ้านจากข้อความที่ถูกตัด ส่วนที่เบี่ยงกลับตัวเข้าหาเพื่อนบ้านจากข้อความเต็มในหลายวันถึงหลายสัปดาห์ถัดมา
- **ทดสอบเล็กสุด:** ทุกปีสร้าง SBERT embedding สองแบบต่อบริษัท คือ 512 tokens แรก และค่าเฉลี่ยของทุกท่อนใน Item 1 เรียงบริษัทเป็นห้ากลุ่มตามระยะ cosine ระหว่างสองแบบ ในกลุ่มที่ห่างที่สุด ถดถอยผลตอบแทนรายวันของหุ้นบนผลตอบแทนเฉลี่ยของเพื่อนบ้าน 10 ตัวจากแต่ละแบบพร้อมกัน ดูสัมประสิทธิ์ของแบบ 512 แยกช่วงปีก่อนและหลังการใช้ BERT แพร่หลาย (ตั้งปีแบ่งก่อนดูผล เช่น 2019) แล้ววัดการกลับตัวของส่วนที่เบี่ยงใน 1 ถึง 20 วัน baseline คือกลุ่มที่สองแบบให้ embedding ใกล้กัน
- **ข้อมูลที่ต้องใช้:** Item 1 ของ 10-K จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึง) โมเดลเปิด SBERT หรือ BERT ผลตอบแทนรายวันยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ส่วนบรรยายของการ์ดบอกว่างานลองความยาว 512, 1024 และ 1536 tokens แต่ไม่ได้บอกว่าแต่ละความยาวให้ผลต่างกันแค่ไหน ถ้าแทบไม่ต่าง ช่องว่างระหว่างสองแบบมีพอให้เรียงห้ากลุ่มไหม
  - ไม่มีข้อมูลว่ากองทุนไหนใช้ข้อความที่ถูกตัด ปีที่ใช้แบ่งช่วงจึงเป็นการเดา ถ้าเลื่อนปีแบ่งไปหนึ่งหรือสองปี ผลยังเห็นไหม
  - บริษัทที่ย่อหน้าแรกต่างจากส่วนที่เหลือมากอาจกำลังเปลี่ยนธุรกิจจริง การเคลื่อนร่วมกับเพื่อนบ้านใหม่จึงอาจเป็นพื้นฐาน ไม่ใช่ flow จะแยกด้วยรายได้ตาม segment ได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-vamvourellis-company-similarity-llm.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-035

**ใช้ feature ที่ผูกคู่ไว้เป็นสัญญาณเตือนว่าคู่กำลังจะแตก**

- **ที่มา:** [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** งานนี้หา feature ชุดเล็กที่ถือกลุ่มไว้ด้วยกันด้วย activation patching แต่ใช้เพื่ออธิบายกลุ่มเท่านั้น ใน pairs trading ความเสียหายก้อนใหญ่มาจากคู่ที่ความสัมพันธ์แตก เช่น บริษัทหนึ่งขายธุรกิจหรือเปลี่ยนสินค้า เมื่อบริษัทยื่น 10-K ฉบับใหม่ ข้อความที่ทำให้ feature ผูกคู่ทำงานหายไปก่อนที่ spread จะแยกจนชน stop-loss คนที่เทรดคู่ด้วยราคาอย่างเดียวรู้ช้า เพราะเห็นแค่ spread กว้างขึ้น และอาจเปิดสถานะเพิ่มเพราะคิดว่าเป็นโอกาส
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่ activation ของ feature ผูกคู่ลดลงมากในฝั่งใดฝั่งหนึ่งหลังยื่น 10-K ใหม่ มีโอกาสที่ spread จะแตะ ±2σ (stop-loss ตามกติกาของงาน) ในปีถัดไปสูงกว่าคู่อื่น
  2. การลดลงของ feature เกิดก่อนที่ spread จะกว้าง stop-loss ที่ใช้สถิติราคาอย่างเดียวไม่ทำนายการแตกก่อนที่ spread จะกว้าง ข้อนี้จึงแยกกลไกนี้จากการอธิบายด้วยราคา
  3. การตัดคู่ที่ feature หายออกก่อนเปิดสถานะ ลดจำนวนครั้งที่ชน stop-loss ได้มากกว่าที่ลดจำนวนครั้งที่ปิดที่ค่าเฉลี่ย
- **ทดสอบเล็กสุด:** ใช้ชุดข้อมูล feature ที่ผู้เขียนปล่อยไว้ ทำคู่ตามกติกาในงาน (correlation รายเดือนเกิน 0.95 และ Engle-Granger p < 0.01) แต่ใช้ช่วง in-sample แบบหน้าต่างเลื่อน สำหรับแต่ละคู่ เลือก feature 5 ตัวที่ activation ร่วมของสองบริษัทสูงสุดเป็นตัวแทนแบบง่ายของ feature ผูกคู่ (รอบแรกยังไม่ต้องทำ activation patching) วัดการลดลงของ activation ในฉบับใหม่ แบ่งคู่เป็นสองกลุ่มด้วยเกณฑ์ที่ตั้งก่อน (เช่น ลดเกินครึ่ง) แล้วนับสัดส่วนการชน ±2σ เทียบกับการปิดที่ค่าเฉลี่ยในปีถัดไป baseline คือการสุ่มแบ่งคู่เป็นสองกลุ่มด้วยสัดส่วนเท่ากัน
- **ข้อมูลที่ต้องใช้:** ชุดข้อมูลคำอธิบายบริษัท feature ที่สกัดแล้ว และผลตอบแทน ที่ผู้เขียนปล่อยไว้ (ฟรีตามการ์ด) ถ้าจะสกัดเองใช้ Llama 3.1 8B กับ SAE ของ EleutherAI บน Hugging Face (ฟรีตามการ์ด) ราคาสำหรับคำนวณ spread ยังต้องหาแหล่ง เพราะ Yahoo Finance ที่งานใช้เข้าจาก environment นี้ไม่ได้ ผู้ใช้ต้องดึงมาให้
- **คำถามตอนทดสอบ:**
  - PCA ในงานถูก fit ครั้งเดียวบนข้อมูลทั้งปี 1996–2020 (เชิงอรรถ 6 ตามการ์ด) ถ้าใช้ feature ก่อน PCA หรือ fit PCA แบบหน้าต่างขยาย ยังเห็นผลไหม
  - 10-K ยื่นปีละครั้ง ความสัมพันธ์ที่แตกกลางปีจะเห็นช้าเกินไปไหม ถ้าใช้ 10-Q หรือ 8-K แทนจะเร็วขึ้นแค่ไหน
  - feature ที่หายอาจหายเพราะบริษัทเปลี่ยนวิธีเขียน ไม่ได้เปลี่ยนธุรกิจ จะแยกสองกรณีนี้ด้วยอะไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-molinari-sae-company-similarity.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-036

**บริษัทสะพานใน MST: ราคาควรเป็นค่าผสมของสองกลุ่ม**

- **ที่มา:** [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** MST ตัดเส้นที่ยาวกว่า θ แล้วทิ้งเส้นที่ถูกตัด บริษัทที่อยู่ปลายเส้นที่ถูกตัด หรือเป็นจุดเชื่อมระหว่างสองกลุ่ม คือบริษัทที่มีลักษณะของสองธุรกิจ นักลงทุนและกองทุนที่จัดหุ้นตามกลุ่มเดียวตีราคาหุ้นตัวนี้ตามกลุ่มที่มันถูกจัดเข้าไป เมื่อสองกลุ่มเคลื่อนคนละทาง ราคาของบริษัทสะพานจึงตามกลุ่มของตัวเองมากเกินไปและตามอีกกลุ่มน้อยเกินไป ผู้ปิดช่องว่างคือนักลงทุนที่ตีราคาจากธุรกิจทั้งสองส่วน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ส่วนเหลือของผลตอบแทนบริษัทสะพาน เมื่อเทียบกับค่าผสมของผลตอบแทนสองกลุ่ม (ถ่วงตามระยะในต้นไม้) กลับตัวแรงกว่าส่วนเหลือเมื่อเทียบกับกลุ่มเดียว
  2. ในบริษัทที่อยู่กลางกลุ่ม การใช้ค่าผสมสองกลุ่มไม่ได้เพิ่มการกลับตัวเมื่อเทียบกับกลุ่มเดียว industry reversal ทั่วไปไม่ทำนายความต่างระหว่างบริษัทสะพานกับบริษัทกลางกลุ่มแบบนี้
- **ทดสอบเล็กสุด:** ใช้ชุดข้อมูล feature ของผู้เขียน สร้าง MST รายปีด้วย normalized cosine distance และเลือก θ แบบ G_CDR (จากหน้าต่างย้อนหลังเท่านั้น) นิยามบริษัทสะพานเป็นบริษัทที่มีเส้นใน MST ที่ถูกตัดต่อไปยังอีกกลุ่ม ทุกเดือนคำนวณส่วนเหลือของผลตอบแทนเดือน t เทียบกับ (ก) กลุ่มตัวเอง และ (ข) ค่าผสมสองกลุ่ม แล้ว sort เป็นห้ากลุ่มตามส่วนเหลือแต่ละแบบ ดูผลตอบแทนเดือน t+1 ของพอร์ตปลายล่างลบปลายบน แยกบริษัทสะพานกับบริษัทกลางกลุ่ม baseline คือการผสมกับกลุ่มที่สุ่มเลือก
- **ข้อมูลที่ต้องใช้:** ชุดข้อมูลของผู้เขียน (ฟรีตามการ์ด ครอบคลุมถึงปี 2020) ถ้าจะต่อหลังปี 2020 ต้องดึงผลตอบแทนรายเดือนเพิ่ม ซึ่งผู้ใช้ต้องดึงเพราะ Yahoo เข้าจาก environment นี้ไม่ได้
- **คำถามตอนทดสอบ:**
  - θ ของ G_CD ถูกเลือกจาก temporal cross-validation บนช่วงที่ครอบคลุม 25% และ 50% ของข้อมูล ถ้าใช้ θ แบบ G_CDR ที่เลือกจากหน้าต่างย้อนหลัง จำนวนบริษัทสะพานในแต่ละปีมีพอไหม
  - บริษัทสะพานอาจเป็นบริษัทเล็กที่สภาพคล่องต่ำ ผลกลับตัวรายเดือนเหลือหลังหัก spread ราคาซื้อขายและค่าธรรมเนียมรายย่อยไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-molinari-sae-company-similarity.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-037

**แนวคิดฮิตที่โผล่ใหม่ใน 10-K: ราคากระโดดแล้วกลับตัว**

- **ที่มา:** [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** SAE features ตีความได้เป็นแนวคิด เช่น AI, blockchain หรือพลังงานสะอาด และการรวมแบบ feature summing ทำงานคล้ายการนับคำ เมื่อบริษัทเพิ่มข้อความเกี่ยวกับแนวคิดที่ตลาดกำลังสนใจใน 10-K ฉบับใหม่ นักลงทุนรายย่อยและกองทุนตามธีมที่คัดหุ้นจากคำค้นจะซื้อทันที ถ้าธุรกิจจริงไม่ได้เปลี่ยน ราคาส่วนที่ขึ้นเพราะคำจะกลับเมื่องบไตรมาสถัดๆ ไปไม่แสดงรายได้จากแนวคิดนั้น ไอเดียนี้เปลี่ยนจากการดูระดับของ feature ในปีเดียว ไปดูการเปลี่ยนแปลงข้ามปี และดูช่วงถือ 1 ถึง 12 เดือน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ activation ของ feature แนวคิดฮิตเพิ่มมากที่สุดเมื่อเทียบกับฉบับก่อน มีผลตอบแทนผิดปกติเป็นบวกในไม่กี่วันรอบวันยื่น และติดลบในช่วง 3 ถึง 12 เดือนถัดมา
  2. การกลับตัวแรงกว่าในบริษัทที่รายได้ตาม segment ไม่เปลี่ยน และอ่อนในบริษัทที่รายได้เปลี่ยนตาม ข้อนี้คำอธิบายว่าบริษัทเปลี่ยนธุรกิจจริงไม่ทำนาย เพราะถ้าเปลี่ยนจริงก็ไม่ควรกลับตัว
  3. feature ของแนวคิดที่ไม่ได้อยู่ในกระแส (เช่น logistics หรือประกันภัย) ที่เพิ่มขึ้นแบบเดียวกัน ไม่ให้รูปแบบกระโดดแล้วกลับตัว
- **ทดสอบเล็กสุด:** ใช้ feature จากชุดข้อมูลของผู้เขียน เลือก feature แนวคิดฮิตจากคำอธิบายที่ Gemini เขียน โดยตั้งรายชื่อก่อนดูผลตอบแทน ทุกปีคำนวณการเปลี่ยนแปลงของ activation รวมต่อความยาวเอกสาร ทำ event study รอบวันยื่น 10-K (หน้าต่าง −1 ถึง +5 วัน) และดูผลตอบแทนผิดปกติสะสมรายเดือน 12 เดือนหลังยื่น เทียบกลุ่มที่เพิ่มมากที่สุดกับกลุ่มที่ไม่เปลี่ยน ปรับด้วยขนาดและ momentum baseline คือ feature ของแนวคิดไม่ฮิตที่เพิ่มขึ้นในขนาดเท่ากัน
- **ข้อมูลที่ต้องใช้:** feature จากชุดข้อมูลของผู้เขียน (ฟรีตามการ์ด ถึงปี 2020) วันยื่น 10-K จาก SEC EDGAR (ผู้ใช้ต้องดึงเพราะ environment นี้เข้าไม่ได้) ผลตอบแทนรายวันยังต้องหาแหล่ง รายได้ตาม segment ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ชุดข้อมูลที่ผู้เขียนปล่อยเป็น feature ก่อนหรือหลัง PCA ถ้าเป็นหลัง PCA ที่ fit บนข้อมูลทั้งช่วง (เชิงอรรถ 6 ตามการ์ด) การวัดการเปลี่ยนแปลงข้ามปีจะมีข้อมูลอนาคตปนไหม
  - การเลือกว่าแนวคิดไหนฮิตในปีไหนอาจเป็นการมองย้อนหลัง จะนิยามความฮิตด้วยข้อมูลที่มี ณ วันนั้น เช่น จำนวนบริษัทที่เพิ่ม feature เดียวกันในปีก่อนหน้า ได้ไหม
  - ตัวอย่างของงานจบปี 2020 ช่วงหลังจากนั้นต้องสกัด feature เพิ่มเอง ผลจากช่วงเก่ายังเห็นในช่วงใหม่ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-molinari-sae-company-similarity.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-038

**นับความลึกของโหวตเป็นจำนวนเหตุผลที่ไม่ซ้ำกัน ไม่ใช่จำนวนคู่**

- **ที่มา:** [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md), [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Robot Wealth เสนอให้ใช้ consistency × √depth เป็นจำนวน sigma ของสัญญาณ ซึ่งเท่ากับถือว่าโหวตจากแต่ละคู่เป็นอิสระต่อกัน แต่ถ้าคู่หลายคู่ของหุ้นตัวเดียวถูกผูกไว้ด้วยเหตุผลเดียวกัน (เช่น ทุกคู่มี feature เรื่องลูกค้าเป็นโรงพยาบาลร่วมกัน) โหวตเหล่านั้นคือเสียงเดียวที่พูดซ้ำ ข่าวเดียวที่กระทบเหตุผลนั้นทำให้ทุกคู่โหวตทางเดียวกันพร้อมกัน feature ที่อธิบายกลุ่มจาก SAE ซึ่ง Molinari et al. ใช้เพื่อตีความเท่านั้น ใช้แยกได้ว่าโหวตไหนมาจากเหตุผลเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เมื่อนับความลึกเป็นจำนวนกลุ่มเหตุผลที่ไม่ซ้ำกัน (จัดกลุ่มคู่ตาม feature ผูกคู่) consistency × √(ความลึกแบบเหตุผล) ทำนายการกลับตัวของหุ้นได้แม่นกว่า consistency × √(จำนวนคู่)
  2. ในหุ้นที่มีหลายคู่แต่ทุกคู่มาจากเหตุผลเดียว คะแนนแบบนับคู่ให้สัญญาณแรงเกินจริง และหุ้นกลุ่มนี้กลับตัวน้อยกว่าที่คะแนนบอก ถ้าโหวตเป็นอิสระต่อกันจริง สองวิธีนับต้องให้ผลเท่ากัน
- **ทดสอบเล็กสุด:** ใช้คู่จากกลุ่ม SAE ของ Molinari et al. แล้วทำสัญญาณแบบ triangulated รายวันตามที่ Robot Wealth บรรยาย (z-score ของ spread แต่ละคู่ยุบเป็นโหวตรายหุ้น) คำนวณสองคะแนนต่อหุ้นต่อวัน: แบบนับคู่ และแบบนับกลุ่มเหตุผล (คู่ที่ feature ผูกคู่ห้าตัวแรกซ้ำกันเกินครึ่งนับเป็นกลุ่มเดียว เกณฑ์ตั้งก่อนดูผล) sort หุ้นเป็นห้ากลุ่มตามแต่ละคะแนน ดูผลตอบแทน 1 ถึง 5 วันถัดไป แล้วเทียบ spread ของสองแบบ baseline คือการจัดกลุ่มเหตุผลแบบสุ่มที่มีจำนวนกลุ่มเท่ากัน
- **ข้อมูลที่ต้องใช้:** feature และกลุ่มจากชุดข้อมูลของ Molinari et al. (ฟรีตามการ์ด) ราคารายวันยังต้องหาแหล่ง (Yahoo เข้าจาก environment นี้ไม่ได้ ผู้ใช้ต้องดึง) รายละเอียดสูตรของ Robot Wealth ต้องอ่านจากซีรีส์ต้นทาง
- **คำถามตอนทดสอบ:**
  - ซีรีส์ของ Robot Wealth (ตอน 6) จัดตัวกรอง depth/consistency ไว้ในลำดับที่เพิ่มผลได้น้อยกว่าการเลือกคู่ ถ้าการเปลี่ยนวิธีนับความลึกเปลี่ยนผลแค่เล็กน้อย จะแยกจาก noise ได้ไหม
  - Molinari et al. ใช้ผลตอบแทนรายเดือน แต่สัญญาณแบบ triangulated เป็นรายวัน feature ที่เปลี่ยนปีละครั้งเข้ากับการเทรดรายวันไหม
  - ถ้าไม่ทำ activation patching จริง การใช้ activation ร่วมสูงสุดเป็นตัวแทน feature ผูกคู่ แยกเหตุผลได้ละเอียดพอไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-molinari-sae-company-similarity.md และ 2026-robotwealth-small-crowds.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-039

**การถือที่โมเดลทายไม่ถูก: ความเชื่อของผู้จัดการที่ไม่ได้มาจากสไตล์**

- **ที่มา:** [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** งานนี้ใช้การทายสินทรัพย์ที่ถูกปิดไว้ในพอร์ตเป็นแค่โจทย์ประเมินโมเดล ถ้าโมเดลทายการถือรายการหนึ่งได้ แปลว่าการถือนั้นเป็นไปตามสไตล์ของกองทุน คือถือเพราะคล้ายกับสิ่งที่ถืออยู่แล้ว ถ้าทายไม่ได้ แปลว่าผู้จัดการตั้งใจเลือกสิ่งที่ไม่เข้ากับพอร์ต ซึ่งอาจมาจากข้อมูลหรือการวิเคราะห์เฉพาะ ผู้รู้ก่อนคือผู้จัดการรายนั้น ผู้รู้ช้าคือตลาดซึ่งเห็นการถือผ่าน 13F หลังไตรมาสจบ และราคาปรับตามเมื่อข้อมูลที่ผู้จัดการเห็นปรากฏในงบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่สัดส่วนการถือแบบทายไม่ถูกสูง (ถ่วงด้วยมูลค่าการถือ) มีผลตอบแทนไตรมาสถัดไปสูงกว่าหุ้นที่ถูกถือแบบทายถูก เมื่อระดับการถือของสถาบันเท่ากัน
  2. ส่วนต่างนี้ยังอยู่หลังคุม active share ของกองทุนและจำนวนกองทุนที่ถือ ตัววัดความมั่นใจของกองทุนแบบทั่วไปไม่ได้ใช้บริบทของพอร์ต จึงไม่ทำนายว่าการถือที่ขัดกับสไตล์ของกองทุนเองจะให้ผลต่างจากการถือที่เข้ากับสไตล์
  3. ผลตอบแทนส่วนเกินกระจุกรอบประกาศงบในไตรมาสถัดไป ถ้าที่มาเป็นข้อมูล ไม่ใช่ flow
- **ทดสอบเล็กสุด:** ใช้ 13F รายไตรมาส ฝึก Word2Vec ตามวิธีของงาน (เรียงสินทรัพย์ตามน้ำหนักจากมากไปน้อย) ด้วยข้อมูลถึงไตรมาส q−1 เท่านั้น ในไตรมาส q คำนวณความน่าจะเป็นที่โมเดลทายหุ้นแต่ละตัวได้จากหุ้นรอบข้างในพอร์ตเดียวกัน แล้วรวมเป็นคะแนนต่อหุ้น เลื่อนวันใช้ข้อมูลไปหลังวันยื่น 13F จริง sort เป็นห้ากลุ่ม ดูผลตอบแทนรายเดือนสามเดือนถัดไป และผลตอบแทนผิดปกติรอบประกาศงบ baseline คือการ sort ด้วยจำนวนสถาบันที่ถือ
- **ข้อมูลที่ต้องใช้:** 13F จาก SEC (ฟรีตามการ์ด แต่ EDGAR เข้าจาก environment นี้ไม่ได้ ผู้ใช้ต้องดึง) งานต้นทางใช้ FactSet Ownership ที่ต้องซื้อสำหรับกองทุนรวมและ ETF ผลตอบแทนรายเดือนและวันประกาศงบยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - งานต้นทางใช้ข้อมูลระดับกองทุนจาก FactSet ด้วย ถ้าใช้ 13F อย่างเดียว ซึ่งรายงานระดับบริษัทจัดการที่มีหลายกองทุนรวมกัน บริบทของพอร์ตยังมีความหมายพอไหม
  - การ์ดบอกว่า Word2Vec ไม่สนลำดับภายในหน้าต่างบริบท ความแม่นของการทายจึงขึ้นกับขนาดหน้าต่าง ผลไวต่อขนาดหน้าต่างแค่ไหน
  - หุ้นเล็กที่มีคนถือน้อยถูกทายยากโดยธรรมชาติ คะแนนทายไม่ถูกจะซ้ำกับขนาดหรือความไม่นิยมของหุ้นไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-gabaix-asset-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-040

**หุ้นที่มีสองตัวตน: embedding ตามบริบทบอกว่าใครถือหุ้นด้วยเหตุผลอะไร**

- **ที่มา:** [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ผู้เขียนระบุเองว่า Word2Vec ให้บริษัทหนึ่งมีเวกเตอร์เดียวแม้มีหลายธุรกิจ แต่ BERT ที่ปรับมาใช้กับการถือครองให้เวกเตอร์ตามบริบทได้ หุ้นตัวเดียวกันในพอร์ตกองทุนเทคโนโลยีกับในพอร์ตกองทุนค้าปลีกจึงได้เวกเตอร์ต่างกัน หุ้นที่เวกเตอร์ตามบริบทกระจายมากถูกถือโดยกลุ่มลูกค้าที่ถือด้วยเหตุผลต่างกัน เมื่อเงินไหลออกจากกองทุนกลุ่มหนึ่งแต่ไหลเข้าอีกกลุ่ม ผู้จัดการแต่ละฝั่งถูกบังคับขายหรือซื้อตาม flow ของตัวเอง ราคาจึงถูกดึงตามฝั่งที่ flow แรงกว่า ไม่ใช่ตามพื้นฐาน และส่วนที่ถูกดึงกลับเมื่อ flow หยุด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในหุ้นที่เวกเตอร์ตามบริบทกระจายมาก ผลตอบแทนรายไตรมาสอธิบายได้ด้วย flow ที่แยกตามกลุ่มลูกค้า (ถ่วงด้วยส่วนที่แต่ละกลุ่มถือ) ดีกว่า flow รวมของผู้ถือทั้งหมด
  2. เมื่อ flow ของสองกลุ่มไปคนละทาง หุ้นที่มีสองตัวตนเคลื่อนตามกลุ่มที่ flow แรงกว่า แล้วกลับตัวในไตรมาสถัดไป ตัววัดแรงกดดันจาก flow แบบรวมไม่ทำนายข้อนี้ เพราะ flow ของสองกลุ่มที่หักล้างกันทำให้ flow รวมใกล้ศูนย์
- **ทดสอบเล็กสุด:** เริ่มแบบไม่ต้องฝึก BERT: แบ่งกองทุนเป็นสองกลุ่มตามสไตล์ที่ประกาศ ฝึก Word2Vec แยกบนพอร์ตของแต่ละกลุ่ม จัดแกนสองโมเดลด้วย Procrustes แล้วใช้ระยะระหว่างเวกเตอร์ของหุ้นเดียวกันในสองโมเดลเป็นตัวแทนความกระจาย คำนวณ flow รายไตรมาสของแต่ละกลุ่มจากการเปลี่ยนแปลงสินทรัพย์สุทธิที่หักผลตอบแทนของพอร์ตแล้ว จากนั้นถดถอยผลตอบแทนไตรมาส q และ q+1 บน flow แยกกลุ่มและ flow รวม แบ่งหุ้นเป็นสามกลุ่มตามความกระจาย baseline คือแบ่งกองทุนเป็นสองกลุ่มแบบสุ่ม
- **ข้อมูลที่ต้องใช้:** การถือของกองทุนรวมและ ETF รายไตรมาส (FactSet Ownership ต้องซื้อตามการ์ด) หรือ 13F ที่ฟรีแต่หยาบกว่า ข้อมูล flow และสไตล์ที่กองทุนประกาศยังต้องหาแหล่ง ผลตอบแทนรายไตรมาสยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - การ์ดไม่ได้บอกว่า BERT ของงานให้ผลต่างจาก Word2Vec มากแค่ไหน ถ้าเวกเตอร์ตามบริบทแทบไม่ต่างกันระหว่างกองทุน ความกระจายจะมีพอให้แบ่งกลุ่มไหม
  - การจัดแกนสองโมเดลด้วย Procrustes ยืมจากงานของ Donets (2026) ซึ่งพิสูจน์ความแม่นสำหรับปริภูมิย่อยร่วม แม่นพอสำหรับหุ้นรายตัวไหม
  - flow ที่คำนวณจากสินทรัพย์สุทธิปนผลตอบแทนของพอร์ตเอง การหักผลตอบแทนออกแยก flow จริงได้ครบไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-gabaix-asset-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-041

**สองแผนที่ไม่ตรงกัน: ใกล้กันในพอร์ตแต่ไกลกันในธุรกิจ และกลับกัน**

- **ที่มา:** [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md), [Company Similarity using Large Language Models](papers/cards/2023-vamvourellis-company-similarity-llm.md), ต่อยอดจาก [I-003](#i-003)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** embedding จากการถือครองของ Gabaix et al. บอกว่าใครถือหุ้นร่วมกัน embedding จาก 10-K ของ Vamvourellis et al. บอกว่าธุรกิจคล้ายกัน คู่ที่ใกล้กันในพอร์ตแต่ไกลกันในธุรกิจถูกผูกด้วยคนถือ เมื่อผู้ถือร่วมได้เงินเข้าหรือออก ราคาสองตัวถูกดันไปด้วยกันเกินจริงแล้วกลับตัว คู่ที่ใกล้กันในธุรกิจแต่ไกลกันในพอร์ตไม่มีผู้ถือร่วมที่คอยเทียบราคาสองตัว ข่าวของตัวหนึ่งจึงไปถึงอีกตัวช้า และผู้ปิดช่องว่างคือนักลงทุนของหุ้นตัวตามซึ่งรู้ข่าวทีหลัง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ใกล้ในพอร์ต-ไกลในธุรกิจ: correlation ในเดือนเดียวกันสูง และหุ้นที่วิ่งตามกลุ่มนี้กลับตัวในเดือนถัดไป (cross-stock reversal)
  2. คู่ใกล้ในธุรกิจ-ไกลในพอร์ต: ผลตอบแทนของเพื่อนบ้านในเดือน t ทำนายผลตอบแทนเดือน t+1 ในทิศเดียวกัน (lead-lag) และผลแรงขึ้นเมื่อจำนวนผู้ถือร่วมน้อยลง คำอธิบายที่ใช้ความคล้ายแบบเดียวไม่ทำนายว่าสองกลุ่มนี้ให้เครื่องหมายตรงข้ามกัน
- **ทดสอบเล็กสุด:** ทุกปีสร้างสองแผนที่ด้วยเครื่องมือของแต่ละงาน (Word2Vec บนพอร์ตจาก 13F และ SBERT บน Item 1) แปลงความคล้ายในแต่ละแผนที่เป็นเปอร์เซ็นไทล์ เลือกคู่ที่อันดับต่างกันมากสองแบบ (บนสุด 5% ในแผนที่หนึ่ง แต่ต่ำกว่ามัธยฐานในอีกแผนที่) ทุกเดือนคำนวณผลตอบแทนเฉลี่ยของเพื่อนบ้านแต่ละแบบ แล้วทำ Fama-MacBeth ผลตอบแทนเดือน t+1 บนสองตัวแปรพร้อมกัน ใช้ 13F หลังวันยื่นจริง baseline คือเพื่อนบ้านที่ใกล้ในทั้งสองแผนที่
- **ข้อมูลที่ต้องใช้:** 13F จาก SEC (ฟรีตามการ์ดของ Gabaix ผู้ใช้ต้องดึงเพราะ environment นี้เข้า EDGAR ไม่ได้) Item 1 ของ 10-K จาก SEC EDGAR (ฟรีตามการ์ดของ Vamvourellis ผู้ใช้ต้องดึง) ผลตอบแทนรายเดือนยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - [I-001](#i-001) และ [I-003](#i-003) ในสมุดใช้แนวคิดใกล้กัน ไอเดียนี้ใช้ความไม่ตรงกันของสองแผนที่กำหนดทิศโดยไม่ต้องให้ LLM จำแนกเส้น ผลที่ได้ต่างจาก [I-003](#i-003) แค่ไหน
  - embedding จากการถือครองอาจรวมข้อมูลธุรกิจไว้แล้ว เพราะกองทุนเลือกหุ้นตามธุรกิจ คู่ที่สองแผนที่ไม่ตรงกันมีจำนวนพอไหม
  - Vamvourellis et al. วัดความคล้ายกับ correlation ของผลตอบแทนรายวัน แต่การทดสอบนี้ใช้รายเดือน ความคล้ายจาก 10-K ยังสัมพันธ์กับผลตอบแทนรายเดือนไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-gabaix-asset-embeddings.md และ 2023-vamvourellis-company-similarity-llm.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-003](#i-003) โดยใช้ความไม่ตรงกันของสองแผนที่แทนการจำแนกด้วย LLM
- **บทเรียนและไอเดียลูก:** –

### I-042

**กองทุนลดหย่อนภาษีไทยช่วงปลายปี: แรงซื้อบังคับตามเพื่อนบ้านในพอร์ต**

- **ที่มา:** [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md), ความรู้ทั่วไปของผู้ช่วยเรื่องกองทุนลดหย่อนภาษีของไทย (SSF, RMF) และจังหวะเงินไหลเข้า ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** ในตลาดหุ้นไทย กองทุนรวมที่ใช้ลดหย่อนภาษี เช่น SSF และ RMF อาจได้เงินไหลเข้ากระจุกช่วงก่อนสิ้นปีภาษี ผู้จัดการต้องนำเงินใหม่ไปซื้อหุ้นตามพอร์ตเดิมโดยไม่สนราคา หุ้นที่อยู่ใกล้พอร์ตของกองทุนกลุ่มนี้ใน embedding ที่เรียนจากการถือของกองทุนไทย จึงถูกซื้อพร้อมกันในช่วงเดียว ราคาถูกดันขึ้นช่วงเงินเข้า และกลับตัวเมื่อเงินหยุดเข้าในต้นปี ผู้ปิดช่องว่างคือนักลงทุนที่ขายให้กองทุนช่วงปลายปีแล้วซื้อคืนต้นปี
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่อยู่ใกล้แกนกลางของพอร์ตกองทุนลดหย่อนภาษีใน embedding มีผลตอบแทนเกินตลาดในช่วงที่เงินไหลเข้ากองทุนกลุ่มนี้กระจุก และติดลบในช่วงต้นปีถัดไป
  2. ขนาดของผลแต่ละปีขึ้นกับยอดเงินไหลเข้าของปีนั้น ไม่ใช่กับผลประกอบการของหุ้น ข้อนี้ window dressing และผลเดือนมกราคมทั่วไปไม่ทำนาย เพราะทั้งสองไม่ขึ้นกับยอดเงินเข้ากองทุนกลุ่มนี้
  3. embedding จากการถือจับหุ้นที่ได้แรงซื้อได้แม่นกว่าการดูแค่หุ้นสิบอันดับแรกที่กองทุนกลุ่มนี้ถือ เพราะรวมหุ้นที่ผู้จัดการมักซื้อเพิ่มเมื่อมีเงินใหม่
- **ทดสอบเล็กสุด:** เก็บการถือของกองทุนหุ้นไทยรายเดือนหรือรายไตรมาส ฝึก Word2Vec แบบในงาน (เรียงหุ้นในพอร์ตตามน้ำหนัก) แยกนิยามกลุ่มกองทุนลดหย่อนภาษี แล้วคำนวณความใกล้ของหุ้นแต่ละตัวกับค่าเฉลี่ยของพอร์ตกลุ่มนี้ ด้วยข้อมูลถึงสิ้นกันยายนของทุกปี sort หุ้นใน SET เป็นห้ากลุ่ม ดูผลตอบแทนเกินตลาดรายสัปดาห์ตั้งแต่ตุลาคมถึงมีนาคมปีถัดไป และถดถอยส่วนต่างรายปีบนยอดเงินไหลเข้าของกองทุนกลุ่มนี้ baseline คือการ sort ด้วยน้ำหนักการถือรวมของกองทุนหุ้นทั้งหมด
- **ข้อมูลที่ต้องใช้:** การถือของกองทุนไทยและยอดเงินไหลเข้ากองทุนลดหย่อนภาษีรายเดือนยังต้องหาแหล่ง (เช่น ข้อมูลที่ บลจ. หรือหน่วยงานกำกับเปิดเผย ยังไม่ได้ตรวจว่าละเอียดถึงหุ้นทุกตัวไหม) ราคาหุ้นไทยรายวันยังต้องหาแหล่ง งานต้นทางใช้ข้อมูลสหรัฐฯ จาก FactSet (ต้องซื้อ) และ 13F (ฟรี)
- **คำถามตอนทดสอบ:**
  - เงินไหลเข้ากองทุนลดหย่อนภาษีกระจุกช่วงปลายปีจริงไหม และกระจุกเดือนไหน ต้องตรวจจากยอดเงินไหลเข้ารายเดือนก่อน
  - กองทุนไทยเปิดเผยการถือครบทุกตัวบ่อยแค่ไหน ถ้าเห็นแค่สิบอันดับแรก Word2Vec เรียนจากพอร์ตที่ไม่ครบได้ไหม
  - การ์ดบอกว่างานนี้ทำกับหุ้นสหรัฐฯ และไม่ได้เสนอกลยุทธ์เทรด จำนวนกองทุนและหุ้นในไทยพอให้ฝึก embedding ไหม
  - ส่วนต่างรายสัปดาห์ของหุ้นไทยขนาดกลางเหลือหลังหักค่าธรรมเนียมและ spread ของรายย่อยไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-gabaix-asset-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-043

**ความสำคัญของ PC ที่พุ่งขึ้นคือการกระจุกตัว: ตามตอนขึ้น สวนตอนคลาย**

- **ที่มา:** [Institutional Co-Holdings Geometries](papers/cards/2026-donets-coholdings-geometries.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, กลับทิศ
- **คำถาม:** Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ความสำคัญสัมพัทธ์ ω ของแต่ละ PC บอกว่าดอลลาร์เชิงรุกของสถาบันกระจุกในทิศไหนมากแค่ไหน (PC1 แกว่งระหว่าง 4% ถึง 40%) เมื่อ ω ของ PC หนึ่งพุ่งขึ้น แปลว่าผู้จัดการจำนวนมากวางเดิมพันทิศเดียวกัน หุ้นที่อยู่ปลายแกนนั้นถูกซื้อหรือขายพร้อมกันจนราคาเกินพื้นฐาน เมื่อการกระจุกตัวคลาย ผู้จัดการถอนเดิมพันพร้อมกัน หุ้นกลุ่มเดียวกันจึงกลับตัว ผู้ปิดช่องว่างคือนักลงทุนที่ไม่ได้อยู่ในเดิมพันนั้นซึ่งรับซื้อตอนผู้จัดการถอน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. พอร์ต long-short ที่ sort ด้วย asset score ของ PC k ให้ผลตอบแทนบวกในไตรมาสที่ ω_k เพิ่ม และติดลบในไตรมาสหลังจาก ω_k เริ่มลดจากจุดสูง
  2. ขนาดการกลับตัวหลังจุดสูงเพิ่มตามระดับที่ ω_k ขึ้นไปถึง ปัจจัยพื้นฐานที่คงที่ไม่ทำนายว่าผลตอบแทนของแกนเดียวกันจะเปลี่ยนเครื่องหมายตามการกระจุกตัวของเงินสถาบัน
  3. ผลแรงกว่าในหุ้นที่สถาบันเชิงรุกถือสัดส่วนสูง และอ่อนในหุ้นที่ส่วนใหญ่ถือโดยกองทุน passive
- **ทดสอบเล็กสุด:** ทำ PCA บนเมทริกซ์ X_q ตามนิยามในงาน (active weight ถ่วงด้วยส่วนแบ่ง AUM, K = 10) และจัดแกนด้วย Procrustes แบบ naive chained ซึ่งใช้เฉพาะข้อมูลอดีต เลื่อนวันใช้ข้อมูลไป 45 วันหลังสิ้นไตรมาส ทุกไตรมาสคำนวณ ω_k และการเปลี่ยนแปลง sort หุ้นเป็นห้ากลุ่มตาม asset score ของ PC ที่ ω เปลี่ยนมากที่สุด ดูผลตอบแทนรายเดือนสามเดือนถัดไปของพอร์ตปลายบนลบปลายล่าง แยกตามเครื่องหมายของ Δω_k baseline คือพอร์ตแบบเดียวกันที่ sort ด้วย PC ที่ ω ไม่เปลี่ยน
- **ข้อมูลที่ต้องใช้:** 13F รายไตรมาส: งานใช้ LSEG S34 ผ่าน WRDS ซึ่งต้องซื้อ ทางเลือกคือ 13F จาก SEC EDGAR ที่ผู้ใช้ต้องดึงและทำความสะอาดเอง (environment นี้เข้า EDGAR ไม่ได้) ราคาและจำนวนหุ้นรายเดือน: งานใช้ CRSP ผ่าน WRDS ถ้าไม่มีต้องหาแหล่งอื่น
- **คำถามตอนทดสอบ:**
  - งานลงวันที่ข้อมูลตามวันสิ้นไตรมาส (rdate) และไม่ได้เลื่อน 45 วัน (Appendix A.2 ตามการ์ด) ถ้าเลื่อนตามวันยื่นจริง ส่วนที่ทำนายได้ยังเหลือไหม หรือเกิดไปแล้วระหว่างไตรมาส
  - Generalized Procrustes ในสเปกหลักใช้ข้อมูลทุกไตรมาสรวมอนาคต ถ้าใช้แบบ naive chained ที่ใช้แค่อดีต ω_k และ asset score เปลี่ยนไปแค่ไหน
  - ω_k เป็นสัดส่วน จึงขึ้นได้เพราะ PC อื่นลดลง ไม่ใช่เพราะเงินในแกนนี้เพิ่ม จะแยกสองกรณีนี้อย่างไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-donets-coholdings-geometries.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-044

**ผู้จัดการที่สไตล์เปลี่ยนกะทันหันขายโดยไม่มีข้อมูล: แรงขายที่ราคาฟื้นกลับ**

- **ที่มา:** [Institutional Co-Holdings Geometries](papers/cards/2026-donets-coholdings-geometries.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** manager loading บอกว่าผู้จัดการแต่ละรายวางเดิมพันในทิศไหน ผู้จัดการที่ loading กระโดดในไตรมาสเดียว เช่น เปลี่ยนผู้จัดการพอร์ต เปลี่ยน mandate หรือถูกควบรวม ต้องขายหุ้นที่ไม่เข้ากับสไตล์ใหม่ทั้งตะกร้า โดยไม่เกี่ยวกับข่าวของหุ้นแต่ละตัว ราคาหุ้นที่ถูกขายจึงถูกกดชั่วคราว และฟื้นเมื่อแรงขายหมด ต่างจากการขายเพราะรู้ข่าวร้าย ซึ่งราคาไม่ควรฟื้น ไอเดียนี้ดูการย้ายของผู้จัดการ จึงต่างจาก [I-005](#i-005) ที่ดูการย้ายกลุ่มของหุ้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ถูกขายโดยผู้จัดการที่ loading กระโดดมาก (ถ่วงด้วยมูลค่าที่ขายต่อมูลค่าตลาด) มีผลตอบแทนต่ำในไตรมาสที่ถูกขาย และสูงกว่าปกติในหนึ่งถึงสองไตรมาสถัดไป
  2. หุ้นที่ถูกขายในปริมาณเท่ากันโดยผู้จัดการที่ loading นิ่ง ไม่ฟื้นแบบเดียวกัน คำอธิบายว่าสถาบันขายเพราะรู้ข่าวไม่ทำนายความต่างระหว่างสองกลุ่มผู้ขายนี้
- **ทดสอบเล็กสุด:** คำนวณ manager loading ด้วย PCA และ Procrustes แบบ naive chained (ใช้แค่อดีต) วัดการกระโดดเป็นระยะระหว่าง loading ไตรมาส q กับ q−1 ของผู้จัดการแต่ละราย แบ่งเป็นกลุ่มกระโดด (บนสุด 10%) กับกลุ่มนิ่ง สร้างสองตัวแปรต่อหุ้น คือมูลค่าที่กลุ่มกระโดดขายต่อมูลค่าตลาด และมูลค่าที่กลุ่มนิ่งขาย เลื่อนวันใช้ข้อมูลไปหลังวันยื่นจริง sort หุ้นเป็นห้ากลุ่มตามแต่ละตัวแปร ดูผลตอบแทนไตรมาส q (ระหว่างขาย) และไตรมาส q+1 กับ q+2 baseline คือการ sort ด้วยการขายรวมของสถาบัน
- **ข้อมูลที่ต้องใช้:** 13F รายไตรมาส (งานใช้ LSEG S34 ผ่าน WRDS ที่ต้องซื้อ ทางเลือกคือ 13F จาก SEC EDGAR ที่ผู้ใช้ต้องดึง) ราคารายเดือนต้องหาแหล่ง (งานใช้ CRSP)
- **คำถามตอนทดสอบ:**
  - ราคาที่ถูกกดอาจฟื้นไปแล้วก่อนวันยื่น 13F ส่วนที่เหลือหลังวันยื่นมีพอให้เทรดไหม
  - การ์ดบอกว่าความสัมพันธ์ของ loading ระหว่างไตรมาสวัดบน manager loading ผู้จัดการรายเล็กที่ถือหุ้นไม่กี่ตัวอาจมี loading แกว่งเพราะ noise จะกันด้วยเกณฑ์ขนาดแบบไหน
  - การกระโดดของ loading อาจมาจากการที่แกนทั้งระบบหมุน ไม่ใช่ผู้จัดการเปลี่ยน การจัดแกนแบบใช้แค่อดีตแยกสองอย่างนี้ได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-donets-coholdings-geometries.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่างจาก [I-005](#i-005) ตรงที่ดูผู้จัดการที่ย้ายสไตล์ ไม่ใช่หุ้นที่ย้ายกลุ่ม
- **บทเรียนและไอเดียลูก:** –

### I-045

**ความเห็นต่างของผู้จัดการเป็นตัวจับเวลาให้ cross-stock reversal**

- **ที่มา:** [Institutional Co-Holdings Geometries](papers/cards/2026-donets-coholdings-geometries.md), [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), ต่อยอดจาก [I-001](#i-001)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q2, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Donets วัดความเห็นต่างของผู้จัดการในแต่ละ PC ด้วย LODV และอธิบายด้วยตัวแปรมหภาค แต่ไม่ได้เชื่อมกับราคา Anton และ Polk พบว่าหุ้นที่กองทุนถือร่วมเคลื่อนไหวร่วมกันเกินพื้นฐาน และ cross-stock reversal ทำกำไรได้ เมื่อความเห็นต่างต่ำ ผู้จัดการส่วนใหญ่ถือตะกร้าคล้ายกัน flow เข้าออกจึงดันหุ้นในตะกร้าไปพร้อมกันแรงกว่าปกติ และส่วนที่ถูกดันต้องกลับ เมื่อความเห็นต่างสูง ผู้จัดการบางรายซื้อขณะที่บางรายขาย flow หักล้างกันเอง การเคลื่อนร่วมจาก flow จึงน้อยลง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. กำไรของ cross-stock reversal แบบ Anton และ Polk ในไตรมาสถัดไปสูงกว่าเมื่อ LODV ของ PC หลักต่ำ หลังคุม VIX และตัวแปรมหภาคที่ใช้อธิบาย LODV
  2. correlation ของ residual ระหว่างหุ้นที่ถูกถือร่วมสูงขึ้นในไตรมาสที่ LODV ต่ำ คำอธิบายด้วยความผันผวนของตลาดอย่างเดียวไม่ทำนายข้อนี้ เพราะคุม VIX ไว้แล้ว
- **ทดสอบเล็กสุด:** สร้างอนุกรม LODV รายไตรมาสตามนิยามในงาน (ส่วนเหลือของ log ส่วนเบี่ยงเบนมาตรฐานของ loading หลังหัก activeness เฉลี่ย) แล้วหาส่วนเหลือหลังถดถอยบน VIX และตัวแปรมหภาค สร้างผลตอบแทนรายเดือนของ cross-stock reversal แบบง่าย (ซื้อหุ้นที่ลงพร้อมกลุ่มที่ถูกถือร่วม ขายหุ้นที่ขึ้นพร้อมกลุ่ม) ใช้ 13F หลังวันยื่นจริง แล้วถดถอยผลตอบแทนเฉลี่ยรายไตรมาสของกลยุทธ์บนส่วนเหลือของ LODV ไตรมาสก่อนหน้า baseline คือการแบ่งช่วงตาม VIX อย่างเดียว
- **ข้อมูลที่ต้องใช้:** 13F (S34 ผ่าน WRDS ต้องซื้อตามการ์ดของ Donets หรือดึงจาก SEC EDGAR เองซึ่งผู้ใช้ต้องดึง) ตัวแปรมหภาคจาก FRED (ฟรีตามการ์ด) การถือของกองทุนรวมเชิงรุกสำหรับเส้นเชื่อมแบบ Anton และ Polk ยังต้องหาแหล่ง ผลตอบแทนรายเดือนยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - อนุกรมรายไตรมาส 45 ปีมีราว 180 จุด และถ้าใช้ 13F ที่ดึงเองอาจเหลือน้อยกว่านั้น จำนวนจุดพอให้เห็นความสัมพันธ์ไหม
  - Anton และ Polk ใช้กองทุนรวมเชิงรุก แต่ Donets ใช้ 13F ระดับบริษัทจัดการ ความเห็นต่างที่วัดจาก 13F สะท้อนพฤติกรรมของกองทุนรวมเชิงรุกได้ไหม
  - การ์ดของ Anton บอกว่าดัชนี hedge fund long-short มี loading ติดลบกับกลยุทธ์นี้ ช่วงที่ hedge fund ขาดทุนตรงกับช่วงที่ LODV ต่ำไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-donets-coholdings-geometries.md และ 2014-anton-connected-stocks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-001](#i-001) โดยเพิ่มตัวจับเวลาจากความเห็นต่างของผู้จัดการ
- **บทเรียนและไอเดียลูก:** –

### I-046

**ความเร็วเชิงมุมของความต้องการของสถาบัน: ต่อเส้นการหมุนไปอีกไตรมาส**

- **ที่มา:** [Institutional Co-Holdings Geometries](papers/cards/2026-donets-coholdings-geometries.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** เมทริกซ์การหมุนที่ Procrustes คำนวณถูกใช้เพื่อจัดแกนเท่านั้น แต่มันบอกด้วยว่าปริภูมิความต้องการของสถาบันหมุนไปทางไหนในแต่ละไตรมาส (เฉลี่ยราว 19.5° ต่อไตรมาส) ถ้าการหมุนมีแรงเฉื่อย เช่น สถาบันย้ายจาก value ไป growth ทีละน้อย เพราะการประเมินผลผู้จัดการและการไหลของเงินเกิดเป็นรอบ ทิศการหมุนไตรมาสหน้าคาดได้จากไตรมาสที่ผ่านมา หุ้นที่การหมุนต่อไปจะพาไปทางน้ำหนักเชิงรุกบวกจะถูกซื้อเพิ่มในไตรมาสหน้า ผู้รู้ช้าคือนักลงทุนที่ดูแค่การถือรายไตรมาสโดยไม่ดูทิศการหมุน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การหมุนระหว่างไตรมาสมี autocorrelation เป็นบวก คือทิศการหมุนของไตรมาส q ทำนายทิศของไตรมาส q+1
  2. หุ้นที่ asset score จากการต่อเส้นการหมุนบอกว่าจะถูกถือเพิ่ม มีการถือของสถาบันเพิ่มจริงในไตรมาสถัดไป และมีผลตอบแทนเกินในไตรมาสนั้น price momentum ของหุ้นรายตัวไม่ทำนายข้อนี้ เพราะสัญญาณมาจากการเปลี่ยนทิศของทั้งระบบ ไม่ใช่ราคาของหุ้นตัวนั้น
- **ทดสอบเล็กสุด:** ขั้นแรกตรวจแรงเฉื่อยอย่างเดียว: จาก PCA รายไตรมาส (K = 10) คำนวณการหมุนระหว่างไตรมาสติดกันด้วย Procrustes สองไตรมาส แปลงเป็น log ของเมทริกซ์การหมุนหรือ principal angles แล้ววัด autocorrelation ข้ามไตรมาส เทียบกับค่าที่ได้เมื่อสลับลำดับไตรมาสแบบสุ่ม ถ้าเห็นแรงเฉื่อย ขั้นสองต่อเส้นการหมุนไปหนึ่งไตรมาส คำนวณ asset score ที่คาด sort เป็นห้ากลุ่ม ดูการเปลี่ยนแปลงการถือของสถาบันและผลตอบแทนรายเดือนในไตรมาสถัดไป หลังเลื่อนวันใช้ข้อมูล 45 วัน baseline คือ asset score ของไตรมาสปัจจุบันโดยไม่ต่อเส้น
- **ข้อมูลที่ต้องใช้:** 13F รายไตรมาส (S34 ผ่าน WRDS ต้องซื้อตามการ์ด หรือดึงจาก SEC EDGAR เองซึ่งผู้ใช้ต้องดึง) ราคาและจำนวนหุ้น (งานใช้ CRSP ถ้าไม่มีต้องหาแหล่ง)
- **คำถามตอนทดสอบ:**
  - มุมเฉลี่ย 19.5° ต่อไตรมาสวัดด้วยระยะ chordal ซึ่งไม่ขึ้นกับฐาน แต่การต่อเส้นต้องใช้ฐานที่จัดแล้ว การหมุนที่เห็นมาจากการเปลี่ยนจริง หรือจาก noise ของการประมาณ PCA แต่ละไตรมาส
  - งานวัดความคงตัวบน manager loading เท่านั้น ไม่ได้วัดบน asset score (ตามการ์ด) asset score นิ่งพอให้ต่อเส้นไหม
  - ข้อมูลในงานลงวันที่ตาม rdate ไม่ได้เลื่อน 45 วัน ถ้าเลื่อนแล้ว ไตรมาสที่ต่อเส้นไปถึงเหลือเวลาให้เทรดเท่าไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-donets-coholdings-geometries.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-047

**LAP หลัง cutoff เป็นมาตรวัดว่าบริษัทถูกพูดถึงมากแค่ไหน: หุ้นที่ถูกลืมปรับตามข่าวช้า**

- **ที่มา:** [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, กลับทิศ
- **คำถาม:** Q4, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ผู้เขียนออกแบบ placebo หลัง cutoff ไว้ตรวจว่า LAP เป็นตัวแทนของ entity salience หรือ attention ด้วยหรือไม่ ไอเดียนี้กลับมุม: แทนที่จะมองส่วนนี้เป็นสิ่งรบกวน ใช้มันวัดว่าบริษัทมีที่ทางในข้อความบนอินเทอร์เน็ตมากแค่ไหน เมื่อถามถึงวันหลัง cutoff ซึ่งโมเดลไม่เคยเห็นข้อมูล บริษัทที่โมเดลยังตอบ up หรือ down อยู่บ้างคือบริษัทที่โมเดลรู้สึกว่ารู้จัก ส่วนบริษัทที่โมเดลตอบ unknown เกือบเสมอคือบริษัทที่แทบไม่มีใครเขียนถึง นักลงทุนที่สนใจจำกัดจึงรับข่าวของบริษัทนี้ช้า ราคาค่อยๆ ไหลตามข่าวหลังประกาศงบ และผู้ปิดช่องว่างคือนักลงทุนที่อ่านงบเองซึ่งมาถึงทีหลัง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ LAP เฉลี่ยในช่วงหลัง cutoff ต่ำ มี post-earnings drift แรงกว่า และตามผลตอบแทนของหุ้นที่เชื่อมกันช้ากว่าหุ้นที่ LAP สูง
  2. ผลยังอยู่หลังคุมขนาด จำนวนนักวิเคราะห์ และจำนวนข่าว ถ้า LAP เป็นแค่ตัวแทนของขนาด ผลต้องหายเมื่อคุมขนาด
  3. ในหุ้นขนาดและ turnover ใกล้กัน LAP ต่ำสัมพันธ์กับการปรับราคาที่ช้ากว่าหลังวันที่มีผลตอบแทนผิดปกติ คำอธิบายด้วยสภาพคล่องอย่างเดียวไม่ทำนายข้อนี้เมื่อคุม turnover แล้ว
- **ทดสอบเล็กสุด:** ใช้โมเดลเปิดที่ให้ logprobs และรู้ cutoff (เช่น Llama-3.3-70B ตามงาน) ถามคำถาม date-only recall ของงานสำหรับหลายวันหลัง cutoff ต่อบริษัท แล้วเฉลี่ย LAP เป็นค่าต่อบริษัท double sort หุ้นเป็นห้ากลุ่มตาม LAP ภายในกลุ่มขนาด ทำ event study ของ post-earnings drift: ผลตอบแทนผิดปกติสะสมวัน +2 ถึง +60 หลังประกาศงบ แยกตาม earnings surprise baseline คือการ sort ด้วยจำนวนข่าวหรือจำนวนนักวิเคราะห์
- **ข้อมูลที่ต้องใช้:** Llama-3.3-70B เป็นโมเดลเปิดตามการ์ด (ต้องมีเครื่องที่รันได้) ผลตอบแทนรายวันและงบ: งานใช้ CRSP และ Compustat ที่ต้องซื้อ ถ้าไม่มีต้องหาแหล่งอื่น วันประกาศงบและ earnings surprise ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ส่วนบรรยายของการ์ดไม่ได้บอกว่า placebo หลัง cutoff เหลือ LAP มากแค่ไหน (Appendix C, Step 5) ถ้า LAP หลัง cutoff ใกล้ศูนย์เกือบทุกบริษัท ความต่างระหว่างบริษัทยังพอใช้เรียงอันดับไหม
  - LAP อ่านจากความน่าจะเป็นของ token แรก ค่าเปลี่ยนตามการสะกดชื่อบริษัทหรือ ticker ไหม ควรถามหลายแบบแล้วเฉลี่ยหรือไม่
  - ถ้าใช้โมเดลที่ cutoff ต่างกัน LAP ของบริษัทชุดเดียวกันเรียงอันดับเหมือนกันไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-gao-llm-lookahead-bias.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-048

**เหตุการณ์ที่อินเทอร์เน็ตจำได้: การขึ้นลงแรงที่ถูกเขียนถึงมากกลับตัวมากกว่า**

- **ที่มา:** [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** LAP และ U − D ที่วัดก่อน cutoff บอกว่าเหตุการณ์ของบริษัทในวันนั้นถูกเขียนถึงซ้ำมากพอให้โมเดลจำได้หรือไม่ เช่น Kodak ที่ขึ้นราว 318% และโมเดลให้ P(up) ≈ 0.9999 การเคลื่อนไหวที่ถูกเขียนถึงมากคือการเคลื่อนไหวที่ดึงความสนใจของรายย่อยจำนวนมาก ราคาที่ถูกดันด้วยความสนใจมีโอกาสเกินพื้นฐาน แล้วกลับตัวในหลายเดือนถัดมา ส่วนการเคลื่อนไหวแรงเท่ากันที่โมเดลจำไม่ได้คือการเคลื่อนไหวเงียบ ซึ่งมีโอกาสเป็นข้อมูลพื้นฐานมากกว่า สัญญาณนี้มีได้หลังโมเดลรุ่นใหม่ที่ cutoff ครอบวันนั้นออกมา จึงเป็นสัญญาณระยะหลายเดือนถึงหลายปี
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในเหตุการณ์ผลตอบแทนวันเดียวขนาดเท่ากัน กลุ่มที่ LAP สูงกลับตัวมากกว่ากลุ่มที่ LAP ต่ำ ในช่วง 3 ถึง 24 เดือนหลังเหตุการณ์
  2. ความต่างนี้อยู่หลังคุมขนาดการเคลื่อนไหว ขนาดบริษัท และ volume ในวันนั้น short-term reversal ทั่วไปไม่แยกตามความจำของโมเดล จึงไม่ทำนายความต่างนี้
  3. ยังเห็นผลส่วนหนึ่งเมื่อเริ่มนับจากวันออกโมเดลรุ่นที่ cutoff ครอบเหตุการณ์ แทนการนับจากวันเหตุการณ์
- **ทดสอบเล็กสุด:** เลือกเหตุการณ์ผลตอบแทนวันเดียวเกิน ±10% ในช่วงก่อน cutoff ของโมเดลเปิด (เช่น 2015–2022 สำหรับ Llama-3.3-70B) ถาม date-only recall ตามงาน ได้ LAP ต่อเหตุการณ์ จับคู่เหตุการณ์ LAP สูงกับ LAP ต่ำที่ขนาดการเคลื่อนไหว ทิศ ขนาดบริษัท และปีใกล้กัน แล้วเทียบผลตอบแทนผิดปกติสะสมรายเดือน 1 ถึง 24 เดือนหลังเหตุการณ์ baseline คือการจับคู่แบบสุ่มโดยไม่ดู LAP
- **ข้อมูลที่ต้องใช้:** Llama-3.3-70B เป็นโมเดลเปิดตามการ์ด ผลตอบแทนรายวันและรายเดือน (งานใช้ CRSP ที่ต้องซื้อ หรือต้องหาแหล่งอื่น Yahoo และ stooq เข้าจาก environment นี้ไม่ได้ ผู้ใช้ต้องดึง)
- **คำถามตอนทดสอบ:**
  - Proposition 1 ของผู้เขียนว่าด้วยความจำที่รั่วเข้าคำทำนาย ไม่ได้บอกว่า LAP สูงแปลว่าคนในตลาดสนใจมาก LAP สัมพันธ์กับตัววัดความสนใจอื่น เช่น จำนวนข่าว จริงไหม
  - ในการเทรดจริงสัญญาณมีได้หลังโมเดลรุ่นใหม่ออก ช่องว่างระหว่างเหตุการณ์กับวันออกโมเดลยาวเท่าไร และการกลับตัวเกิดก่อนหรือหลังช่วงนั้น
  - บริษัทที่ถูกจำได้มากอาจเป็นบริษัทที่ล้มละลายหรือมีข่าวฉาวต่อเนื่อง ตัวอย่างต้องรวมหุ้นที่ถูกถอดออกจากตลาดด้วย ผลยังเหมือนเดิมไหมเมื่อรวมแล้ว
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-gao-llm-lookahead-bias.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-049

**LAP ระดับคู่: ตรวจว่า LLM ที่จำแนกเส้นเชื่อมจำอนาคตของคู่ได้หรือไม่**

- **ที่มา:** [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md), [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), ต่อยอดจาก [I-006](#i-006)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q4, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** งานของ Gao, Jiang และ Yan วัดความจำราย บริษัท-วัน และไม่มีการทดสอบกับ embedding หรือความสัมพันธ์ระหว่างบริษัท ส่วนงานของ Huang ให้ LLM อ่านข้อความของสองบริษัทแล้วจำแนกเส้นเชื่อม และพบว่าการตัดเส้นที่เป็นคู่แข่งเพิ่ม Sharpe ถ้า LLM จำได้ว่าคู่ไหนแยกทางหรือเคลื่อนร่วมกันในปีต่อมา เพราะบทความย้อนหลังเขียนถึงคู่นั้น การจำแนกจะมีผลในอนาคตรั่วเข้ามา ไอเดียนี้ขยายคำถาม date-only recall จากระดับบริษัท-วันไปเป็นระดับคู่-ปี แล้วใช้ detection regression แบบเดียวกันกับผลการจำแนกเส้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. LAP ระดับคู่ (จากคำถามที่มีแค่ชื่อสองบริษัทกับปี ว่าราคาสองตัวไปทางเดียวกันหรือสวนกัน) สูงในคู่ที่มีชื่อเสียง และต่ำในคู่ทั่วไป
  2. ถ้าความจำรั่ว ส่วนที่การกรองด้วย LLM เพิ่ม Sharpe ให้ Huang จะกระจุกในเส้นที่ LAP ระดับคู่สูง และหายไปในช่วงหลัง cutoff ถ้าการจำแนกมาจากการให้เหตุผลกับข้อความ ผลต้องใกล้กันทุกระดับ LAP และยังอยู่หลัง cutoff
- **ทดสอบเล็กสุด:** ใช้โมเดลเปิดที่ให้ logprobs และรู้ cutoff ถามคำถามแบบ date-only recall ระดับคู่ เช่น 'In {year}, did the stock prices of {A} ({tickerA}) and {B} ({tickerB}) move in the same direction or the opposite direction? If you do not recall, answer unknown.' อ่าน P_same, P_opposite และ P_unknown ได้ LAP = P_same + P_opposite จำแนกเส้นแบบ Huang ด้วยโมเดลเดียวกัน แล้วถดถอยผลลัพธ์จริงของคู่ (correlation ของ residual ในปีถัดไป) บนผลการจำแนก, LAP และ LAP × ผลการจำแนก ตามโครงของ detection regression แยกช่วงก่อนและหลัง cutoff baseline คือคู่ที่สุ่มจากจักรวาลเดียวกัน
- **ข้อมูลที่ต้องใช้:** โมเดลเปิดที่ให้ logprobs เช่น Llama-3.3-70B (ตามการ์ดของ Gao) 10-K ของบริษัทในคู่จาก SEC EDGAR (ผู้ใช้ต้องดึงเพราะ environment นี้เข้าไม่ได้) ผลตอบแทนรายวันสำหรับ correlation ยังต้องหาแหล่ง prompt และเกณฑ์จำแนกของ Huang ต้องอ่านจากต้นฉบับ
- **คำถามตอนทดสอบ:**
  - Proposition 1 ของ Gao และคณะพิสูจน์ภายใต้เงื่อนไข A1–A5 สำหรับผลลัพธ์ราย บริษัท-วัน เงื่อนไขเหล่านี้ยังใช้ได้กับผลลัพธ์ระดับคู่-ปีไหม
  - ผู้เขียนแนะนำให้ป้ายคำตอบแต่ละป้ายเป็น token เดียวในตัวตัดคำ คำว่า same และ opposite เป็น token เดียวในโมเดลที่ใช้ไหม ถ้าไม่ใช่จะใช้คำอะไรแทน
  - จำนวนเส้นในเครือข่ายแบบ Huang ช่วงหลัง cutoff มีพอให้ทำ placebo ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-gao-llm-lookahead-bias.md และ 2026-huang-llm-semantic-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่อยอดจาก [I-006](#i-006) โดยขยายการทดสอบจากระดับบริษัท-วันเป็นระดับคู่-ปี
- **บทเรียนและไอเดียลูก:** –

### I-050

**วันออกโมเดลรุ่นใหม่คือวันปรับดัชนีของความรู้: บริษัทที่เปลี่ยนธุรกิจหลัง cutoff**

- **ที่มา:** [Detecting Lookahead Bias in LLM Forecasts](papers/cards/2026-gao-llm-lookahead-bias.md)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q4, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** นักลงทุนจำนวนหนึ่งใช้ LLM คัดหุ้นตามธีม เช่น ถามหาหุ้นที่ได้ประโยชน์จาก AI แต่โมเดลรู้เฉพาะสิ่งที่เกิดก่อน cutoff บริษัทที่เปลี่ยนธุรกิจหลัง cutoff จึงไม่อยู่ในคำตอบ แม้ธุรกิจจริงจะเข้าธีมแล้ว เมื่อโมเดลรุ่นใหม่ที่ cutoff ครอบการเปลี่ยนแปลงออกมา บริษัทนั้นเริ่มอยู่ในคำตอบพร้อมกันสำหรับผู้ใช้ทุกคน คล้ายการเพิ่มหุ้นเข้าดัชนี กลไกเดียวกับการปรับดัชนี แต่ดัชนีคือความรู้ของโมเดล ผู้รู้ช้าคือผู้ใช้ LLM ที่ไม่ค้นเว็บ ผู้ได้ประโยชน์คือนักลงทุนที่อ่านงบเองก่อนวันออกโมเดล
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันออกโมเดลรุ่นใหญ่ บริษัทที่เปลี่ยนธุรกิจในช่วงระหว่าง cutoff เก่ากับ cutoff ใหม่ มีความสนใจจากรายย่อย (เช่น ปริมาณการค้นหา) และผลตอบแทนผิดปกติสูงกว่าบริษัทที่เปลี่ยนแบบเดียวกันแต่โมเดลรุ่นใหม่ยังไม่ครอบ
  2. ผลกระจุกรอบวันออกโมเดล ไม่ใช่รอบวันประกาศงบหรือวันที่บริษัทเปลี่ยนธุรกิจ คำอธิบายด้านพื้นฐานไม่ทำนายว่าราคาจะตอบสนองต่อวันออกโมเดลภาษา
  3. ขนาดของผลเพิ่มตามสัดส่วนนักลงทุนรายย่อยในหุ้นนั้น และเพิ่มในรุ่นหลังๆ ที่การใช้ LLM แพร่หลายกว่า
- **ทดสอบเล็กสุด:** ตั้งรายชื่อวันออกโมเดลหลักที่รู้ cutoff ก่อนดูผล สำหรับแต่ละรุ่น ถามโมเดลรุ่นเก่าและรุ่นใหม่ด้วยคำถามเดียวกันว่าบริษัท X ทำธุรกิจอะไร วัดระยะ embedding ระหว่างคำตอบกับ Item 1 ของ 10-K ล่าสุด บริษัทที่คำตอบของรุ่นใหม่ใกล้ 10-K มากขึ้นกว่ารุ่นเก่ามากคือกลุ่มที่ความรู้ถูกปรับ ทำ event study ผลตอบแทนผิดปกติรายวันจากวัน −5 ถึง +20 รอบวันออกโมเดล เทียบกับบริษัทที่ระยะไม่เปลี่ยน baseline คือวันสุ่มที่ไม่ใช่วันออกโมเดล
- **ข้อมูลที่ต้องใช้:** โมเดลอย่างน้อยสองรุ่นที่ cutoff ต่างกันและยังเรียกใช้ได้ (การ์ดบอกว่าผู้เขียนเลือกโมเดลเปิดเพราะ API ปิดอาจเปลี่ยนหรือเลิกให้บริการรุ่นเดิม) Item 1 ของ 10-K จาก SEC EDGAR (ผู้ใช้ต้องดึง) ผลตอบแทนรายวันยังต้องหาแหล่ง ข้อมูลความสนใจของรายย่อยยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - นักลงทุนใช้โมเดลรุ่นที่เพิ่งออกทันทีไหม หรือใช้ผ่านเครื่องมือที่ค้นเว็บได้ ซึ่งทำให้ cutoff ไม่มีผล ถ้าเครื่องมือส่วนใหญ่ค้นเว็บได้ กลไกนี้ยังเหลือแค่ไหน
  - วันออกโมเดลมีไม่กี่วันและอาจตรงกับข่าวตลาดอื่น จำนวน event พอแยกผลได้ไหม
  - รุ่นเก่าที่เลิกให้บริการแล้วยังถามย้อนหลังได้ไหม ถ้าไม่ได้ จะใช้เฉพาะโมเดลเปิดที่เก็บไว้ได้ ซึ่งอาจไม่ใช่รุ่นที่นักลงทุนใช้จริง
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-gao-llm-lookahead-bias.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-051

**คู่แข่งเอกชนที่ตลาดหุ้นมองไม่เห็น: แรงกดดันที่ราคารับรู้ช้า**

- **ที่มา:** [Using Representation Learning and Website Text to Identify Competitor Networks](papers/cards/2026-hoberg-website-competitor-networks.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** WTNIC วางบริษัทเอกชนราว 800,000 แห่งไว้ในปริภูมิเดียวกับบริษัทจดทะเบียน ความเคลื่อนไหวของบริษัทเอกชน เช่น การระดมทุนรอบใหญ่ การเปิดตัวสินค้า หรือการขยายเว็บไซต์ ไม่มีราคาให้ตลาดเห็น นักวิเคราะห์ที่ดูบริษัทจดทะเบียนจึงไม่เห็นว่าคู่แข่งที่ใกล้ที่สุดกำลังโต แรงกดดันด้านการแข่งขันสะท้อนในราคาของบริษัทจดทะเบียนเมื่องบออกมาเท่านั้น กลไกคือ limited attention แบบเดียวกับ customer momentum ของ Cohen และ Frazzini แต่ข้อมูลใหม่คือคู่แข่งที่ไม่มีราคา
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทจดทะเบียนที่คู่แข่งเอกชนใกล้ที่สุดใน WTNIC โตเร็ว (วัดจากการระดมทุนหรือการขยายเว็บไซต์ในปีที่ผ่านมา) มี earnings surprise ติดลบมากกว่า และผลตอบแทนต่ำกว่าในหลายเดือนถัดไป
  2. ผลแรงกว่าในบริษัทที่นักวิเคราะห์ตามน้อย industry momentum ไม่ทำนายข้อนี้ เพราะการเติบโตของบริษัทเอกชนไม่อยู่ในราคาของอุตสาหกรรม
  3. เมื่อคู่แข่งเอกชน IPO และเริ่มมีราคา ผลกระทบต่อบริษัทจดทะเบียนที่ใกล้ที่สุดเกิดเร็วขึ้น
- **ทดสอบเล็กสุด:** ใช้เครือข่ายเอกชน-จดทะเบียนของ WTNIC ปีละครั้ง ถ้าผู้เขียนเปิดให้ดาวน์โหลดแล้ว หรือสร้างเองแบบเล็กด้วย Doc2Vec บนข้อความเว็บจาก Wayback Machine สำหรับคู่แข่งเอกชนแต่ละราย วัดการขยายเว็บไซต์เป็นการเปลี่ยนแปลงจำนวนหน้าเกี่ยวกับสินค้าระหว่าง snapshot ปีนี้กับปีก่อน รวมเป็นคะแนนต่อบริษัทจดทะเบียนโดยถ่วงด้วยความคล้าย sort เป็นห้ากลุ่ม ดูผลตอบแทนรายเดือน 12 เดือนถัดไปและ earnings surprise ในสี่ไตรมาสถัดไป baseline คือคะแนนแบบเดียวกันที่สร้างจากคู่แข่งจดทะเบียนแทนคู่แข่งเอกชน
- **ข้อมูลที่ต้องใช้:** ข้อความเว็บจาก Internet Archive Wayback Machine (ฟรีตามการ์ด ยังไม่ได้ตรวจว่าเข้าจาก environment นี้ได้หรือไม่) ฐานข้อมูล WTNIC (ผู้เขียนสัญญาว่าจะเปิดให้ดาวน์โหลดฟรีภายใต้ license ยังไม่ได้ตรวจว่าเปิดแล้ว) รายชื่อและ URL ของบริษัทเอกชนจาก Orbis และ CapitalIQ (ต้องซื้อตามการ์ด) ข้อมูลการระดมทุนของบริษัทเอกชนยังต้องหาแหล่ง ผลตอบแทนและ earnings surprise ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - การทดสอบคุณภาพเครือข่ายในงานใช้ปี 2016 ปีเดียว (ตามการ์ด) เครือข่ายเอกชน-จดทะเบียนของปีอื่นแม่นเท่ากันไหม
  - การขยายเว็บไซต์อาจสะท้อนงานการตลาด ไม่ใช่การเติบโตจริง ตัววัดนี้สัมพันธ์กับการระดมทุนหรือการจ้างงานของบริษัทเอกชนไหม
  - ถ้าไม่มีรายชื่อ URL ของบริษัทเอกชนจาก Orbis หรือ CapitalIQ จะได้รายชื่อด้วยวิธีอื่นไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-hoberg-website-competitor-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-052

**เว็บไซต์เปลี่ยนก่อน 10-K: ราคาตามเพื่อนบ้านใหม่ไม่ทัน**

- **ที่มา:** [Using Representation Learning and Website Text to Identify Competitor Networks](papers/cards/2026-hoberg-website-competitor-networks.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** 10-K ออกปีละครั้งและเขียนอย่างระมัดระวัง แต่เว็บไซต์เปลี่ยนเมื่อบริษัทเริ่มขายสินค้าใหม่ และ Wayback Machine เก็บ snapshot ได้หลายครั้งต่อปี บริษัทที่เพื่อนบ้านตามเว็บย้ายไปอยู่กับกลุ่มใหม่ ขณะที่เพื่อนบ้านตาม 10-K ยังอยู่ที่กลุ่มเดิม คือบริษัทที่กำลังเปลี่ยนธุรกิจ นักวิเคราะห์และกองทุนที่จัดหุ้นตามกลุ่มเดิมยังตีราคาตามเพื่อนเก่า ข่าวของเพื่อนบ้านใหม่จึงไปถึงราคาช้า จนกว่า 10-K ฉบับถัดไปหรือการจัดกลุ่มใหม่จะตามทัน ไอเดียนี้ดูช่วงเวลาที่สองแหล่งไม่ตรงกัน จึงต่างจาก [I-002](#i-002) ที่ใช้ความไม่ตรงกันเลือกคู่ไปเทรด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในบริษัทที่เปลี่ยนธุรกิจ การเปลี่ยนเพื่อนบ้านตามเว็บนำการเปลี่ยนเพื่อนบ้านตาม 10-K ไปหนึ่งถึงสองปี
  2. ในช่วงที่สองแหล่งไม่ตรงกัน ผลตอบแทนเดือน t ของเพื่อนบ้านใหม่ตามเว็บทำนายผลตอบแทนเดือน t+1 ของบริษัท ขณะที่ correlation ในเดือนเดียวกันกับเพื่อนบ้านใหม่ค่อยๆ เพิ่ม ถ้าราคารู้การเปลี่ยนแล้ว lead-lag ต้องเป็นศูนย์ ข้อนี้จึงแยกจากคำอธิบายว่าตลาดรู้แล้ว
  3. เมื่อ 10-K ตามทัน lead-lag จากเพื่อนบ้านใหม่หายไป
- **ทดสอบเล็กสุด:** สร้าง embedding ของเว็บด้วย Doc2Vec จาก snapshot ทุกหกเดือน และ embedding ของ 10-K รายปี (หรือใช้ TNIC ถ้าหาได้) นิยามบริษัทที่กำลังเปลี่ยนเป็นบริษัทที่เพื่อนบ้าน 10 ตัวตามเว็บซ้อนกับชุดเดิมน้อยกว่าครึ่ง ขณะที่ชุดตาม 10-K ยังซ้อนเกินครึ่ง (เกณฑ์ตั้งก่อนดูผล) ใช้เฉพาะข้อความที่มีอยู่ ณ วันนั้น ทำ Fama-MacBeth รายเดือนในกลุ่มนี้: ผลตอบแทนเดือน t+1 บนผลตอบแทนเดือน t ของเพื่อนบ้านใหม่ตามเว็บ และของเพื่อนบ้านตาม 10-K baseline คือบริษัทที่สองแหล่งตรงกัน
- **ข้อมูลที่ต้องใช้:** Wayback Machine (ฟรีตามการ์ด ยังไม่ได้ตรวจว่าเข้าจาก environment นี้ได้) 10-K จาก SEC EDGAR (ผู้ใช้ต้องดึงเพราะ environment นี้เข้าไม่ได้) TNIC หรือ ETNIC ของ Hoberg และ Phillips ยังต้องหาแหล่ง ผลตอบแทนรายเดือนยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - งานสร้างเครือข่ายรายปีจากข้อความเว็บสามปีก่อนหน้า (Section 7 ตามการ์ด) ถ้าใช้หน้าต่างสั้นลงเหลือหกเดือน ความถี่ของ snapshot ใน Wayback Machine พอไหมสำหรับบริษัทเล็ก
  - D2V+C500 ใช้คลัสเตอร์จาก 10-K เป็นครู embedding ที่จูนแล้วจะดึงบริษัทที่เปลี่ยนธุรกิจกลับไปหากลุ่มเดิมไหม โจทย์นี้ควรใช้ Doc2Vec แบบไม่จูนหรือเปล่า
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-hoberg-website-competitor-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) ต่างจาก [I-002](#i-002) ตรงที่ดูว่าแหล่งไหนเปลี่ยนก่อน ไม่ใช่เลือกคู่จากความไม่ตรงกัน
- **บทเรียนและไอเดียลูก:** –

### I-053

**ส่วนที่วิธีจูนโยนทิ้ง: หน้ารับสมัครงานและหน้านักลงทุนสัมพันธ์เป็นสัญญาณ**

- **ที่มา:** [Using Representation Learning and Website Text to Identify Competitor Networks](papers/cards/2026-hoberg-website-competitor-networks.md)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q4, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** D2V+C500 ทำงานได้เพราะลดน้ำหนักข้อความทั่วไป เช่น หน้ารับสมัครงาน ESG และนักลงทุนสัมพันธ์ แต่ส่วนที่ถูกโยนทิ้งอาจมีข้อมูลที่ราคายังไม่รู้ บริษัทที่เพิ่มตำแหน่งงานบนเว็บเร็วกว่าคู่แข่งกำลังขยายการผลิตหรือการขายก่อนที่รายได้จะขึ้นในงบ นักลงทุนที่ไม่ได้ติดตามเว็บรู้เมื่องบออก และผู้ปิดช่องว่างคือคนที่อ่านเว็บอย่างเป็นระบบ ไอเดียนี้กลับทิศจากการใช้เนื้อหาเรื่องสินค้าหาคู่แข่ง ไปใช้ส่วนที่ถูกทิ้งวัดความเปลี่ยนแปลงของบริษัทเอง โดยใช้คู่แข่งใน WTNIC เป็นตัวเทียบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การเพิ่มขึ้นของเนื้อหาหน้ารับสมัครงานเทียบกับคู่แข่งใน WTNIC ทำนายการเติบโตของรายได้และ earnings surprise เป็นบวกในหนึ่งถึงสี่ไตรมาสถัดไป
  2. หุ้นที่เนื้อหาหน้ารับสมัครงานเพิ่มเร็วกว่าคู่แข่งมีผลตอบแทนเกิน และผลส่วนหนึ่งกระจุกรอบวันประกาศงบ price momentum ไม่ทำนายข้อนี้ เพราะ momentum ไม่ขึ้นกับการจ้างงานของบริษัท
  3. หน้านักลงทุนสัมพันธ์ที่หดลงหรือหายไป (เช่น ลบเอกสารนำเสนอ) เกิดก่อนข่าวร้ายบ่อยกว่าปกติ
- **ทดสอบเล็กสุด:** จาก snapshot ใน Wayback Machine ปีละสองครั้ง แยกหน้าของเว็บเป็นกลุ่มตาม URL และหัวข้อ (careers/jobs, investor, sustainability) นับจำนวนหน้าและจำนวนคำของแต่ละกลุ่ม คำนวณการเปลี่ยนแปลงจากครั้งก่อน และเทียบกับค่ากลางของคู่แข่งใน WTNIC (หรือใน industry ถ้ายังไม่มี WTNIC) sort เป็นห้ากลุ่มตามการเปลี่ยนแปลงของหน้ารับสมัครงาน ดูการเติบโตของรายได้สองไตรมาสถัดไปและผลตอบแทนผิดปกติรอบประกาศงบ baseline คือการ sort ด้วยการเปลี่ยนแปลงจำนวนหน้าทั้งเว็บ
- **ข้อมูลที่ต้องใช้:** Wayback Machine (ฟรีตามการ์ด ยังไม่ได้ตรวจว่าเข้าจาก environment นี้ได้) WTNIC (ผู้เขียนสัญญาว่าจะเปิดฟรี ยังไม่ได้ตรวจ) งบการเงินรายไตรมาสและวันประกาศงบยังต้องหาแหล่ง ผลตอบแทนรายวันยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - หน้ารับสมัครงานของบริษัทใหญ่มักอยู่บนระบบภายนอก ซึ่งอาจอยู่นอกสามชั้นจากหน้าแรกที่งานเก็บ ข้อมูลส่วนนี้จะหายไปไหม
  - Wayback Machine เก็บ snapshot ไม่สม่ำเสมอ การเปลี่ยนแปลงที่เห็นอาจมาจากความถี่ในการเก็บ ไม่ใช่จากเว็บ จะคุมอย่างไร
  - การ์ดบอกว่า filter head ของ RoBERTa แยกข้อความเรื่องสินค้าได้แม่น 99.94% วิธีเดียวกันแยกหน้ารับสมัครงานได้แม่นแค่ไหน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-hoberg-website-competitor-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-054

**ตะกร้า ETF ที่ไม่ตรงกับคู่แข่งตามเว็บ: แรงลากที่กลับใน 1–2 วัน**

- **ที่มา:** [Using Representation Learning and Website Text to Identify Competitor Networks](papers/cards/2026-hoberg-website-competitor-networks.md), [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** การ์ด 2017-da-etf-comovement.md รายงานว่า turnover ของ ETF ทำให้หุ้นในตะกร้าเดียวกันเคลื่อนไหวร่วมกันเกินพื้นฐาน และส่วนหนึ่งกลับตัวในหนึ่งถึงสองวัน ผู้ถูกบังคับคือ arbitrageur ที่ต้องซื้อขายหุ้นทั้งตะกร้าตามการซื้อขาย ETF แต่ตะกร้าไม่ได้ตรงกับธุรกิจเสมอ หุ้นที่คู่แข่งตามเว็บแทบไม่อยู่ในตะกร้า ETF ที่ถือมัน คือหุ้นที่ถูกลากด้วย flow ที่ไม่เกี่ยวกับธุรกิจตัวเอง ส่วนที่ถูกลากจึงควรกลับตัวแรงกว่า ผู้ปิดช่องว่างคือ market maker และนักเทรดระยะสั้นที่รับฝั่งตรงข้ามแล้วรอราคากลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ turnover ของ ETF สูง หุ้นที่คู่แข่งตามเว็บซ้อนกับสมาชิกตะกร้าน้อย เคลื่อนตาม ETF มากเกินคู่แข่งตามเว็บ และส่วนเกินกลับตัวในวัน t+1 ถึง t+2
  2. หุ้นที่คู่แข่งตามเว็บซ้อนกับตะกร้ามากก็เคลื่อนตาม ETF แต่กลับตัวน้อยกว่า ถ้าการเคลื่อนตาม ETF สะท้อนพื้นฐานทั้งหมด การกลับตัวต้องไม่ขึ้นกับการซ้อนทับ ข้อนี้จึงแยกสองคำอธิบายออกจากกัน
- **ทดสอบเล็กสุด:** ตั้งรายชื่อ sector ETF จำนวนหนึ่งก่อนดูผล ทุกวันคำนวณส่วนเกินของผลตอบแทนหุ้นเหนือค่าเฉลี่ยของคู่แข่งตามเว็บ 10 ตัว แล้วแยกส่วนที่อธิบายด้วยผลตอบแทน ETF วันเดียวกัน แบ่งหุ้นเป็นสามกลุ่มตามสัดส่วนคู่แข่งตามเว็บที่อยู่ในตะกร้า และแบ่งวันเป็นสองกลุ่มตาม turnover ของ ETF ดูผลตอบแทนวัน t+1 ถึง t+2 ของหุ้นที่ถูกลากขึ้นแรงที่สุดลบหุ้นที่ถูกลากลงแรงที่สุดในแต่ละกลุ่ม baseline คือการใช้คู่แข่งตาม SIC แทนคู่แข่งตามเว็บ
- **ข้อมูลที่ต้องใช้:** WTNIC (ผู้เขียนสัญญาว่าจะเปิดฟรีภายใต้ license ยังไม่ได้ตรวจ) หรือสร้างเองจาก Wayback Machine (ฟรีตามการ์ด) สมาชิกตะกร้าและ turnover รายวันของ ETF ยังต้องหาแหล่ง ผลตอบแทนรายวันยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - การกลับตัวในหนึ่งถึงสองวันที่การ์ด 2017-da-etf-comovement.md รายงาน ยังเห็นในช่วงหลังที่ ETF ใหญ่ขึ้นไหม
  - ส่วนที่กลับตัวในหนึ่งถึงสองวันใหญ่พอจ่ายค่าธรรมเนียมและ spread ของรายย่อยไหม (Q3) ถ้าไม่พอ ใช้เป็นตัวกรองเวลาเข้าเทรดของกลยุทธ์อื่นได้ไหม
  - WTNIC สร้างปีละครั้ง แต่สมาชิกตะกร้าเปลี่ยนตามการปรับดัชนี ช่วงเวลาที่ไม่ตรงกันนี้มีผลแค่ไหน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-hoberg-website-competitor-networks.md และ 2017-da-etf-comovement.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-055

**เส้นที่ LLM ตัดสินว่า unrelated คือความเสี่ยงร่วม: เทรดหุ้นต่างอุตสาหกรรมที่ไล่ตามหลังวันข่าวของความเสี่ยงนั้น**

- **ที่มา:** [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Huang มองเส้นที่ embedding ของ 10-K คล้ายกันแต่ธุรกิจไม่เกี่ยวกันว่าเป็นเส้นปลอม เพราะสองบริษัทเขียนถึงความเสี่ยงเรื่องเดียวกัน แต่เส้นเหล่านี้อาจบอกว่าสองบริษัทเปิดรับความเสี่ยงเดียวกันจริง เช่น การค้ากับจีน ราคาพลังงาน หรือกฎหมายข้อมูลส่วนบุคคล ซึ่งรหัสอุตสาหกรรมและ factor model มาตรฐานไม่ได้จับ ในวันที่ความเสี่ยงนั้นเกิดขึ้นจริง นักลงทุนที่คิดเป็นกลุ่มอุตสาหกรรมปรับราคาหุ้นในอุตสาหกรรมที่ผูกกับข่าวทันที แต่ปรับหุ้นต่างอุตสาหกรรมที่เขียนถึงความเสี่ยงเดียวกันช้ากว่า ช่องว่างนี้ปิดในไม่กี่วันเมื่อผลกระทบปรากฏในข่าวหรือคำชี้แจงของบริษัทเหล่านั้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่ embedding คล้ายแต่ LLM ให้ป้าย unrelated มี correlation ของผลตอบแทนรายวันต่ำในวันปกติ แต่สูงขึ้นชัดในวันที่มีข่าวของหัวข้อความเสี่ยงที่ทั้งสองบริษัทเขียนถึง ส่วนคู่ที่ได้ป้าย peer หรือ supply chain มี correlation ใกล้เดิมทั้งสองแบบวัน (คำอธิบายว่าเป็นคู่ธุรกิจแอบแฝงทำนายว่า correlation สูงทุกวัน ไม่ใช่เฉพาะวันข่าว)
  2. ในวันข่าวของหัวข้อ หุ้นที่ผลตอบแทนวันที่ 0 ห่างจากค่าเฉลี่ยของเพื่อนในเส้น unrelated มาก จะขยับตามเพื่อนไปทางเดียวกันในวันที่ 1–5 (คำอธิบายว่าเป็นเส้นปลอมล้วนทำนายว่าไม่มีการไล่ตาม)
  3. การไล่ตามแรงกว่าในหุ้นที่มีนักวิเคราะห์ติดตามน้อย
- **ทดสอบเล็กสุด:** ใช้ S&P 500 ช่วง 2011–2019 ตาม Huang สร้างเส้น top-5 จาก embedding ของ 10-K แล้วให้ LLM ให้ป้ายตาม prompt ของงาน (ปิดชื่อบริษัท temperature 0) เก็บเฉพาะเส้น unrelated แล้วให้ LLM อ่าน Item 1A ของทั้งสองบริษัทเพื่อระบุหัวข้อความเสี่ยงร่วมหนึ่งหัวข้อ เลือกสองหรือสามหัวข้อที่มีจำนวนเส้นมากพอ กำหนดรายการวันข่าวของแต่ละหัวข้อก่อนดูผล (เช่น วันประกาศมาตรการภาษีนำเข้า) แล้วทำสองอย่าง (ก) เทียบ correlation ของคู่ในวันข่าวกับวันปกติ เทียบกับคู่ peer และคู่สุ่มที่ขนาดและอุตสาหกรรมใกล้กัน (ข) event study รายวัน: ในวันข่าว เรียงหุ้นตามผลต่างระหว่างผลตอบแทนวันที่ 0 ของตัวเองกับค่าเฉลี่ยของเพื่อนในเส้น unrelated แล้ววัดผลตอบแทนสะสมวันที่ 1–5 baseline คือการเรียงแบบเดียวกันด้วยเพื่อนสุ่ม ไม่ปรับพารามิเตอร์ใด
- **ข้อมูลที่ต้องใช้:** ผลตอบแทนรายวันของหุ้น S&P 500 แบบสมาชิกตามเวลาจริง (Huang ใช้ CRSP ซึ่งต้องซื้อ ถ้าใช้แหล่งอื่นยังต้องหาแหล่ง) · 10-K ทั้ง Item 1 และ Item 1A จาก SEC EDGAR (การ์ดระบุว่าฟรี แต่ environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง) · LLM API สำหรับให้ป้ายและระบุหัวข้อ (การ์ดใช้ DeepSeek-Chat ซึ่งเสียเงินแต่ราคาต่ำ) · โมเดล embedding (การ์ดไม่ได้บอกชื่อ ต้องเลือกเอง) · รายการวันข่าวรายหัวข้อหรือดัชนีข่าวรายหมวด ยังต้องหาแหล่ง · จำนวนนักวิเคราะห์ต่อหุ้น ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - เส้น unrelated มีกี่เส้นใน top-5 ของแต่ละปี และแยกเป็นหัวข้อความเสี่ยงที่มีคู่มากพอสำหรับ event study ไหม (ที่มา: การ์ด Huang ใช้ K=5 และหุ้นราว 497 ตัวต่อปี, Section 4.1 และ 5.1)
  - Huang ป้อน LLM ด้วยช่วงต้นของ Item 1 ประโยคเรื่องสินค้า และประโยค compete with ไม่ได้ป้อน Item 1A ป้าย unrelated จาก input ชุดนั้นยังใช้คัดเส้นความเสี่ยงร่วมได้ไหม หรือต้องให้ป้ายใหม่ด้วย input ที่รวม Item 1A (ที่มา: การ์ด Huang, Section 4.2)
  - ข้อความที่คล้ายกันอาจมาจากถ้อยคำมาตรฐานทางกฎหมายที่ทุกบริษัทใช้ ไม่ใช่ความเสี่ยงร่วมจริง ถ้าให้ LLM ระบุหัวข้อร่วม ระบุไม่ได้ในสัดส่วนเท่าไร
  - การไล่ตามที่เห็นมาจาก beta ต่อ factor ที่รู้จักอยู่แล้ว เช่น อัตราดอกเบี้ยหรือราคาน้ำมัน หรือเกินกว่านั้น ถ้าคุม beta ต่อ factor เหล่านี้แล้วผลยังอยู่ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-huang-llm-semantic-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-056

**ป้ายความสัมพันธ์ที่เปลี่ยนเป็นคู่แข่งระหว่างปี: ข่าวการบุกตลาดที่อยู่ใน 10-K ของผู้บุก แต่ราคาของเจ้าตลาดปรับช้า**

- **ที่มา:** [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), Lazy Prices (Cohen, Malloy และ Nguyen, Journal of Finance 2020) ใช้เป็นคำอธิบายคู่แข่ง (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Huang ให้ LLM ติดป้ายเส้นใหม่ทุกปีจาก 10-K ปี y−1 แต่ใช้ป้ายแค่เพื่อตัดหรือลดน้ำหนักเส้นในการเทรดรายวัน ไม่ได้ดูว่าป้ายของคู่เดิมเปลี่ยนไปอย่างไร เมื่อคู่ที่เคยเป็น complementary, supply chain หรือ peer กลายเป็น competitor แปลว่าบริษัทหนึ่งเริ่มขายของที่ทับกับอีกบริษัท ข้อมูลนี้อยู่ใน 10-K ของผู้บุก ซึ่งนักลงทุนของเจ้าตลาดไม่ได้อ่าน ราคาของเจ้าตลาดจึงปรับช้า และช่องว่างปิดเมื่อการเสียส่วนแบ่งปรากฏในรายได้รายไตรมาสของเจ้าตลาดในปีถัดไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันยื่น 10-K ที่ทำให้ป้ายของคู่เปลี่ยนเป็น competitor หุ้นของเจ้าตลาด (บริษัทในคู่ที่ข้อความใน 10-K ของตัวเองเปลี่ยนน้อยกว่า) ให้ผลตอบแทนต่ำกว่าหุ้นเทียบที่อุตสาหกรรมและขนาดใกล้กันในช่วง 1–12 เดือน
  2. การเติบโตของรายได้ของเจ้าตลาดในสี่ไตรมาสถัดไปต่ำกว่าหุ้นเทียบ ซึ่งชี้ว่าเป็นช่องทางพื้นฐาน ไม่ใช่ flow
  3. ผลอยู่ที่เจ้าตลาด ไม่ใช่ที่ผู้บุก (Lazy Prices ทำนายว่าบริษัทที่ข้อความใน 10-K เปลี่ยนมากจะให้ผลตอบแทนต่ำ ซึ่งชี้ไปที่ผู้บุก ส่วนกลไกนี้ชี้ไปที่เจ้าตลาดที่ข้อความแทบไม่เปลี่ยน)
- **ทดสอบเล็กสุด:** ติดป้ายเส้นเดียวกันสองปีติดกันด้วย prompt ของ Huang (ปิดชื่อบริษัท temperature 0) ใน S&P 500 ช่วง 2011–2019 เลือกคู่ที่ป้ายเปลี่ยนจาก complementary, supply chain หรือ peer เป็น competitor กำหนดเจ้าตลาดเป็นบริษัทที่ cosine similarity ของ 10-K ตัวเองระหว่างสองปีสูงกว่า วัดผลตอบแทนรายเดือนสะสมของเจ้าตลาดและของผู้บุกแยกกัน เริ่มเดือนหลังวันยื่น 10-K ฉบับที่ทำให้ป้ายเปลี่ยน ถึงเดือนที่ 12 เทียบกับหุ้นที่อุตสาหกรรมและขนาดใกล้กัน baseline คือคู่ที่ป้ายไม่เปลี่ยน และคู่ที่ป้ายเปลี่ยนไปทางอื่น เช่น competitor เป็น peer
- **ข้อมูลที่ต้องใช้:** 10-K สองปีติดกันของแต่ละบริษัทจาก SEC EDGAR (การ์ดระบุว่าฟรี ผู้ใช้ต้องดึงเอง) · LLM API (การ์ดใช้ DeepSeek-Chat ราคาต่ำ) · ผลตอบแทนรายเดือน (การ์ดใช้ CRSP ซึ่งต้องซื้อ แหล่งอื่นยังต้องหา) · รายได้รายไตรมาส ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ป้ายที่เปลี่ยนเกิดจากธุรกิจเปลี่ยนจริง หรือจากความไม่นิ่งของ LLM และของการตัดข้อความช่วงต้นราว 500 tokens ถ้าให้ป้ายซ้ำด้วยข้อความชุดเดิม ป้ายเปลี่ยนเองกี่เปอร์เซ็นต์ (ที่มา: การ์ด Huang, Section 4.2)
  - คู่เดิมอยู่ใน top-5 ทั้งสองปีกี่คู่ ถ้าน้อย ควรติดป้ายคู่เดิมโดยตรงแม้หลุดจาก top-5 ไหม (ที่มา: การ์ด Huang, Section 4.1)
  - LLM รู้จักบริษัทจากข้อมูลฝึกแม้ปิดชื่อ ป้ายที่เปลี่ยนในปีก่อน training cutoff อาจสะท้อนความจำเรื่องการแข่งขันที่เกิดขึ้นทีหลัง การทดสอบ Lookahead Propensity ของ Gao (2026) ใช้ตรวจได้ไหม (ที่มา: การ์ด Huang ปิดชื่อเพื่อลดปัญหานี้ และการ์ด Gao ส่วนทำอะไร)
  - ถ้าคุมขนาดการเปลี่ยนข้อความของเจ้าตลาดเองแล้ว ผลยังอยู่ไหม หรือเป็นผลเดียวกับ Lazy Prices
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-huang-llm-semantic-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-057

**ใครเอ่ยชื่อใคร: กราฟคู่แข่งแบบมีทิศจากประโยค compete with ใน 10-K ทำนายทิศของ lead-lag**

- **ที่มา:** [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), Hou (2007, Review of Financial Studies) เรื่อง lead-lag ตามขนาดภายในอุตสาหกรรม ใช้เป็นคำอธิบายคู่แข่ง (ตรวจแล้วกับรายการอ้างอิงของ Cohen & Frazzini ซึ่งอ้างงานเดียวกันเป็น Hou 2006, Review of Financial Studies 20, 1113–1138)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Huang ดึงประโยครอบวลี compete with ด้วย regular expression แต่ใช้เป็นแค่บริบทให้ LLM ทั้งที่ประโยคเหล่านี้บอกทิศ คือบริษัท A เอ่ยชื่อ B ว่าเป็นคู่แข่ง แต่ B อาจไม่เอ่ยถึง A นักลงทุนและนักวิเคราะห์ของ A ติดตาม B อยู่แล้ว ข่าวของ B จึงเข้าราคา A เร็ว แต่นักลงทุนของ B ไม่ได้ติดตาม A ข่าวของ A ที่กระทบ B เช่น A ชนะลูกค้าหรือออกสินค้าใหม่ จึงเข้าราคา B ช้า ช่องว่างปิดเมื่อผลปรากฏในงบหรือคำชี้แจงของ B
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันประกาศงบของบริษัทที่เอ่ยชื่อ (A) ค่าสัมบูรณ์ของความสัมพันธ์ระหว่างผลตอบแทนผิดปกติวันที่ 0–1 ของ A กับผลตอบแทนผิดปกติวันที่ 2–20 ของบริษัทที่ถูกเอ่ยชื่อ (B) สูงกว่าในทางกลับกัน (เมื่อ B ประกาศแล้ววัดที่ A)
  2. ทิศนี้ยังอยู่ในคู่ที่ A เล็กกว่า B (lead-lag ตามขนาดแบบ Hou 2007 ทำนายว่าหุ้นใหญ่นำหุ้นเล็ก คือ B นำ A ซึ่งสวนกับกลไกนี้)
  3. คู่ที่เอ่ยชื่อกันทั้งสองฝ่ายไม่มี lead-lag ที่ไม่สมมาตร
- **ทดสอบเล็กสุด:** ดึงประโยคที่มี compete with, competitor หรือ compete against จาก Item 1 ของ 10-K ในหุ้น S&P 500 ให้ LLM ดึงชื่อบริษัทจดทะเบียนที่ถูกเอ่ยถึงแล้วจับคู่กับ ticker สร้างเส้นมีทิศ A→B เมื่อ A เอ่ยชื่อ B แบ่งคู่เป็นสามกลุ่ม: เอ่ยทางเดียวโดย A เล็กกว่า B, เอ่ยทางเดียวโดย A ใหญ่กว่า B, และเอ่ยทั้งสองทาง ทำ event study รอบวันประกาศงบของบริษัทหนึ่งในคู่ ทำ regression ของผลตอบแทนผิดปกติสะสมวันที่ 2–20 ของอีกบริษัท บนผลตอบแทนผิดปกติวันที่ 0–1 ของผู้ประกาศ แยกตามทิศการเอ่ยชื่อ baseline คือคู่ในอุตสาหกรรมเดียวกันที่ไม่มีใครเอ่ยชื่อใคร
- **ข้อมูลที่ต้องใช้:** 10-K Item 1 จาก SEC EDGAR (การ์ดระบุว่าฟรี ผู้ใช้ต้องดึงเอง) · LLM API สำหรับดึงชื่อและจับคู่ ticker (การ์ดใช้ DeepSeek-Chat ราคาต่ำ) · ตารางจับคู่ชื่อบริษัทกับ ticker ยังต้องหาแหล่ง · วันประกาศงบและผลตอบแทนรายวัน ยังต้องหาแหล่ง (การ์ดใช้ CRSP ซึ่งต้องซื้อ)
- **คำถามตอนทดสอบ:**
  - Pinchuk (2023) พบว่าส่วนหนึ่งของ customer momentum มาจาก lead-lag ระหว่างหุ้นใหญ่กับหุ้นเล็ก ถ้าคุมขนาดและสภาพคล่องแล้ว ทิศการเอ่ยชื่อยังทำนาย lead-lag ไหม (ที่มา: การ์ด Pinchuk ส่วนทำอะไร)
  - เครื่องหมายของความสัมพันธ์เป็นบวก (ข่าวอุปสงค์ของทั้งตลาด) หรือลบ (แย่งส่วนแบ่ง) และขึ้นกับว่าผู้ประกาศมี surprise บวกหรือลบไหม
  - บริษัทจำนวนมากไม่เอ่ยชื่อคู่แข่งใน 10-K มีคู่ที่เอ่ยทางเดียวพอสำหรับ event study ไหม ถ้าไม่พอ ใช้ transcript ของ earnings call หรือข้อความบนเว็บไซต์ตามแนวของการ์ด Hoberg (2026) แทนได้ไหม
  - ชื่อที่ถูกเอ่ยถึงเป็นบริษัทจดทะเบียนในสหรัฐฯ กี่เปอร์เซ็นต์ ที่เหลือเป็นบริษัทเอกชนหรือต่างประเทศที่จับคู่กับราคาไม่ได้หรือไม่ (ที่มา: การ์ด Huang, Section 4.2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-huang-llm-semantic-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-058

**คู่จากเครือข่าย LLM ที่สองขาอยู่ใน ETF ต่างกัน: ส่วนที่แยกกันเพราะ ETF turnover กลับตัวใน 1–2 วัน**

- **ที่มา:** [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md), [Exchange traded funds and asset return correlations](papers/cards/2017-da-etf-comovement.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ในคู่ที่ LLM ยืนยันว่าเกี่ยวข้องกันจริงและไม่ใช่คู่แข่ง สองขาอาจอยู่ใน ETF คนละชุด เช่น อยู่คนละ sector ETF หรือขาหนึ่งอยู่ใน ETF ธีมที่ซื้อขายหนัก Da et al. (2017) พบว่า turnover ของ ETF ทำให้หุ้นในตะกร้าเคลื่อนไหวร่วมกันเกินพื้นฐานและกลับตัวภายใน 1–2 วัน ในวันที่ ETF ของขาหนึ่งถูกซื้อขายหนัก ผู้ดูแลสภาพคล่องและ arbitrageur ของ ETF ต้องซื้อขายหุ้นในตะกร้าโดยไม่สนราคา ขานั้นจึงถูกดันออกจากคู่ที่ไม่ได้อยู่ในตะกร้า และช่องว่างปิดเมื่อแรงดันหมดในวันถัดไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การเปลี่ยนแปลงรายวันของ spread ในคู่ที่ ETF ไม่สมมาตร สัมพันธ์กับผลต่างของ turnover-weighted ETF exposure ของสองขาในวันนั้น ส่วนคู่ที่สองขาอยู่ใน ETF ชุดเดียวกันไม่เห็นความสัมพันธ์นี้
  2. การแยกที่เกิดพร้อมผลต่างของ ETF exposure สูง กลับตัวในวันที่ 1–2 มากกว่าการแยกขนาดเท่ากันที่เกิดเมื่อผลต่างของ ETF exposure ต่ำ (คำอธิบายว่าการแยกมาจากข่าวพื้นฐานไม่ทำนายบทบาทของ ETF turnover)
- **ทดสอบเล็กสุด:** ใช้คู่ที่เหลือหลังตัดเส้น competitor ตาม Huang (ถ้ายังไม่มีป้าย ใช้ top-5 จาก embedding ของ 10-K) คำนวณ ETF exposure รายวันของแต่ละหุ้นเป็นผลรวมของ น้ำหนักหุ้นใน ETF × dollar turnover ของ ETF หารด้วย market cap ของหุ้น ทุกวันทำ double sort 3×3 ของคู่ตามขนาดการแยกของ spread ในวันนั้น และตามผลต่างของ ETF exposure ของสองขา แล้ววัดการกลับของ spread ในวันที่ 1 และ 2 ในแต่ละช่อง baseline คือคู่ที่ ETF สมมาตร ไม่ปรับพารามิเตอร์ใด
- **ข้อมูลที่ต้องใช้:** รายการถือครองของ ETF สหรัฐฯ และ turnover รายวันของ ETF ยังต้องหาแหล่ง · ผลตอบแทนรายวัน (Huang ใช้ CRSP ซึ่งต้องซื้อ) · 10-K จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึงเอง) และ LLM API สำหรับป้าย (การ์ดใช้ DeepSeek-Chat ราคาต่ำ)
- **คำถามตอนทดสอบ:**
  - Da et al. ไม่ได้ทดสอบกลยุทธ์เทรด การกลับใน 1–2 วันใหญ่พอชนะค่าธรรมเนียมและ spread ของรายย่อยไหม ถ้าเทรดเฉพาะช่องที่ผลต่างของ ETF exposure สูงที่สุด (ที่มา: การ์ด Da ส่วนทำอะไร)
  - ส่วนหนึ่งของ Sharpe ที่เพิ่มจาก 0.742 เป็น 0.820 ใน Huang มาจากคู่ที่ ETF ไม่สมมาตรหรือไม่ (ที่มา: การ์ด Huang, Table 1)
  - ต่อยอดจาก [I-002](#i-002): คู่ที่ LLM เชื่อมแต่กลุ่มอุตสาหกรรมไม่เชื่อมมักอยู่คนละ sector ETF กลไก ETF flow อธิบายผลของ [I-002](#i-002) ได้แค่ไหน
  - ในตลาดไทย ETF มีขนาดเล็ก แรงบังคับแบบเดียวกันอาจมาจากกองทุนที่อ้างอิง SET50 หรือการ rebalance ของดัชนีต่างประเทศ ใช้แทนกันได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-huang-llm-semantic-networks.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนทำอะไรของการ์ด 2017-da-etf-comovement.md และต่อยอดจาก [I-002](#i-002)
- **บทเรียนและไอเดียลูก:** –

### I-059

**นับหลักฐานแบบวงจรไฟฟ้า: แทน √depth ด้วยความแม่นจาก least squares บนกราฟคู่ (effective resistance) และใช้ส่วนที่สมการอธิบายไม่ได้เป็นตัวเตือน**

- **ที่มา:** [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md), [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน
- **คำถาม:** Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ผู้เขียนยอมรับว่าโหวตไม่เป็นอิสระ เพราะหุ้นหนึ่งตัวอยู่ในหลายคู่และหุ้นมี factor exposure ร่วมกัน แต่ยังใช้ √depth ซึ่งถูกเฉพาะเมื่อโหวตเป็นเหรียญอิสระ ถ้ามองแต่ละ z-score เป็นสมการ z_AB = α_A − α_B ตามที่ซีรีส์ตอน 5 เสนอ แล้วแก้ด้วย least squares ความแม่นของ α ของแต่ละหุ้นจะขึ้นกับรูปทรงของกราฟ และคำนวณได้แบบเดียวกับความต้านทานในวงจรไฟฟ้า (ค่าในแนวทแยงของ pseudoinverse ของ graph Laplacian) ค่าเฉลี่ยโหวตในตอน 4 คือรอบแรกของการแก้สมการนี้แบบวนซ้ำ จึงยังโทษเพื่อนของหุ้นที่ขยับจริงว่าราคาผิด ถ้าการกลับตัวมาจากขาที่ถูก flow ดันจริง หุ้นที่ระบบสมการระบุได้แม่นควรกลับแรงกว่า และหุ้นที่ z-score ของคู่รอบตัวขัดกันเองควรกลับน้อยกว่า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในหุ้นที่ sigma count (consistency × √depth) เท่ากัน หุ้นที่ความแม่นจากกราฟสูงกว่า (ค่าในแนวทแยงของ L⁺ ต่ำกว่า) มีการกลับตัวต่อหน่วยสัญญาณในวันที่ 1–3 มากกว่า
  2. ในหุ้นที่สองวิธีให้คำตอบต่างกัน เช่น ค่าเฉลี่ยโหวตบอกว่าหุ้นถูก แต่ least squares ระบุว่าเพื่อนตัวหนึ่งเป็นตัวที่ขยับ หุ้นนั้นไม่กลับตัว ส่วนเพื่อนที่ least squares ระบุกลับตัว (ถ้าการเฉลี่ยโหวตพอแล้วตามที่ผู้เขียนใช้ จะไม่เห็นความต่างนี้)
  3. หุ้นที่ residual ของสมการรอบตัวสูง (z-score ของคู่รอบตัวขัดกันเอง) กลับตัวน้อยกว่าหุ้นที่ consistency เท่ากันแต่ residual ต่ำ
- **ทดสอบเล็กสุด:** สร้างคู่รายเดือนตามสูตรที่ซีรีส์เปิดเผย (อุตสาหกรรมเดียวกัน คัดด้วย distance และผลตอบแทน mean reversion จำลองจาก 24 เดือนก่อนหน้า เอา top 10%) ในหุ้นสหรัฐฯ ราคารายวัน ทุกวันคำนวณ z-score ของแต่ละคู่ แล้วคำนวณต่อหุ้นสามอย่าง: ค่าเฉลี่ยโหวตกับ sigma count ตามผู้เขียน, α̂ จาก least squares แยกตาม connected component (ให้ผลรวมในแต่ละ component เป็นศูนย์) พร้อมค่าในแนวทแยงของ L⁺ และ residual เฉลี่ยของเส้นรอบตัว ไม่ใช้ lasso หรือ ridge ไม่ปรับพารามิเตอร์ วัดการกลับตัวในวันที่ 1–3 ด้วย double sort ระหว่าง sigma count กับความแม่นจากกราฟ และแยกดูเฉพาะหุ้นที่อันดับจากสองวิธีต่างกันมาก baseline คือค่าเฉลี่ยโหวตธรรมดา
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวันที่ปรับ corporate actions และ universe แบบ point-in-time ของหุ้นสหรัฐฯ ยังต้องหาแหล่ง (ผู้เขียนให้บริการชุดข้อมูลแก่สมาชิก RW Pro แบบเสียเงิน) · รหัสอุตสาหกรรม ยังต้องหาแหล่ง · ไม่ต้องใช้ข้อมูลอื่น
- **คำถามตอนทดสอบ:**
  - ผู้เขียนบอกว่าการที่โหวตพึ่งพากันไม่เปลี่ยนข้อสรุปเชิงปฏิบัติ เพราะ depth และ consistency มีค่าได้เป็นชุดจำกัดอยู่แล้ว ข้อนี้ยังจริงไหมเมื่อวัดด้วยความแม่นจากกราฟ (ที่มา: การ์ด Small Crowds ย่อหน้า 26)
  - วิธีเลือกคู่ของผู้เขียนไม่ได้เปิดเผยและเป็น 80% of the game ถ้าคู่ที่สร้างเองคุณภาพต่ำกว่า ผลของการเปลี่ยนวิธีรวมโหวตจะยังเห็นไหม (ที่มา: การ์ด Small Crowds ย่อหน้า 30, 36 และซีรีส์ตอน 6 ย่อหน้า 66)
  - least squares สมมติว่า noise ของแต่ละคู่อิสระและเท่ากัน แต่เวอร์ชันจริงของผู้เขียนถ่วงน้ำหนักตามคุณภาพคู่ ถ้าใช้ weighted least squares ด้วยคุณภาพคู่ ผลเปลี่ยนไหม (ที่มา: ซีรีส์ตอน 6 ย่อหน้า 44–45)
  - กราฟรายเดือนแตกเป็นกี่ connected component และ component ที่มีแค่สองหุ้นทำให้ α̂ เหลือแค่ครึ่งหนึ่งของ z-score หรือไม่ ควรจัดการ component เล็กอย่างไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-small-crowds.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับ regression z = α_i − α_j ที่ซีรีส์ตอน 5 เสนอ (การ์ด 2026-robotwealth-triangulated-series.md)
- **บทเรียนและไอเดียลูก:** –

### I-060

**จำนวนหุ้นที่ผ่านเกณฑ์หลักฐานในแต่ละวัน เป็นมาตรวัดการเทขายบังคับของทั้งตลาดและตัวจับจังหวะ**

- **ที่มา:** [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md), Khandani และ Lo (2007) What Happened to the Quants in August 2007 เป็นตัวอย่างเหตุการณ์ลดสถานะพร้อมกัน (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ), Nagel (2012, Review of Financial Studies) Evaporating Liquidity ใช้เป็นคำอธิบายคู่แข่งเรื่องผลตอบแทนของ reversal กับ VIX (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ผู้เขียนให้ขนาดพอร์ตแปรผันตามจำนวนหุ้นที่ผ่าน depth และ consistency ขั้นต่ำ และมองจำนวนนี้เป็นปัญหาเรื่องการกระจุกตัว แต่จำนวนนี้เองอาจเป็นข้อมูล ถ้าการเบี่ยงส่วนใหญ่มาจากข่าวเฉพาะตัว จำนวนหุ้นที่ผ่านเกณฑ์ควรค่อนข้างนิ่ง แต่ในวันที่กองทุน stat arb หรือกองทุนที่ใช้ leverage ถูกบังคับลดสถานะพร้อมกัน แบบเหตุการณ์เดือนสิงหาคม 2007 ที่ Khandani และ Lo บันทึกไว้ หุ้นจำนวนมากถูกดันออกจากคู่ในเวลาเดียวกัน จำนวนที่ผ่านเกณฑ์จึงพุ่ง ผู้ปิดช่องว่างคือผู้ให้สภาพคล่องที่ยังมีทุนเหลือ ซึ่งได้ผลตอบแทนสูงขึ้นในวันแบบนี้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. จำนวนหุ้นที่ผ่านเกณฑ์ส่วนที่เกินจากที่คาดจากความบังเอิญ (คำนวณจากการแจกแจง binomial ตามกรอบของผู้เขียน) พุ่งเป็นช่วงสั้นๆ และช่วงนั้นตรงกับวันที่ผลตอบแทนของ factor ยอดนิยมหรือของพอร์ต reversal เองติดลบแรง
  2. ผลตอบแทนของพอร์ต triangulated ในวันที่ 1–5 ต่อหน่วยสัญญาณ สูงขึ้นเมื่อจำนวนส่วนเกินพุ่ง แม้คุมระดับ VIX และความกระจายของผลตอบแทนข้ามหุ้นแล้ว (คำอธิบายว่าจำนวนที่พุ่งเป็นแค่ความผันผวนสูงทำนายว่าผลหายไปเมื่อคุมตัวแปรเหล่านี้)
  3. ในวันที่จำนวนส่วนเกินพุ่ง หุ้นที่ผ่านเกณฑ์กระจายข้ามหลายอุตสาหกรรม ส่วนวันที่มีข่าวของอุตสาหกรรมหนึ่ง หุ้นที่ผ่านเกณฑ์กระจุกในอุตสาหกรรมนั้น
- **ทดสอบเล็กสุด:** ใช้คู่และสัญญาณที่สร้างจากสูตรเปิดเผยของซีรีส์ในหุ้นสหรัฐฯ รายวัน ทุกวันนับหุ้นที่ sigma count ≥ 2 (ตามตัวอย่างของผู้เขียนที่ depth 4 เป็นจุดแรกที่ได้ 2 sigma) ลบด้วยจำนวนที่คาดจากเหรียญอิสระ ได้อนุกรม excess count รายวัน แบ่งวันเป็น quintile ตาม excess count แล้ววัดผลตอบแทนเฉลี่ยของพอร์ตที่เทรดเฉพาะหางในวันที่ 1–5 ในแต่ละ quintile ทำ regression เดียวกันโดยใส่ VIX และความกระจายของผลตอบแทนข้ามหุ้นเป็นตัวควบคุม ไม่ปรับเกณฑ์ baseline คือการแบ่ง quintile ตาม VIX อย่างเดียว
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวันที่ปรับแล้วและ universe แบบ point-in-time ของหุ้นสหรัฐฯ ยังต้องหาแหล่ง (ผู้เขียนให้บริการแก่สมาชิก RW Pro แบบเสียเงิน) · VIX และผลตอบแทนรายวันของ factor ยังต้องหาแหล่ง · รหัสอุตสาหกรรม ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - โหวตไม่เป็นอิสระ จำนวนที่คาดจากเหรียญอิสระจึงอาจต่ำเกินจริง ควรใช้จำนวนที่ได้จากการสุ่มสลับเครื่องหมายของ z-score ภายในวันเป็นค่าคาดแทนไหม (ที่มา: การ์ด Small Crowds ย่อหน้า 26)
  - Nagel (2012) พบว่าผลตอบแทนของ short-term reversal สูงขึ้นเมื่อ VIX สูง excess count บอกอะไรเกินกว่า VIX ไหม
  - ช่วงที่ผู้เขียนเทรดจริงราวสิบเดือนมีวันที่ excess count พุ่งกี่วัน พอสำหรับการทดสอบไหม หรือต้องย้อนไปดูช่วงที่มีเหตุการณ์ลดสถานะที่รู้จัก เช่น สิงหาคม 2007 และมีนาคม 2020 (ที่มา: การ์ด Small Crowds ย่อหน้า 5, 41)
  - ถ้าเพิ่มขนาดสถานะในวันที่ excess count พุ่ง การเทขายที่ต่อเนื่องหลายวันทำให้ขาดทุนก่อนกลับตัวได้มากแค่ไหน ควรวัด drawdown ในวันที่ 1–5 แยกด้วย
  - ในตลาดไทย excess count พุ่งพร้อมวันที่บัญชี margin ถูกบังคับขายหลังตลาดลงแรงหรือไม่ ใช้เป็นการทดสอบนอกตลาดสหรัฐฯ ได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-small-crowds.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-061

**นับโหวตแบบ sigma count ให้ momentum spillover: เพื่อนผ่านนักวิเคราะห์ร่วมหลายตัวขึ้นพร้อมกัน เทียบกับเพื่อนตัวเดียวขึ้นแรง**

- **ที่มา:** [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md), [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, กลไกเดิม ข้อมูลใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Ali ใช้ผลตอบแทนเฉลี่ยเดือนที่แล้วของหุ้นที่มีนักวิเคราะห์ร่วม (connected stocks) ทำนายผลตอบแทนเดือนถัดไป ค่าเฉลี่ยนี้ถูกดึงได้ด้วยเพื่อนตัวเดียวที่ขึ้นหรือลงแรงจากข่าวเฉพาะตัว ซึ่งไม่ได้กระทบหุ้นของเรา ถ้ามองเพื่อนแต่ละตัวเป็นหนึ่งโหวต (เครื่องหมายของผลตอบแทนเดือนที่แล้ว) แบบ Robot Wealth ข่าวที่กระทบทั้งกลุ่มจะทำให้โหวตไปทางเดียวกันหลายตัว นักลงทุนของหุ้นเป้าหมายที่สนใจได้จำกัดตามข่าวของกลุ่มช้า และช่องว่างปิดเมื่อหุ้นเป้าหมายประกาศงบหรือนักวิเคราะห์ปรับประมาณการในเดือนถัดไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ที่ค่าเฉลี่ยผลตอบแทนของเพื่อนเท่ากัน หุ้นที่ sigma count ของโหวตเพื่อนสูงมี spillover ในเดือนถัดไปแรงกว่าหุ้นที่ค่าเฉลี่ยมาจากเพื่อนไม่กี่ตัวที่ขยับแรง
  2. ในหุ้นที่สองวิธีให้คำตอบต่างกัน เช่น ค่าเฉลี่ยของเพื่อนเป็นบวกเพราะเพื่อนตัวเดียวขึ้นแรงแต่โหวตส่วนใหญ่เป็นลบ ผลตอบแทนเดือนถัดไปไปตามโหวต ไม่ใช่ตามค่าเฉลี่ย (ถ้า spillover มาจากขนาดของข่าว ค่าเฉลี่ยควรชนะ)
  3. spillover ที่มาจากโหวตเอกฉันท์ที่ depth สูง ไปพร้อมกับการปรับประมาณการของนักวิเคราะห์ของหุ้นเป้าหมายในทิศเดียวกันในเดือนถัดไป
- **ทดสอบเล็กสุด:** สร้างเครือข่ายนักวิเคราะห์ร่วมรายปีตาม Ali (เชื่อมเมื่อมีนักวิเคราะห์อย่างน้อยหนึ่งคนวิเคราะห์ทั้งสองบริษัท) ทุกเดือนคำนวณสองสัญญาณต่อหุ้น: ค่าเฉลี่ยผลตอบแทนเดือนที่แล้วของเพื่อนตาม Ali และ sigma count ของเครื่องหมายผลตอบแทนเพื่อน (ไม่ใช้ขนาด) ทำ double sort 5×5 วัดผลตอบแทนเดือนถัดไปแบบ equal-weight หลังหัก factor มาตรฐาน แยกดูช่องที่สองสัญญาณขัดกัน baseline คือสัญญาณของ Ali อย่างเดียว ไม่ปรับเกณฑ์ใด
- **ข้อมูลที่ต้องใช้:** ข้อมูลนักวิเคราะห์รายบริษัทและประมาณการ ยังต้องหาแหล่ง · ผลตอบแทนรายเดือน ยังต้องหาแหล่ง · ผลตอบแทนของ factor มาตรฐาน ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - Robot Wealth ใช้โหวตเพื่อทำนายการกลับตัว แต่ Ali พบการตามกัน ไอเดียนี้จึงใช้โหวตในทิศตรงข้ามกับ Robot Wealth ถ้าผลออกมาเป็นการกลับตัวแทน จะบอกอะไรเรื่องแหล่งของความสัมพันธ์ (ที่มา: ตารางเลนส์ใน SKILL ที่คาดว่าเส้นผ่านนักวิเคราะห์ทำให้ข่าวเดินช้า)
  - หุ้นใหญ่มีเพื่อนมาก depth จึงสูงโดยธรรมชาติ sigma count สูงในหุ้นใหญ่เป็นหลักหรือไม่ ควรเทียบภายในกลุ่มขนาดเดียวกันไหม
  - หลังงานของ Ali ตีพิมพ์ ผลยังอยู่ไหม และวิธีนับโหวตช่วยในช่วงหลังตีพิมพ์มากกว่าช่วงก่อนไหม (ที่มา: การ์ด Ali ส่วนทำอะไร)
  - เพื่อนหลายตัวของหุ้นเดียวกันก็เป็นเพื่อนกันเอง โหวตจึงไม่อิสระ ควรใช้ effective depth แทน depth ดิบไหม (ที่มา: การ์ด Small Crowds ย่อหน้า 26)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-small-crowds.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนทำอะไรของการ์ด 2020-ali-shared-analyst-coverage.md
- **บทเรียนและไอเดียลูก:** –

### I-062

**ตลาดไทย: ใช้การซื้อขาย NVDR รายหุ้นแยกการเบี่ยงที่มาจากเงินต่างชาติแบบทั้งพอร์ต ออกจากการเบี่ยงจากข่าว**

- **ที่มา:** [The Wisdom of Very Small Crowds](papers/cards/2026-robotwealth-small-crowds.md), ความรู้ทั่วไปของผู้ช่วยเรื่อง NVDR ข้อมูลการซื้อขาย NVDR ที่ตลาดหลักทรัพย์ฯ เผยแพร่ และขนาด tick ของหุ้นไทย ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** ผู้เขียนบอกว่าจุดอ่อนใหญ่ที่สุดของกลยุทธ์คือ network ของ z-score แยก flow ออกจากข่าวไม่ได้ ตลาดไทยมีข้อมูลที่ช่วยได้ คือการซื้อขายผ่าน NVDR ซึ่งนักลงทุนต่างชาติใช้ถือหุ้นไทย เมื่อกองทุนต่างชาติที่อ้างอิงดัชนีตลาดเกิดใหม่ถูกไถ่ถอนหรือ rebalance พวกเขาขายหุ้นไทยหลายตัวพร้อมกันตามน้ำหนักในดัชนีโดยไม่สนราคา หุ้นที่ต่างชาติถือมากจึงถูกดันออกจากคู่ที่ต่างชาติถือน้อย ผู้ปิดช่องว่างคือสถาบันในประเทศและรายย่อยที่ซื้อของถูกในวันต่อๆ มา ส่วนการขายที่กระจุกในหุ้นตัวเดียวอาจเป็นการขายของผู้ที่รู้ข่าว ซึ่งไม่ควรกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่ถูกโหวตว่าถูกอย่างเอกฉันท์ที่ depth ≥ 4 และมี NVDR ขายสุทธิสูงในวันเดียวกัน กลับตัวเทียบคู่ในวันที่ 1–5 มากกว่าหุ้นที่สัญญาณเท่ากันแต่ไม่มี NVDR ขายผิดปกติ
  2. การกลับตัวแรงกว่าเมื่อ NVDR ขายสุทธิกระจายในหุ้นหลายตัวในวันนั้น (สัญญาณของการขายทั้งพอร์ต) เทียบกับวันที่ NVDR ขายกระจุกในหุ้นตัวนั้นตัวเดียว (คำอธิบายว่าต่างชาติเป็นผู้รู้ข้อมูลทำนายว่าหุ้นที่ถูกขายจะลงต่อ และไม่ทำนายความต่างระหว่างการขายแบบกระจายกับแบบกระจุก)
  3. เห็นผลแบบเดียวกันในฝั่งแพง: หุ้นที่ถูกโหวตว่าแพงพร้อม NVDR ซื้อสุทธิแบบกระจาย กลับตัวลง
- **ทดสอบเล็กสุด:** ใช้หุ้น SET100 ราคาปิดรายวัน สร้างคู่รายเดือนจากหุ้นหมวดเดียวกันตามสูตรเปิดเผยของ Robot Wealth (distance และผลตอบแทน mean reversion จำลองจาก 24 เดือน) คำนวณโหวต consistency และ depth ทุกวัน หุ้นที่โหวตเอกฉันท์และ depth ≥ 4 แบ่งตามสองมิติ: NVDR ซื้อหรือขายสุทธิเทียบมูลค่าซื้อขายของหุ้นนั้น (สูงหรือต่ำ) และสัดส่วนหุ้นใน SET100 ที่ NVDR ขายสุทธิในวันนั้น (กระจายหรือกระจุก) วัดผลตอบแทนเทียบคู่ในวันที่ 1–5 โดยเข้าที่ราคาเปิดของวันถัดไป baseline คือหุ้นที่สัญญาณเท่ากันแต่ไม่มี NVDR flow ผิดปกติ
- **ข้อมูลที่ต้องใช้:** ราคาเปิดและราคาปิดรายวันของหุ้นไทย ยังต้องหาแหล่งที่ดึงย้อนหลังเป็นชุดได้ (Yahoo เข้าไม่ได้จาก environment นี้ ผู้ใช้ต้องดึงเอง) · มูลค่าซื้อขาย NVDR รายหุ้นรายวัน ซึ่งตลาดหลักทรัพย์ฯ เผยแพร่ แต่ยังต้องหาแหล่งที่ดึงย้อนหลังได้และตรวจค่าใช้จ่าย · รายชื่อ SET100 ตามเวลาจริงและหมวดอุตสาหกรรม ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - NVDR เป็นแค่ช่องทางหนึ่งของต่างชาติ การซื้อขายผ่านบัญชีต่างชาติปกติไม่ปรากฏในข้อมูลนี้ สัดส่วนที่ NVDR จับได้ของแต่ละหุ้นเป็นเท่าไร
  - หุ้นไทยที่มีคู่ผ่านเกณฑ์ความคงทนของ Robot Wealth มีกี่ตัว และพอให้ depth ≥ 4 ไหม (ที่มา: การ์ด Small Crowds ย่อหน้า 20 เรื่อง depth 4)
  - ขนาด tick ของหุ้นไทยเปลี่ยนเป็นขั้นตามช่วงราคา (เช่น ราคาราว 25 บาทมี tick 0.25 บาท หรือราว 1%) การกลับใน 1–5 วันใหญ่กว่าค่าธรรมเนียมรายย่อยบวกการข้าม spread ไหม
  - การขาย short หุ้นไทยรายตัวทำได้จำกัด ถ้าเทรดเฉพาะฝั่งซื้อแล้ว hedge ด้วย SET50 futures ผลยังเหลือไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-small-crowds.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-063

**ขาไหนปิดช่องว่าง: ใช้การขยับตามของคู่ในวันแรกเป็นตัวแยก flow ออกจากข่าวแบบทันที**

- **ที่มา:** [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q3
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ซีรีส์บอกว่ามักมีขาเดียวที่ราคาผิด และ z-score แยก flow ออกจากข่าวไม่ได้ แต่สองกรณีทำนายว่าคนละขาจะเป็นผู้ปิดช่องว่าง ถ้าหุ้น A ถูก flow ดัน เช่น index rebalance หรือกองทุนถูกไถ่ถอน A จะกลับมาหาคู่ ส่วนคู่อยู่เฉย แต่ถ้า A ขยับเพราะข่าวที่เกี่ยวกับทั้งกลุ่ม นักลงทุนที่ติดตามคู่ซึ่งรู้ข่าวช้ากว่าจะทยอยซื้อขายคู่ตาม A และคู่เริ่มขยับตั้งแต่วันแรก การขยับตามของคู่ในวันแรกจึงบอกได้ทันทีว่าการเบี่ยงเป็นแบบไหน และบอกว่าควรเทรดขาไหน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในเหตุการณ์ที่รู้แน่ว่าเป็น flow (วัน rebalance ดัชนีที่ประกาศล่วงหน้า) การบรรจบของ spread ในวันที่ 1–10 มาจาก A กลับตัวเป็นหลัก ส่วนในเหตุการณ์ที่รู้แน่ว่าเป็นข่าว (ประกาศงบที่ surprise ใหญ่) การบรรจบ ถ้ามี มาจากคู่ขยับตาม A
  2. ในการเบี่ยงทั่วไปที่ไม่รู้สาเหตุ สัดส่วนของการเบี่ยงที่คู่ไล่ตามในวันที่ 1 สัมพันธ์เชิงลบกับการกลับตัวของ A ในวันที่ 2–5 (ถ้าการเบี่ยงทั้งหมดเป็น noise ตามคำอธิบายแบบสุ่ม จะไม่เห็นความสัมพันธ์นี้)
  3. เมื่อคู่เริ่มไล่ตามในวันที่ 1 คู่ที่ยังไล่ไม่ครบมีผลตอบแทนไปทางเดียวกับ A ในวันที่ 2–5
- **ทดสอบเล็กสุด:** สร้างคู่รายเดือนตามสูตรเปิดเผยของซีรีส์ในหุ้นสหรัฐฯ (หรือ SET100) รายวัน ขั้นแรกสอบเทียบด้วยเหตุการณ์สองชุด: วัน rebalance ของดัชนีหลัก (flow) และวันประกาศงบที่ surprise อยู่ใน 10% บนและล่าง (ข่าว) ในแต่ละเหตุการณ์ แยกการเปลี่ยนแปลงของ spread ในวันที่ 1–10 เป็นส่วนที่มาจาก A และส่วนที่มาจากค่าเฉลี่ยของคู่ ขั้นที่สอง ในวันทั่วไปที่ A ถูกโหวตเอกฉันท์ วัดสัดส่วนการไล่ตามของคู่ในวันที่ 1 แบ่ง quintile แล้ววัดผลตอบแทนเทียบคู่ของ A และผลตอบแทนของคู่ในวันที่ 2–5 baseline คือการเทรด A ตามสัญญาณ triangulated โดยไม่แยก
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวันที่ปรับแล้ว ยังต้องหาแหล่ง (ผู้เขียนให้บริการแก่สมาชิก RW Pro แบบเสียเงิน) · วันประกาศงบพร้อม surprise (ซีรีส์ใช้ข้อมูลประกาศงบพร้อมค่า surprise แต่ไม่ได้บอกชื่อผู้ให้บริการ ยังต้องหาแหล่ง) · วัน rebalance และรายชื่อหุ้นที่เข้าออกดัชนี ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ซีรีส์ตอน 6 พบว่า volume ช่วยน้อยในพอร์ต triangulated เพราะการเลือกคู่จับไว้แล้ว ตัวแยกแบบการไล่ตามของคู่จะซ้ำกับสิ่งที่การเลือกคู่จับไว้แล้วด้วยไหม (ที่มา: ซีรีส์ตอน 6 ย่อหน้า 59–61)
  - การรอหนึ่งวันเพื่อดูการไล่ตามทำให้เสียส่วนของการกลับที่เกิดในวันแรกไปเท่าไร (ที่มา: ซีรีส์ตอน 6 ย่อหน้า 60 วัดการกลับใน 3 วัน)
  - ส่วนของการเบี่ยงที่เกิดในช่วงประมูลราคาปิด (ATC ในตลาดไทย หรือ closing auction ในสหรัฐฯ) กลับตัวเร็วกว่าส่วนที่เกิดระหว่างวันไหม
  - ผู้เขียนบอกว่าผลต่างกันระหว่างฝั่ง long และ short ตัวแยกนี้ทำงานต่างกันในสองฝั่งไหม (ที่มา: ซีรีส์ตอน 5 ย่อหน้า 65)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-triangulated-series.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-064

**กลับทิศตัวกรองประกาศงบ: ผลตอบแทนเทียบคู่ในวันประกาศงบ ใช้แทน earnings surprise ของหุ้นไทยที่ไม่มีประมาณการนักวิเคราะห์**

- **ที่มา:** [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md), ความรู้ทั่วไปของผู้ช่วยเรื่องความครอบคลุมของนักวิเคราะห์ในหุ้นไทยและช่วงเวลาส่งงบ ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** ซีรีส์ตอน 6 ใช้ข้อมูลประกาศงบเพื่อไม่เข้าเทรด เพราะเมื่อ z-score ยืดไปทางเดียวกับ surprise ใหญ่ ราคามักไปต่อแบบ post-earnings drift ถ้ากลับทิศมาเทรดการไปต่อแทน ต้องรู้ surprise แต่หุ้นไทยขนาดกลางและเล็กจำนวนมากไม่มีประมาณการของนักวิเคราะห์ให้คำนวณ ผลตอบแทนของหุ้นเทียบกับคู่ที่เลือกจากพฤติกรรมราคาในวันประกาศงบ ตัดส่วนที่เป็นข่าวของทั้งกลุ่มออก จึงใช้แทน surprise ได้ หุ้นที่ไม่มีนักวิเคราะห์มีคนติดตามน้อย ข่าวจึงเข้าราคาช้า และช่องว่างปิดในหลายสัปดาห์เมื่อสถาบันและสื่อทยอยรับรู้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นไทยที่ผลตอบแทนเทียบคู่ในวันที่ 0–1 ของการประกาศงบอยู่ใน quintile บน ให้ผลตอบแทนเทียบคู่สะสมวันที่ 2–60 สูงกว่า quintile ล่าง
  2. drift ในข้อ 1 แรงกว่าในหุ้นที่ไม่มีประมาณการของนักวิเคราะห์ เทียบกับหุ้นที่มี
  3. ผลตอบแทนเทียบคู่ทำนาย drift ได้ดีกว่าผลตอบแทนเทียบตลาดในวันเดียวกัน (ถ้า drift มาจาก beta หรือข่าวของทั้งตลาด ผลตอบแทนเทียบตลาดควรทำนายได้เท่ากันหรือดีกว่า)
- **ทดสอบเล็กสุด:** ใช้หุ้นไทยใน SET และ mai ที่มีสภาพคล่องพอ ราคาปิดรายวัน สร้างคู่รายเดือนตามสูตรเปิดเผยของซีรีส์ ให้แต่ละหุ้นมีคู่อย่างน้อยสามตัว สำหรับทุกการประกาศงบรายไตรมาส คำนวณผลตอบแทนเทียบค่าเฉลี่ยของคู่ในวันที่ 0–1 (วันที่ 0 คือวันแรกที่ซื้อขายได้หลังงบเผยแพร่) แบ่ง quintile ภายในไตรมาส วัดผลตอบแทนเทียบคู่สะสมวันที่ 2–60 แยกตามว่ามีประมาณการของนักวิเคราะห์หรือไม่ แล้วเทียบกับการเรียงแบบเดียวกันด้วยผลตอบแทนเทียบ SET index ไม่ปรับพารามิเตอร์ใด
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวันหุ้นไทย ยังต้องหาแหล่ง (Yahoo เข้าไม่ได้จาก environment นี้ ผู้ใช้ต้องดึงเอง) · วันและเวลาที่เผยแพร่งบรายไตรมาส ยังต้องหาแหล่ง เช่น ข่าวที่บริษัทแจ้งตลาดหลักทรัพย์ฯ · รายชื่อหุ้นที่มีประมาณการของนักวิเคราะห์ ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - หุ้นไทยที่ไม่มีนักวิเคราะห์มักมีสภาพคล่องต่ำ หาคู่ที่ผ่านเกณฑ์ความคงทนของซีรีส์ได้กี่ตัว (ที่มา: ซีรีส์ตอน 2 ย่อหน้า 37–39 เรื่องความคงทนของตัววัด)
  - ซีรีส์พบว่าการไปต่อเกิดเมื่อ surprise ใหญ่ ในหุ้นไทย ผลตอบแทนเทียบคู่ระดับไหนแบ่งระหว่างการกลับตัวกับการไปต่อ (ที่มา: ซีรีส์ตอน 6 ย่อหน้า 60–61)
  - บริษัทไทยจำนวนมากเผยแพร่งบใกล้เส้นตายพร้อมกัน ช่วงที่งบออกพร้อมกันมาก drift แรงขึ้นเพราะคนสนใจได้จำกัดหรือไม่
  - การถือ 60 วันมีต้นทุนต่อปีต่ำกว่าการเทรดรายวัน แต่หุ้นที่ไม่มีนักวิเคราะห์มี spread กว้าง ผลสุทธิหลังค่าธรรมเนียมและ tick ยังเหลือไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-triangulated-series.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-065

**แยกโหวตตาม feature ที่ทำให้คู่เชื่อมกัน: แยกการขยับทั้งธีมออกจากการขยับรายตัว**

- **ที่มา:** [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md), [Interpretable Company Similarity with Sparse Autoencoders](papers/cards/2024-molinari-sae-company-similarity.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** ในซีรีส์ หุ้นที่สัญญาณเฉลี่ยแรงแต่ consistency ต่ำมักเป็นเพื่อนของหุ้นที่ขยับจริง แต่เมื่อข่าวกระทบทั้งธีม เช่น ราคาลิเธียมพุ่ง หรือกฎใหม่ของธุรกิจหนึ่ง หุ้นทุกตัวที่มีลักษณะนั้นขยับพร้อมกัน แต่ละตัวจะดูแพงเทียบคู่ที่ไม่มีลักษณะนั้น และดูปกติเทียบคู่ที่มี ถ้าคู่ส่วนใหญ่ไม่มีลักษณะนั้น consistency จะสูง และระบบจะเข้าใจว่าเป็นการตั้งราคาผิดรายตัว Molinari ใช้ feature ภายในของ LLM ที่ Sparse Autoencoder แยกออกมา ซึ่งบอกได้ว่าสองบริษัทคล้ายกันเพราะ feature ใด ถ้าแยกโหวตตาม feature ร่วม การขยับทั้งธีมคือการตั้งราคาใหม่ที่ไม่กลับ ส่วนหุ้นที่แพงเทียบทั้งคู่ที่มีและไม่มี feature เดียวกันคือการขยับรายตัวที่ควรกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่แพงเทียบคู่ที่ไม่มี feature ร่วม แต่ปกติเทียบคู่ที่มี feature ร่วม (ขยับทั้งธีม) ไม่กลับตัวในวันที่ 1–5 หรือไปต่อ
  2. หุ้นที่แพงเทียบคู่ทั้งสองกลุ่ม (ขยับรายตัว) กลับตัวมากกว่าหุ้นที่ consistency และ depth เท่ากันแต่ขยับทั้งธีม (การใช้ consistency อย่างเดียวตามซีรีส์ทำนายว่าสองกลุ่มนี้กลับเท่ากัน)
  3. วันที่เกิดการขยับทั้งธีมตรงกับวันที่มีข่าวของหัวข้อที่ feature นั้นแทน บ่อยกว่าวันสุ่ม
- **ทดสอบเล็กสุด:** ใช้หุ้นสหรัฐฯ ที่มีคำอธิบายธุรกิจใน 10-K สร้าง feature ของแต่ละบริษัทด้วยโมเดลเปิดที่มี SAE ให้ใช้ตามแนวทาง Molinari (ถ้ายังหาไม่ได้ ใช้หัวข้อจาก embedding ของ 10-K แทนชั่วคราว) สร้างคู่ตามสูตรเปิดเผยของซีรีส์ แล้วติดป้ายแต่ละคู่ว่ามี feature เด่นร่วมกันข้อใด ทุกวันแยกโหวตของแต่ละหุ้นเป็นสองกลุ่ม: จากคู่ที่มี feature ร่วม และจากคู่ที่ไม่มี จัดหุ้นที่สัญญาณรวมอยู่ในหางเป็นสามแบบ (ขยับรายตัว ขยับทั้งธีม ไม่ชัด) วัดผลตอบแทนเทียบคู่วันที่ 1–5 ของแต่ละแบบที่ consistency และ depth เท่ากัน baseline คือการเทรดตาม consistency อย่างเดียว
- **ข้อมูลที่ต้องใช้:** 10-K Item 1 จาก SEC EDGAR (การ์ด Huang ระบุว่าฟรี ผู้ใช้ต้องดึงเอง) · โมเดลภาษาเปิดที่มี SAE ฝึกไว้แล้ว ยังต้องหาแหล่ง · ราคาปิดรายวันที่ปรับแล้ว ยังต้องหาแหล่ง (ผู้เขียนซีรีส์ให้บริการแก่สมาชิก RW Pro แบบเสียเงิน)
- **คำถามตอนทดสอบ:**
  - คู่ของซีรีส์เริ่มจากหุ้นในอุตสาหกรรมเดียวกัน คู่ส่วนใหญ่จึงอาจมี feature ร่วมเกือบทั้งหมด มีหุ้นพอไหมที่มีคู่ทั้งแบบมีและไม่มี feature ร่วม (ที่มา: ซีรีส์ตอน 2 ย่อหน้า 45–49)
  - Molinari รายงาน Sharpe ใน backtest pairs trading แบบ cointegration ที่ไม่หักต้นทุน feature ของ SAE ยังแยกธีมได้ไหมเมื่อใช้กับสัญญาณรายวัน (ที่มา: การ์ด Molinari ส่วนทำอะไร)
  - การขยับทั้งธีมที่มาจากรายย่อยไล่ธีม (ในตลาดไทยเคยเห็นกับหุ้นรถไฟฟ้าและกัญชา) อาจกลับตัวทีหลังเป็นสัปดาห์หรือเดือน ทิศที่ทำนายในข้อ 1 ต้องแยกตามระยะการถือไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-triangulated-series.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนทำอะไรของการ์ด 2024-molinari-sae-company-similarity.md
- **บทเรียนและไอเดียลูก:** –

### I-066

**ฝั่ง long กับฝั่ง short กลับไม่เท่ากัน: ปฏิทินแรงซื้อขายบังคับของตลาดไทยบอกฝั่งที่ควรเทรด แล้ว hedge ด้วย SET50 futures**

- **ที่มา:** [Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)](papers/cards/2026-robotwealth-triangulated-series.md), Miller (1977, Journal of Finance) เรื่องความเห็นต่างกับข้อจำกัดการขาย short ใช้เป็นคำอธิบายคู่แข่ง (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ), ความรู้ทั่วไปของผู้ช่วยเรื่องกองทุนลดหย่อนภาษีของไทย (SSF, RMF, ThaiESG) บัญชี margin และ SET50 index futures ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** ซีรีส์ตอน 5 บอกว่าผลต่างกันระหว่างฝั่ง long และ short และตอน 3 บอกว่ามักมีขาเดียวที่ราคาผิด ทั้งที่ต้องจ่ายค่าเทรดสองขา ในตลาดไทยแรงบังคับมีทิศและจังหวะที่คาดได้ หลังตลาดลงแรง บัญชี margin ของรายย่อยถูกบังคับขาย ขาถูกจึงเป็นขาที่ราคาผิด ส่วนช่วงปลายปีเงินไหลเข้ากองทุนลดหย่อนภาษี (SSF, RMF, ThaiESG) ซึ่งต้องซื้อหุ้นตามพอร์ต ขาแพงจึงเป็นขาที่ราคาผิด ผู้ปิดช่องว่างคือผู้ให้สภาพคล่องหลังแรงบังคับหมด ถ้าเทรดเฉพาะฝั่งที่ปฏิทินบอกแล้ว hedge ตลาดด้วย SET50 futures จะจ่ายค่าเทรดหุ้นขาเดียวและไม่ต้องยืมหุ้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในห้าวันทำการหลังวันที่ SET ลงแรงผิดปกติ ฝั่ง long ของพอร์ต triangulated (หุ้นที่ถูกเทียบคู่) กลับตัวมากกว่าฝั่ง short
  2. ในช่วงกลางธันวาคมถึงกลางมกราคม ความไม่สมมาตรกลับทิศ ฝั่ง short (หุ้นที่แพงเทียบคู่ โดยเฉพาะหุ้นที่กองทุนลดหย่อนภาษีถือมาก) กลับตัวมากกว่า (ข้อจำกัดการขาย short ตาม Miller ทำนายว่าฝั่ง short กลับน้อยกว่าทุกช่วงเวลา และไม่ทำนายการกลับทิศตามปฏิทิน)
  3. พอร์ตฝั่งเดียวตามปฏิทินที่ hedge ด้วย SET50 futures มีผลตอบแทนหลังต้นทุนต่อหน่วยทุนสูงกว่าพอร์ตสองฝั่งที่เทรดทุกวันตลอดปี
- **ทดสอบเล็กสุด:** ใช้หุ้น SET100 ราคาปิดรายวัน 10 ปีขึ้นไป สร้างคู่และสัญญาณ triangulated ตามสูตรเปิดเผยของซีรีส์ แยกผลตอบแทนรายวันของฝั่ง long และฝั่ง short ที่เทรดเฉพาะหาง โดยวัดแต่ละฝั่งเทียบ SET50 index กำหนดช่วงเวลาไว้ก่อนดูผลสองแบบ: ห้าวันหลังวันที่ SET ลงมากกว่าสองเท่าของส่วนเบี่ยงเบนมาตรฐานรายวัน และช่วงกลางธันวาคมถึงกลางมกราคม เทียบผลตอบแทนเฉลี่ยของสองฝั่งในแต่ละช่วงกับช่วงอื่น หักค่าธรรมเนียมรายย่อยและครึ่ง spread ตาม tick baseline คือวันที่สุ่มเลือกในสัดส่วนเท่ากัน
- **ข้อมูลที่ต้องใช้:** ราคาปิดรายวันหุ้นไทยและ SET50 index ยังต้องหาแหล่ง (ผู้ใช้ต้องดึงเอง) · ราคา SET50 index futures ยังต้องหาแหล่ง · พอร์ตของกองทุน SSF, RMF และ ThaiESG ยังต้องหาแหล่ง · ยอด margin loan หรือข้อมูลการบังคับขาย ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - ผู้เขียนปล่อยให้พอร์ตเอียง net long หรือ net short ตามขนาดสัญญาณ และบอกว่าเพิ่มผลตอบแทนแลกกับความผันผวน ความไม่สมมาตรที่เห็นมาจากการเอียงนี้หรือจากแรงบังคับ (ที่มา: ซีรีส์ตอน 4 ย่อหน้า 66–67)
  - วันที่ SET ลงแรงในตัวอย่าง 10 ปีมีกี่วัน และกระจุกในวิกฤตไม่กี่ครั้ง เช่น มีนาคม 2020 หรือไม่ ผลขึ้นกับเหตุการณ์เดียวหรือเปล่า
  - เงินไหลเข้ากองทุนลดหย่อนภาษีอาจกระจายไปทั้งตลาดตามน้ำหนักดัชนีจนดันทั้งสองขาพร้อมกัน ควรแยกคู่ที่ขาหนึ่งอยู่ในพอร์ตกองทุนแต่อีกขาไม่อยู่ไหม
  - SET50 futures hedge ได้เฉพาะ beta ต่อ SET50 หุ้นนอก SET50 มี basis risk เท่าไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-robotwealth-triangulated-series.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-067

**กลับทิศการส่งต่อ: ข้อความใน MD&A ของลูกค้าส่งไปหาซัพพลายเออร์**

- **ที่มา:** [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/cards/2026-yilki-supply-chain-text-embeddings.md), [Economic Links and Predictable Returns](papers/cards/2008-cohen-economic-links.md)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Yilki ส่งข้อความจากซัพพลายเออร์ไปหาลูกค้า แต่ Cohen and Frazzini พบว่าผลตอบแทนของลูกค้าทำนายผลตอบแทนของซัพพลายเออร์ คือข่าวเดินจากลูกค้าขึ้นไปหาซัพพลายเออร์ MD&A ของลูกค้ามักพูดถึงแผนลงทุน การลดสต็อก หรือการเปลี่ยนผู้ขาย ซึ่งเป็นรายได้ในอนาคตของซัพพลายเออร์โดยตรง นักลงทุนของซัพพลายเออร์ไม่ได้อ่าน 10-K ของลูกค้า ราคาจึงปรับช้า และช่องว่างปิดเมื่อรายได้ของซัพพลายเออร์ในไตรมาสต่อๆ ไปออกมา
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ตัวแปรข้อความที่ส่งจากลูกค้าไปหาซัพพลายเออร์ (สร้างแบบ net_pc ของ Yilki แต่กลับทิศ) ทำนายผลตอบแทน 12 เดือนของซัพพลายเออร์ และแรงกว่าในซัพพลายเออร์ที่รายได้พึ่งลูกค้ารายใหญ่ในสัดส่วนสูง
  2. ตัวแปรนี้ทำนาย revenue surprise ของซัพพลายเออร์ในสี่ไตรมาสถัดไป ซึ่งเป็นช่องทางพื้นฐาน (คำอธิบายว่าข้อความของสองบริษัทสะท้อน factor ความเสี่ยงร่วมไม่ทำนายรายได้ที่เกินคาดของซัพพลายเออร์)
  3. เมื่อใส่ทั้งสองทิศพร้อมกัน ทิศลูกค้าไปซัพพลายเออร์ยังมีนัยสำคัญ และ customer momentum จากผลตอบแทนตาม Cohen and Frazzini ไม่ได้ดูดผลของข้อความไปหมด
- **ทดสอบเล็กสุด:** สร้างเส้นลูกค้า–ซัพพลายเออร์จากการเปิดเผยลูกค้ารายใหญ่ (ลูกค้าที่มีสัดส่วนตั้งแต่ 10% ของรายได้ ตามแนว Cohen and Frazzini) ในหุ้นสหรัฐฯ ใช้ขั้นตอนของ Yilki เหมือนเดิม (FinBERT กับ 8,000 ตัวอักษรแรกของ MD&A, PCA 10 ตัว, α = 0.4) แต่ส่งจากลูกค้าไปหาซัพพลายเออร์และถ่วงน้ำหนักด้วยสัดส่วนรายได้ ไม่เลือก PC จากตัวอย่างเต็ม ให้ใช้ PC ทุกตัว หรือ PC ที่เลือกด้วยข้อมูลก่อนปีทดสอบเท่านั้น ทดสอบด้วย Fama-MacBeth รายเดือนและพอร์ต quintile เทียบทิศเดิมของ Yilki กับทิศกลับ baseline คือ customer momentum จากผลตอบแทนเดือนที่แล้วของลูกค้า
- **ข้อมูลที่ต้องใช้:** MD&A จาก 10-K ทาง SEC EDGAR (การ์ดระบุว่าฟรี ผู้ใช้ต้องดึงเอง) · ProsusAI/FinBERT จาก Hugging Face (ฟรีตามการ์ด) · รายชื่อลูกค้ารายใหญ่และสัดส่วนรายได้ ยังต้องหาแหล่ง หรือดึงจากข้อความ 10-K ด้วย LLM · ราคารายเดือน (Yilki ใช้ Yahoo Finance ซึ่งฟรี แต่ environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง) · รายได้รายไตรมาส ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - Pinchuk (2023) พบว่า customer momentum อ่อนลงและเสียนัยสำคัญหลังปี 2004 ทิศลูกค้าไปซัพพลายเออร์แบบข้อความยังเห็นในช่วง 2011–2025 ไหม (ที่มา: การ์ด Pinchuk ส่วนทำอะไร)
  - Yilki เลือก pc_5 จากนัยสำคัญในตัวอย่างเต็ม ถ้าเลือก PC ด้วยข้อมูลก่อนปีทดสอบเท่านั้น ทั้งทิศเดิมและทิศกลับยังเห็นผลไหม (ที่มา: การ์ด Yilki, Section 4.3)
  - กราฟของ Yilki มี 48 โหนด 51 เส้น ส่วนซัพพลายเออร์ที่เปิดเผยลูกค้ารายใหญ่ในหุ้นสหรัฐฯ มีมากกว่านั้นมาก ผลจากกราฟที่ใหญ่ขึ้นยังเหมือนเดิมไหม (ที่มา: การ์ด Yilki, Section 3.4)
  - ใน 255 บริษัทของ Yilki บริษัทที่ไม่มีซัพพลายเออร์ในกราฟใช้ embedding เดิม net_pc_5 จึงต่างจาก pc_5 เฉพาะบริษัทส่วนน้อย ผลที่ net_pc_5 ชนะ pc_5 มาจากบริษัทกี่ตัว และถ้าดูเฉพาะบริษัทที่มีเส้นในกราฟ ผลเป็นอย่างไร (ที่มา: การ์ด Yilki, Section 3.4 และ 4.4)
  - ลูกค้ากับซัพพลายเออร์ยื่น 10-K คนละวัน ต้องใช้วันยื่นของฝ่ายที่ยื่นทีหลังเป็นจุดเริ่มวัดผล เพื่อไม่ใช้ข้อมูลที่ยังไม่มี ณ วันนั้น
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-yilki-supply-chain-text-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนทำอะไรของการ์ด 2008-cohen-economic-links.md
- **บทเรียนและไอเดียลูก:** –

### I-068

**นาฬิกาของความสนใจที่จำกัด: วัดการปรับราคาของลูกค้ารายวันหลังวันยื่น 10-K ของซัพพลายเออร์ แยกตามนักวิเคราะห์ร่วมและระยะห่างในกราฟ**

- **ที่มา:** [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/cards/2026-yilki-supply-chain-text-embeddings.md), [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า, รวมสองงาน
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Yilki ผูก 10-K กับผลตอบแทน 12 เดือนถัดไป ตัวแปรจึงเปลี่ยนปีละครั้ง และไม่ได้บอกว่าราคาของลูกค้าปรับเมื่อไร ถ้ากลไกคือความสนใจที่จำกัด ข้อมูลเริ่มมีในวันที่ซัพพลายเออร์ยื่น 10-K นักลงทุนของลูกค้าที่ไม่ได้อ่านเอกสารของซัพพลายเออร์จะปรับราคาทีละน้อยในหลายสัปดาห์หลังวันนั้น นักวิเคราะห์ที่วิเคราะห์ทั้งซัพพลายเออร์และลูกค้าคือผู้ที่ปิดช่องว่างได้เร็ว คู่ที่มีนักวิเคราะห์ร่วมตามนิยามของ Ali จึงควรปรับเร็ว และลูกค้าที่ห่างจากซัพพลายเออร์สองขั้นในกราฟควรปรับช้ากว่าลูกค้าที่ห่างขั้นเดียว
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนผิดปกติสะสมของลูกค้า ที่แบ่งกลุ่มตามตัวแปรข้อความของซัพพลายเออร์ เริ่มแยกกันหลังวันยื่น 10-K ของซัพพลายเออร์ ไม่ใช่ก่อน (ถ้าเป็นความเสี่ยงร่วมที่ทั้งสองบริษัทสะท้อนจากข้อมูลสาธารณะเดียวกัน ราคาจะแยกตั้งแต่ก่อนวันยื่น)
  2. การแยกเกิดช้ากว่าและนานกว่าในคู่ที่ไม่มีนักวิเคราะห์ร่วม เทียบกับคู่ที่มี
  3. ลูกค้าที่ห่างสองขั้น (ลูกค้าของลูกค้าของซัพพลายเออร์) แยกช้ากว่าลูกค้าที่ห่างขั้นเดียว
- **ทดสอบเล็กสุด:** ใช้ตัวแปรข้อความของซัพพลายเออร์แบบ Yilki (PC ที่เลือกด้วยข้อมูลก่อนปีทดสอบ) กับกราฟซัพพลายเชนที่สร้างได้ ทำ event study รายวันโดยให้วันที่ 0 คือวันที่ SEC รับ 10-K ของซัพพลายเออร์ แบ่งลูกค้าเป็นสามกลุ่มตามตัวแปรข้อความของซัพพลายเออร์ วัดผลตอบแทนผิดปกติสะสมตั้งแต่วันที่ −20 ถึง +120 แยกตามว่ามีนักวิเคราะห์ร่วมหรือไม่ และตามระยะห่างในกราฟหนึ่งหรือสองขั้น baseline คือวันที่ 0 ที่สุ่มเลือกในปีเดียวกัน
- **ข้อมูลที่ต้องใช้:** วันที่ SEC รับ 10-K และ MD&A จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึงเอง) · ProsusAI/FinBERT (ฟรีตามการ์ด) · ผลตอบแทนรายวัน ยังต้องหาแหล่ง (Yilki ใช้ราคารายเดือนจาก Yahoo) · ข้อมูลนักวิเคราะห์รายบริษัท ยังต้องหาแหล่ง · กราฟซัพพลายเชน ต้องสร้างเอง เพราะกราฟของ Yilki ไม่ได้เผยแพร่
- **คำถามตอนทดสอบ:**
  - กราฟของ Yilki มีเพียง 48 โหนดและไม่ได้แนบรายการเส้น คู่ที่ห่างสองขั้นมีพอสำหรับ event study ไหม หรือต้องสร้างกราฟที่ใหญ่ขึ้นก่อน (ที่มา: การ์ด Yilki, Section 3.4)
  - ในบางปีลูกค้ายื่น 10-K ก่อนซัพพลายเออร์ และข้อความของลูกค้าเองอาจสะท้อนเรื่องเดียวกันไปแล้ว ควรแยกคู่ตามลำดับวันยื่นไหม
  - Yilki ใช้ตัวควบคุมจากราคาล้วนเพราะไม่ได้ใช้ Compustat ถ้าเพิ่ม book-to-market และ profitability ผลรายวันรอบวันยื่นยังอยู่ไหม (ที่มา: การ์ด Yilki, Section 3.3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-yilki-supply-chain-text-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับนิยามเส้นนักวิเคราะห์ร่วมจากส่วนทำอะไรของการ์ด 2020-ali-shared-analyst-coverage.md
- **บทเรียนและไอเดียลูก:** –

### I-069

**ตลาดไทย: ส่งต่อข้อความจาก 56-1 One Report ตามเส้นรายการระหว่างกันในกลุ่มบริษัทเดียวกัน**

- **ที่มา:** [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/cards/2026-yilki-supply-chain-text-embeddings.md), ความรู้ทั่วไปของผู้ช่วยเรื่อง 56-1 One Report (ส่วนรายการระหว่างกันและโครงสร้างผู้ถือหุ้น) และโมเดลภาษาไทย ต้องตรวจกับแหล่งทางการ
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** ในตลาดไทย ความสัมพันธ์ทางธุรกิจที่แน่นที่สุดหลายเส้นอยู่ในกลุ่มบริษัทเดียวกัน เช่น บริษัทแม่กับบริษัทลูกที่จดทะเบียน หรือบริษัทในกลุ่มที่ขายวัตถุดิบหรือบริการให้กัน รายการเหล่านี้เปิดเผยใน 56-1 One Report ส่วนรายการระหว่างกันและโครงสร้างผู้ถือหุ้น นักลงทุนส่วนใหญ่ติดตามบริษัทแม่หรือบริษัทเด่นของกลุ่ม ส่วนบริษัทในกลุ่มที่มีนักวิเคราะห์น้อยถูกปรับราคาช้า เมื่อคำอธิบายของฝ่ายจัดการของบริษัทต้นทางส่งสัญญาณว่าธุรกิจเปลี่ยน ราคาของบริษัทปลายทางที่พึ่งรายการนั้นจะไล่ตามในเดือนต่อๆ มา
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ตัวแปรข้อความที่ส่งตามเส้นในกลุ่ม (สร้างแบบ net_pc ของ Yilki) ทำนายผลตอบแทน 12 เดือนของบริษัทปลายทางได้ เมื่อคุมตัวแปรข้อความของบริษัทเองแล้ว
  2. ผลแรงกว่าในบริษัทปลายทางที่รายการระหว่างกันเป็นสัดส่วนสูงของรายได้ และในบริษัทที่ไม่มีนักวิเคราะห์ติดตาม
  3. เส้นในกลุ่มที่ข้ามหมวดอุตสาหกรรมของตลาดก็ยังให้ผล (คำอธิบายว่าเป็นการเคลื่อนไหวร่วมของหมวดอุตสาหกรรมไม่ทำนายผลข้ามหมวด)
- **ทดสอบเล็กสุด:** เลือกกลุ่มบริษัทไทยที่มีบริษัทจดทะเบียนอย่างน้อยสามแห่ง ให้ LLM อ่านส่วนรายการระหว่างกันและโครงสร้างผู้ถือหุ้นใน 56-1 One Report แล้วสร้างเส้นมีทิศพร้อมน้ำหนักเท่ากับสัดส่วนรายการต่อรายได้ของบริษัทปลายทาง ทำ embedding ของส่วนคำอธิบายและการวิเคราะห์ของฝ่ายจัดการด้วยโมเดลที่อ่านภาษาไทยได้ ทำ PCA แล้วส่งต่อด้วย α = 0.4 ตาม Yilki โดยกำหนด PC ไว้ก่อนหรือใช้ทุกตัว ทดสอบด้วยพอร์ตแบ่งสามกลุ่มรายเดือน เริ่มเดือนหลังวันเผยแพร่รายงาน และ regression รายเดือน baseline คือตัวแปรข้อความของบริษัทเองอย่างเดียว
- **ข้อมูลที่ต้องใช้:** 56-1 One Report ของบริษัทจดทะเบียนไทย ซึ่งตลาดหลักทรัพย์ฯ และสำนักงาน ก.ล.ต. เผยแพร่ แต่ยังต้องหาแหล่งที่ดึงเป็นชุดได้ · โมเดล embedding ที่อ่านภาษาไทยได้ เช่น โมเดล multilingual หรือ WangchanBERTa ยังต้องเลือกและตรวจ · LLM API สำหรับดึงรายการระหว่างกัน · ราคารายเดือนหุ้นไทย ยังต้องหาแหล่ง (ผู้ใช้ต้องดึงเอง)
- **คำถามตอนทดสอบ:**
  - FinBERT ที่ Yilki ใช้ฝึกกับข้อความการเงินภาษาอังกฤษ โมเดลภาษาไทยหรือ multilingual จับเนื้อหาของรายงานไทยได้ใกล้เคียงไหม ถ้าใช้ฉบับภาษาอังกฤษที่บางบริษัทมีแทน ผลต่างกันไหม (ที่มา: การ์ด Yilki, Section 4.2)
  - เส้นในกลุ่มบริษัทไทยที่รายการระหว่างกันมีขนาดพอมีกี่เส้น พอสำหรับการทดสอบรายเดือนไหม (Yilki ใช้ 51 เส้นและ 155 เดือน, Section 3.4 และ 4.5)
  - หุ้นในกลุ่มเดียวกันอาจขยับพร้อมกันเพราะผู้ถือหุ้นใหญ่คนเดียวกันซื้อขาย ไม่ใช่เพราะข้อมูลธุรกิจ ถ้าคุมผลตอบแทนเดือนที่แล้วของบริษัทแม่แล้วผลยังอยู่ไหม
  - รายงานประจำปีออกหลังสิ้นปีบัญชีหลายเดือน ข้อมูลในรายงานถูกเปิดเผยไปแล้วในงบรายไตรมาสหรือไม่
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-yilki-supply-chain-text-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-070

**แทน PC ที่ไม่มีชื่อด้วยตัววัดที่นิยามไว้ก่อน: ให้ LLM ให้คะแนนแรงกดดันฝั่งอุปทานใน MD&A ของซัพพลายเออร์ แล้ววัดผลที่อัตรากำไรของลูกค้า**

- **ที่มา:** [Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability](papers/cards/2026-yilki-supply-chain-text-embeddings.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q4, Q1
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Yilki เลือก pc_5 จากนัยสำคัญในตัวอย่างเต็ม จึงยังไม่รู้ว่า pc_5 วัดอะไร และไม่รู้ว่าผลมาจากการเลือกหรือไม่ ถ้ากลไกคือข่าวจากซัพพลายเออร์เดินไปหาลูกค้าช้า สิ่งที่ควรเดินไปคือเรื่องที่กระทบต้นทุนของลูกค้า เช่น ซัพพลายเออร์เขียนว่ากำลังการผลิตตึง ต้นทุนวัตถุดิบขึ้น การส่งของล่าช้า หรือจะขึ้นราคา ลูกค้าต้องรับต้นทุนนี้ในไตรมาสต่อๆ ไป แต่นักลงทุนของลูกค้าไม่ได้อ่าน MD&A ของซัพพลายเออร์ ช่องว่างปิดเมื่ออัตรากำไรขั้นต้นของลูกค้าลดลงในงบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ลูกค้าของซัพพลายเออร์ที่คะแนนแรงกดดันฝั่งอุปทานสูงมีอัตรากำไรขั้นต้นลดลงในสองถึงสี่ไตรมาสถัดไป เทียบกับลูกค้าของซัพพลายเออร์ที่คะแนนต่ำ
  2. ลูกค้าเหล่านั้นให้ผลตอบแทนต่ำกว่าในช่วง 12 เดือนหลังวันยื่น 10-K ของซัพพลายเออร์ และผลแรงกว่าเมื่อหาซัพพลายเออร์ทดแทนได้ยาก (input specificity สูงตามน้ำหนักเส้นแบบ Barrot and Sauvagnat)
  3. ถ้า pc_5 ของ Yilki วัดกลไกเดียวกัน pc_5 จะสัมพันธ์กับคะแนนนี้ และเมื่อใส่ทั้งสองตัว คะแนนที่นิยามไว้ก่อนจะดูดผลของ pc_5 ไป (ถ้าผลของ pc_5 มาจากการเลือกในตัวอย่างเต็ม จะไม่เห็นความสัมพันธ์นี้)
- **ทดสอบเล็กสุด:** เขียน prompt ให้คะแนน 0–4 ไว้ก่อนดูผล สำหรับสี่เรื่อง: กำลังการผลิตตึง ต้นทุนวัตถุดิบขึ้น การส่งของล่าช้า และการขึ้นราคาที่ประกาศ ให้ LLM อ่าน MD&A ของซัพพลายเออร์ทั้ง 8,000 ตัวอักษรแรกตาม Yilki และทั้งส่วนเพื่อเทียบ ส่งคะแนนไปหาลูกค้าตามเส้นซัพพลายเชนด้วย α = 0.4 แล้ววัดสองอย่าง: การเปลี่ยนแปลงของอัตรากำไรขั้นต้นของลูกค้าในสี่ไตรมาสถัดไป และผลตอบแทนรายเดือน 12 เดือนด้วยพอร์ตแบ่งสามกลุ่มและ Fama-MacBeth baseline คือ pc_5 ตาม Yilki และคะแนนจาก MD&A ของลูกค้าเอง
- **ข้อมูลที่ต้องใช้:** MD&A จาก SEC EDGAR (ฟรีตามการ์ด ผู้ใช้ต้องดึงเอง) · LLM API สำหรับให้คะแนน ยังต้องเลือก · กราฟซัพพลายเชน ต้องสร้างเอง เพราะกราฟของ Yilki ไม่ได้เผยแพร่ · อัตรากำไรขั้นต้นรายไตรมาส ยังต้องหาแหล่ง · ราคารายเดือน (Yilki ใช้ Yahoo ซึ่งฟรี ผู้ใช้ต้องดึงเอง)
- **คำถามตอนทดสอบ:**
  - LLM ที่ให้คะแนนข้อความในช่วงก่อน training cutoff อาจรู้ว่าบริษัทไหนเจอปัญหาอุปทานจริงทีหลัง การทดสอบ Lookahead Propensity ของ Gao (2026) ใช้ตรวจคะแนนนี้ได้ไหม (ที่มา: การ์ด Gao ส่วนทำอะไร และ [I-006](#i-006))
  - Yilki เก็บเฉพาะ 8,000 ตัวอักษรแรกของ MD&A ส่วนที่พูดถึงต้นทุนและอุปทานอยู่ในช่วงนั้นไหม ถ้าใช้ทั้งส่วน คะแนนเปลี่ยนไหม (ที่มา: การ์ด Yilki, Section 3.2)
  - ปัญหาอุปทานทั่วโลกช่วง 2021–2022 อาจทำให้ผลกระจุกในสองปีนั้น ผลยังเห็นไหมเมื่อตัดสองปีนั้นออก
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-yilki-supply-chain-text-embeddings.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-071

**เส้นลบในกราฟ residual ของ Zhu: คู่แข่งจริงหรือผลข้างเคียงของการตัด eigenmode และใช้เทรดข่าวงบที่ส่งไปหาเพื่อนขั้วลบ**

- **ที่มา:** [Graph-Informed Deep Factor Model for Statistical Arbitrage](papers/cards/2026-zhu-graph-informed-deep-factor.md), [Cross-Stock Predictability via LLM-Augmented Semantic Networks](papers/cards/2026-huang-llm-semantic-networks.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q1, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** กราฟ FADE เก็บเครื่องหมายของ residual correlation ไว้ เส้นลบคือคู่ที่เดินสวนกันหลังตัดปัจจัยหลักออก ความสัมพันธ์ทางธุรกิจที่ทำให้เดินสวนกันคือการแย่งส่วนแบ่งตลาด เมื่อบริษัทหนึ่งได้ลูกค้า อีกบริษัทเสีย ซึ่งตรงกับเหตุผลที่ Huang ตัดเส้นคู่แข่งออกจากการเทรด spread ถ้าเส้นลบเป็นคู่แข่งจริง ข่าวงบของบริษัทหนึ่งมีข้อมูลเรื่องส่วนแบ่งของอีกบริษัท นักลงทุนของอีกบริษัทที่ไม่ได้ติดตามคู่แข่งใกล้ชิดปรับราคาช้า และช่องว่างปิดเมื่ออีกบริษัทประกาศงบของตัวเอง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เส้นลบที่อยู่ติดกันหลายปีได้ป้าย competitor หรือ substitute จาก LLM ตามวิธีของ Huang ในสัดส่วนสูงกว่าเส้นบวก และสูงกว่าคู่สุ่มในอุตสาหกรรมเดียวกัน
  2. หลังบริษัท A ประกาศงบที่ผลตอบแทนผิดปกติวันที่ 0–1 สูง เพื่อนขั้วลบของ A มีผลตอบแทนผิดปกติติดลบในวันที่ 2–20 ส่วนเพื่อนขั้วบวกขยับไปทางเดียวกับ A
  3. ถ้าเส้นลบเป็นผลข้างเคียงทางสถิติของการตัด eigenmode เส้นลบจะไม่ติดอยู่ข้ามปีและไม่ตรงกับป้ายคู่แข่ง ข้อนี้แยกคำอธิบายทางสถิติออกจากคำอธิบายทางธุรกิจ
- **ทดสอบเล็กสุด:** สร้างกราฟ FADE ตามสูตรของ Zhu (EWMA Spearman ครึ่งชีวิต 60 วัน หน้าต่าง 252 วัน Ledoit–Wolf ตัด eigenmode อย่างน้อย 5 ตัว เก็บเพื่อนบ้าน 20 ตัวพร้อมเครื่องหมาย) ณ สิ้นปีของทุกปีในหุ้น S&P 500 แยกเส้นเป็นสามกลุ่ม: เส้นลบที่อยู่ติดกันอย่างน้อยสองปี เส้นลบที่เกิดปีเดียว และเส้นบวก ให้ LLM ติดป้ายตาม prompt ของ Huang (ปิดชื่อบริษัท) กับตัวอย่างสุ่มของแต่ละกลุ่ม แล้วเทียบสัดส่วนป้าย จากนั้นทำ event study รอบวันประกาศงบ วัดผลตอบแทนผิดปกติสะสมวันที่ 2–20 ของเพื่อนขั้วลบและขั้วบวก แบ่งตาม quintile ของผลตอบแทนวันที่ 0–1 ของผู้ประกาศ baseline คือคู่สุ่มในอุตสาหกรรมเดียวกัน
- **ข้อมูลที่ต้องใช้:** ผลตอบแทนรายวันของ S&P 500 แบบสมาชิกตามเวลาจริง (Zhu ใช้ CRSP ซึ่งต้องซื้อ) · 10-K จาก SEC EDGAR (การ์ด Huang ระบุว่าฟรี ผู้ใช้ต้องดึงเอง) · LLM API (Huang ใช้ DeepSeek-Chat ราคาต่ำ) · วันประกาศงบ ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - Zhu เตือนว่าเส้นในกราฟ do not, by themselves, imply convergence, divergence, cointegration, or predictive lead–lag relationships ทิศของผลหลังข่าวงบจึงต้องทดสอบทั้งหมด ไม่ใช่สมมติจากเครื่องหมายของเส้น (ที่มา: การ์ด Zhu หน้า 7)
  - การตัด eigenmode หลายตัวทำให้ residual correlation เฉลี่ยติดลบเล็กน้อยได้เองหรือไม่ ควรเทียบเส้นลบกับกราฟที่สร้างจากผลตอบแทนที่สุ่มสลับวันเพื่อหาเกณฑ์ไหม
  - ต่อยอดจาก [I-003](#i-003) (ให้ประเภทเส้นกำหนดทิศการเทรด): ถ้าเส้นลบตรงกับคู่แข่งจริง เครื่องหมายของ residual correlation ใช้แทนป้ายจาก LLM ได้ไหม ซึ่งจะถูกกว่าและไม่มีปัญหาความจำของ LLM
  - ข่าวงบที่กระทบทั้งอุตสาหกรรมทำให้เพื่อนทุกตัวขยับทางเดียวกัน ควรแยกวันที่ผู้ประกาศหลายรายในอุตสาหกรรมมี surprise ทางเดียวกันออกไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-zhu-graph-informed-deep-factor.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับวิธีให้ป้ายของการ์ด 2026-huang-llm-semantic-networks.md และต่อยอดจาก [I-003](#i-003)
- **บทเรียนและไอเดียลูก:** –

### I-072

**ความหนาแน่นของกราฟ residual ภายในธีม เป็นตัววัดความแออัดของเงินที่ไล่ธีม และทำนายการกลับตัวรายเดือนของทั้งธีม**

- **ที่มา:** [Graph-Informed Deep Factor Model for Statistical Arbitrage](papers/cards/2026-zhu-graph-informed-deep-factor.md), Barberis, Shleifer และ Wurgler (2005, Journal of Financial Economics) เรื่อง Comovement เป็นที่มาของกลไก habitat (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2
- **ตลาด:** [[us-equity]], [[thai-equity]]
- **กลไกที่สมมติ:** กราฟ FADE วัดว่าหุ้นไหนยังขยับด้วยกันหลังตัดปัจจัยหลัก ซึ่ง Zhu ใช้ปรับ loading ของ factor รายวัน แต่ความหนาแน่นของเส้นภายในกลุ่มหุ้นที่เพิ่มขึ้นเร็ว อาจบอกว่ามีคนกลุ่มหนึ่งซื้อขายหุ้นเหล่านั้นเป็นตะกร้าเดียวกัน เช่น รายย่อยที่ไล่ธีมรถไฟฟ้าหรือ data center กองทุนธีม หรือ ETF ธีม เมื่อเงินไหลเข้าเป็นตะกร้า หุ้นในธีมขยับร่วมกันเกินพื้นฐานตามแนวคิด habitat ของ Barberis, Shleifer และ Wurgler ราคาจึงถูกดันเกินจริง และกลับตัวเมื่อเงินชุดนั้นหยุดไหลเข้าหรือไหลออก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. กลุ่มหุ้นที่ความหนาแน่นของเส้นบวกภายในกลุ่มเพิ่มขึ้นมากที่สุดในสามเดือนที่ผ่านมา ให้ผลตอบแทนต่ำกว่ากลุ่มอื่นในสามถึงหกเดือนถัดไป
  2. ผลในข้อ 1 อยู่เฉพาะกลุ่มที่ความหนาแน่นเพิ่มพร้อม turnover ที่เพิ่ม (หรือสัดส่วนการซื้อขายของรายย่อยที่เพิ่มในตลาดไทย) ส่วนกลุ่มที่ความหนาแน่นเพิ่มโดย turnover ไม่เพิ่มไม่กลับตัว (คำอธิบายว่าความหนาแน่นเพิ่มเพราะข่าวพื้นฐานร่วมไม่ทำนายการกลับตัว และไม่ทำนายบทบาทของ turnover)
  3. ก่อนการกลับตัว ความหนาแน่นขึ้นถึงจุดสูงสุดแล้วเริ่มลด ขณะที่ราคาของกลุ่มยังสูง
- **ทดสอบเล็กสุด:** สร้างกราฟ FADE รายเดือนตามสูตรของ Zhu ในหุ้นไทยที่มีสภาพคล่อง (หรือหุ้นสหรัฐฯ) จัดกลุ่มหุ้นด้วยการแบ่ง community บนกราฟ ณ ต้นช่วง หรือใช้ธีมที่กำหนดรายชื่อหุ้นไว้ล่วงหน้า คำนวณความหนาแน่นของเส้นบวกภายในกลุ่มและการเปลี่ยนแปลงสามเดือน ทุกเดือนแบ่งกลุ่มเป็นสามส่วนตามการเปลี่ยนแปลงของความหนาแน่น แล้วแยกตาม turnover ที่เปลี่ยน วัดผลตอบแทนเทียบตลาดของกลุ่มในเดือนที่ 1–6 ไม่ปรับพารามิเตอร์ของกราฟ baseline คือการเรียงด้วยผลตอบแทนสามเดือนที่ผ่านมาของกลุ่มเอง (momentum ของกลุ่ม)
- **ข้อมูลที่ต้องใช้:** ราคาและปริมาณซื้อขายรายวัน (Zhu ใช้ CRSP ซึ่งต้องซื้อ สำหรับหุ้นไทยยังต้องหาแหล่ง ผู้ใช้ต้องดึงเอง) · มูลค่าซื้อขายแยกตามประเภทนักลงทุนของตลาดไทย ยังต้องหาแหล่ง · รายชื่อหุ้นในธีม ยังต้องหาแหล่งหรือกำหนดเอง
- **คำถามตอนทดสอบ:**
  - ต่างจาก [I-004](#i-004) ตรงที่ใช้ความหนาแน่นของกราฟวัดความแออัดของทั้งกลุ่ม ไม่ใช่เทรดคู่ด้วยการถือที่นานขึ้น ถ้าใช้กราฟชุดเดียวกัน ทดสอบสองไอเดียพร้อมกันได้ไหม
  - Da et al. (2017) พบว่า turnover ของ ETF ทำให้หุ้นในตะกร้าเคลื่อนไหวร่วมกันเกินจริงและกลับตัวใน 1–2 วัน ความหนาแน่นที่เพิ่มมาจาก ETF ธีมหรือจากรายย่อย และกรอบเวลาของการกลับตัวต่างกันไหม (ที่มา: การ์ด Da ส่วนทำอะไร)
  - การกลับตัวของธีมอาจเป็นแค่ momentum ของกลุ่มที่กลับทิศ ถ้าคุม momentum ของกลุ่มแล้วผลยังอยู่ไหม
  - ธีมที่แออัดในตลาดไทยมีไม่กี่ธีมต่อปี ตัวอย่างจะพอไหม หรือต้องรวมหลายตลาด
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-zhu-graph-informed-deep-factor.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-073

**อย่าให้ factor กินแหล่งกำไร: กราฟแบบไหนควรอยู่ใน loading ระหว่างกราฟราคา กราฟการถือร่วม และกราฟนักวิเคราะห์ร่วม**

- **ที่มา:** [Graph-Informed Deep Factor Model for Statistical Arbitrage](papers/cards/2026-zhu-graph-informed-deep-factor.md), [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Shared Analyst Coverage: Unifying Momentum Spillover Effects](papers/cards/2020-ali-shared-analyst-coverage.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน
- **คำถาม:** Q1, Q2, Q4
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Zhu ใส่กราฟเข้าไปตอนสร้าง loading ทำให้การเคลื่อนไหวร่วมกับเพื่อนในกราฟถูกดูดเข้า factor และไม่อยู่ใน residual ส่วนกำไรแบบ Avellaneda–Lee มาจาก residual ที่กลับตัว ถ้ากราฟเป็นการถือร่วมของกองทุน ซึ่ง Anton and Polk พบว่าทำให้หุ้นถูกดันไปด้วยกันแล้วกลับตัว factor จะดูดส่วนที่จะกลับตัวออกจาก residual และกำไรส่วนนั้นหาย แต่ถ้ากราฟเป็นนักวิเคราะห์ร่วม ซึ่ง Ali พบว่าทำให้ข่าวเดินต่อเนื่องแบบ momentum factor จะดูดส่วนที่ไปต่อออก residual ที่เหลือจึงกลับตัวชัดขึ้น สองงานนี้ชี้คนละทาง จึงทำนายได้ว่าการเลือกกราฟให้ผลต่างกันอย่างมีทิศทาง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. residual จากโมเดลที่ใช้กราฟนักวิเคราะห์ร่วมให้กำไรจาก s-score สูงกว่าโมเดลที่ใช้กราฟราคา และโมเดลที่ใช้กราฟการถือร่วมให้ต่ำที่สุด
  2. ส่วนที่โมเดลกราฟการถือร่วมดูดออกจาก residual (ผลต่างของ residual ระหว่างโมเดลนั้นกับโมเดลที่ไม่มีกราฟ) กลับตัวเองในวันถัดๆ ไป ถ้าเทรดส่วนนี้แยกจะได้กำไรคืนมา (ถ้าความต่างระหว่างกราฟเป็นแค่ noise จะไม่เห็นลำดับในข้อ 1 และส่วนที่ถูกดูดจะไม่กลับตัว)
  3. ลำดับในข้อ 1 ชัดขึ้นในช่วงที่เงินไหลเข้าออกกองทุนรวมมาก
- **ทดสอบเล็กสุด:** รอบแรกไม่ต้องใช้ deep model ใช้ factor model เชิงเส้นแทน: ผลตอบแทนรายวันหักปัจจัยหลัก K ตัวจาก PCA แล้วหักค่าเฉลี่ยถ่วงน้ำหนักของผลตอบแทนเพื่อนในกราฟ G ด้วย beta ที่ประมาณจากหน้าต่าง 252 วัน ทำซ้ำสามครั้งโดยเปลี่ยน G เป็นกราฟ FADE จากราคา กราฟการถือร่วมจาก 13F ตามแนว Anton and Polk และกราฟนักวิเคราะห์ร่วมตาม Ali ใช้ top-20 เพื่อนบ้านเท่ากันทุกกราฟ เทรดด้วย s-score และกติกาเดียวกับ Zhu ในหุ้น S&P 500 รายวัน เทียบ Sharpe ก่อนต้นทุนและการกลับตัวของ residual ในวันที่ 1–5 ของสามโมเดล baseline คือโมเดลที่ไม่มีกราฟ
- **ข้อมูลที่ต้องใช้:** ผลตอบแทนรายวัน (Zhu ใช้ CRSP ซึ่งต้องซื้อ) · 13F จาก SEC EDGAR สำหรับการถือร่วม (environment นี้เข้าไม่ได้ ผู้ใช้ต้องดึงเอง และต้องหน่วงตามวันยื่นจริง) · ข้อมูลนักวิเคราะห์รายบริษัท ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - Anton and Polk ใช้การถือของกองทุนรวมเชิงรุก ส่วน 13F รวมสถาบันทุกประเภท กราฟจาก 13F ทั้งหมดยังให้ผลแบบดันแล้วกลับตัวไหม หรือต้องกรองเฉพาะกองทุนเชิงรุก (ที่มา: การ์ด Anton ส่วนทำอะไร)
  - 13F เป็นรายไตรมาสและยื่นหลังสิ้นไตรมาสหลายสัปดาห์ กราฟการถือร่วมจึงช้ากว่ากราฟราคามาก ลำดับในข้อ 1 อาจมาจากความช้าของกราฟ ไม่ใช่จากกลไก จะแยกสองอย่างนี้อย่างไร
  - Zhu รายงานว่ากราฟยก Sharpe จาก 1.59 เป็น 1.78 ใน deep model ผลต่างระหว่างกราฟในโมเดลเชิงเส้นจะบอกอะไรเกี่ยวกับ GIDF ได้แค่ไหน (ที่มา: การ์ด Zhu ส่วนทำอะไร)
  - ถ้าผลเป็นไปตามข้อ 2 กลยุทธ์ cross-stock reversal ของ [I-001](#i-001) กับ stat arb แบบ residual เป็นแหล่งกำไรเดียวกันที่ถูกแบ่งกันหรือไม่
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-zhu-graph-informed-deep-factor.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย) รวมกับส่วนทำอะไรของการ์ด 2014-anton-connected-stocks.md และ 2020-ali-shared-analyst-coverage.md
- **บทเรียนและไอเดียลูก:** –

### I-074

**เพื่อนบ้านในกราฟ residual ขยับก่อน: residual ของเพื่อนทำนายแบบตามกัน ขณะที่ residual ของตัวเองทำนายแบบกลับตัว**

- **ที่มา:** [Graph-Informed Deep Factor Model for Statistical Arbitrage](papers/cards/2026-zhu-graph-informed-deep-factor.md), Hou (2007, Review of Financial Studies) เรื่อง lead-lag ตามขนาดภายในอุตสาหกรรม ใช้เป็นคำอธิบายคู่แข่ง (ตรวจแล้วกับรายการอ้างอิงของ Cohen & Frazzini ซึ่งอ้างงานเดียวกันเป็น Hou 2006, Review of Financial Studies 20, 1113–1138)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, กลับทิศ, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q3, Q2
- **ตลาด:** [[us-equity]]
- **กลไกที่สมมติ:** Zhu เตือนว่ากราฟไม่ได้บอก lead-lag และกำไรของงานมาจากการกลับตัวของ residual ของหุ้นตัวเอง แต่ข่าวที่กระทบทั้งกลุ่มเพื่อนบ้าน ซึ่งปัจจัยหลักไม่ได้จับ มักเข้าราคาหุ้นที่สภาพคล่องสูงและมีคนติดตามมากก่อน หุ้นเพื่อนที่สภาพคล่องต่ำซึ่งนักลงทุนรู้ข่าวช้าจะตามในวันต่อมา ถ้าเป็นแบบนี้ residual ของเพื่อนเมื่อวานทำนาย residual ของเราในทิศเดียวกัน ซึ่งตรงข้ามกับสัญญาณกลับตัวจาก residual ของเราเอง การใช้สองสัญญาณร่วมกันจะไม่เทรดสวนข่าวที่ยังเข้าราคาไม่ครบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ค่าเฉลี่ยของ residual เพื่อนเมื่อวานที่ถ่วงด้วยน้ำหนักและเครื่องหมายของเส้น ทำนาย residual ของหุ้นวันนี้ในทิศเดียวกัน และแรงกว่าเมื่อหุ้นมีสภาพคล่องต่ำกว่าเพื่อน
  2. ความสัมพันธ์ยังอยู่เมื่อเว้นหนึ่งวันหรือเมื่อวัดผลตอบแทนตั้งแต่ราคาเปิดถึงราคาปิด (ถ้าเป็นผลทางเทคนิคของราคาปิดที่ไม่ได้ซื้อขายพร้อมกัน ความสัมพันธ์จะหายเมื่อเว้นวัน)
  3. หุ้นที่ residual ของตัวเองบอกให้ซื้อแต่ residual ของเพื่อนบอกให้ขาย ให้ผลตอบแทนต่ำกว่าหุ้นที่สองสัญญาณไปทางเดียวกัน
- **ทดสอบเล็กสุด:** สร้าง residual แบบเชิงเส้น (หักปัจจัยหลักจาก PCA) และกราฟ FADE ตามสูตรของ Zhu ในหุ้น S&P 500 หรือ SET100 รายวัน ทุกวันคำนวณสองตัวแปรต่อหุ้น: s-score ของตัวเอง และค่าเฉลี่ยถ่วงน้ำหนักด้วยเครื่องหมายเส้นของ residual เพื่อนเมื่อวาน ทำ Fama-MacBeth รายวันของ residual วันถัดไปบนสองตัวแปร แยกตามสภาพคล่องเทียบเพื่อน และทำซ้ำแบบเว้นหนึ่งวัน จากนั้นทำ double sort 3×3 ของสองตัวแปรเพื่อดูช่องที่ขัดกัน baseline คือ s-score อย่างเดียวตาม Zhu
- **ข้อมูลที่ต้องใช้:** ผลตอบแทนรายวันและปริมาณซื้อขาย (Zhu ใช้ CRSP ซึ่งต้องซื้อ หุ้นไทยยังต้องหาแหล่ง ผู้ใช้ต้องดึงเอง) · ราคาเปิดรายวัน ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - Zhu คำนวณสัญญาณจากราคาปิดวัน t และเข้าสถานะที่ราคาปิดเดียวกัน โดยบอกว่าเทียบเท่าการส่งคำสั่งใน closing auction หรือราว 15:50 ET ถ้าคำนวณสัญญาณจากราคา 15:50 แล้วเข้าที่ราคาปิด ผลของทั้ง s-score และสัญญาณเพื่อนเปลี่ยนไหม (ที่มา: การ์ด Zhu, Section 4.2)
  - lead-lag ระหว่างหุ้นใหญ่กับหุ้นเล็กมีอยู่แล้ว และ Pinchuk (2023) พบว่าส่วนหนึ่งของ customer momentum มาจากสิ่งนี้ เพื่อนในกราฟ residual เพิ่มอะไรเกินกว่า lead-lag ตามขนาดภายในอุตสาหกรรมไหม (ที่มา: การ์ด Pinchuk ส่วนทำอะไร)
  - ผลรายวันใหญ่พอชนะค่าธรรมเนียมรายย่อยไหม ถ้าใช้สัญญาณเพื่อนเป็นแค่ตัวกรองไม่ให้เข้าเทรดสวน แทนการเปิดสถานะใหม่ ต้นทุนที่เพิ่มจะลดลงเท่าไร
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-zhu-graph-informed-deep-factor.md ในขั้นขยาย (อ่านเฉพาะส่วนบรรยาย)
- **บทเรียนและไอเดียลูก:** –

### I-075

**SET50 futures กับดัชนี SET50 ช่วง roll: basis ที่เบี่ยงจากค่ายุติธรรมเพราะคนต้องย้ายสัญญาพร้อมกัน**

- **ที่มา:** กรอบ Steal & Swap ของผู้ใช้ (แกนตลาดและคู่สินทรัพย์), ความรู้ทั่วไปของผู้ช่วยเรื่อง SET50 index futures (ชำระราคาเป็นเงินสดที่ระดับดัชนีตอนหมดอายุ) ต้องตรวจกับเอกสารของ TFEX, ต่อยอดจาก [I-018](#i-018) ซึ่งดูวันหมดอายุ ส่วนไอเดียนี้ดูช่วง roll ก่อนหน้า
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** โครงเดิมคือ spread ของสองสินทรัพย์ที่ควรเดินด้วยกัน แต่หุ้นสองบริษัทไม่มีอะไรบังคับให้กลับ futures ของดัชนีมีสัญญาบังคับ คือสัญญาเดือนใกล้ต้องชำระราคาที่ระดับดัชนีตอนหมดอายุ ส่วนต่างระหว่าง futures กับดัชนี (basis) จึงต้องอยู่ใกล้ค่ายุติธรรม คือดอกเบี้ยหักปันผลที่คาด และเป็นศูนย์ตอนหมดอายุ ช่วงไม่กี่วันก่อนหมดอายุ ผู้ถือสถานะที่ต้องการถือต่อ เช่น คนที่ hedge พอร์ตหุ้น หรือรายย่อยที่ใช้ leverage ต้องย้ายไปสัญญาถัดไปพร้อมกันโดยไม่สนราคา แรงย้ายนี้ดัน basis ของทั้งสองสัญญาออกจากค่ายุติธรรม และหมดแรงเมื่อย้ายเสร็จ ผู้ปิดช่องว่างคือคนที่ถือตะกร้าหุ้นหรือ ETF ของ SET50 เป็นอีกขาได้ และการหมดอายุของสัญญาเอง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ส่วนเบี่ยงของ basis จากค่ายุติธรรม (basis จริงลบดอกเบี้ยหักปันผลที่คาด) กว้างขึ้นในช่วง roll และกว้างตามขนาดของ open interest ที่ต้องย้าย
  2. ทิศของส่วนเบี่ยงตรงกับฝั่งของสถานะคงค้างที่ต้องย้าย ถ้าฝั่งที่ต้องย้ายเป็น long สุทธิ สัญญาถัดไปจะแพงกว่าค่ายุติธรรม
  3. ส่วนเบี่ยงหดลงหลังย้ายเสร็จ ข้อนี้คำอธิบายเรื่องคาดปันผลผิดไม่ทำนาย เพราะถ้าเป็นเรื่องปันผล ส่วนเบี่ยงจะเปลี่ยนตอนข่าวปันผลออก ไม่ใช่ตามรอบ roll
- **ทดสอบเล็กสุด:** เก็บราคาปิดรายวันของ SET50 futures เดือนใกล้และเดือนถัดไป ดัชนี SET50 ดอกเบี้ยระยะสั้น และปันผลที่คาดของหุ้นใน SET50 คำนวณ basis ยุติธรรม แล้ววัดส่วนเบี่ยงรายวันตั้งแต่ 10 วันก่อนหมดอายุถึงวันหมดอายุ เทียบกับช่วงกลางรอบสัญญาที่ไม่มีการ roll ยังไม่ต้องสร้างกลยุทธ์ ดูแค่ว่าส่วนเบี่ยงเป็นไปตามคำทำนายทั้งสามข้อไหม
- **ข้อมูลที่ต้องใช้:** ราคา SET50 futures รายวันทั้งสองเดือนและ open interest: TFEX แหล่งย้อนหลังยังต้องหา · ดัชนี SET50 รายวัน: SET ผู้ใช้ต้องดึง (environment นี้เข้า set.or.th ไม่ได้) · ปันผลที่คาด: ประกาศปันผลของบริษัทใน SET50 ยังต้องหาแหล่ง · ดอกเบี้ยระยะสั้น: ธนาคารแห่งประเทศไทย ยังไม่ได้ตรวจการเข้าถึง
- **คำถามตอนทดสอบ:**
  - calendar spread ของ index futures มีค่ายุติธรรมจากดอกเบี้ยและปันผลระหว่างสองรอบ ถ้าคาดปันผลผิด ส่วนเบี่ยงจะไม่กลับ แยกส่วนที่มาจากการ roll ออกจากส่วนที่มาจากปันผลได้อย่างไร
  - ส่วนเบี่ยงกว้างกว่าต้นทุนของรายย่อยไหม ถ้าต้องถือตะกร้าหุ้นหรือ ETF ของ SET50 เป็นอีกขา ต้นทุนรวมของทั้งสองขาเท่าไร
  - รอบที่ตรงกับช่วงที่หุ้นใน SET50 ขึ้น XD จำนวนมาก ให้ผลต่างจากรอบอื่นไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 ตัวอย่างฝึก Steal & Swap กับผู้ใช้ (สลับแกนตลาดจากท่อ pairs)
- **บทเรียนและไอเดียลูก:** –

### I-076

**คู่หุ้นไทยกลุ่มเดียวกัน เข้าเฉพาะวันที่การปรับดัชนี MSCI มีผล แทนการเข้าทุกวันที่ z-score แตะ 2**

- **ที่มา:** กรอบ Steal & Swap ของผู้ใช้ (แกนตัวจุดชนวน), ความรู้ทั่วไปของผู้ช่วยเรื่องรอบทบทวนดัชนี MSCI และช่วงซื้อขายปิดตลาด (ATC) ของ SET ต้องตรวจกับประกาศของ MSCI และ SET
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** โครงเดิมเข้าเทรดทุกครั้งที่ z-score แตะเกณฑ์ ซึ่งปนวันที่คู่แยกเพราะข่าวกับวันที่แยกเพราะแรงซื้อขายชั่วคราว ไอเดียนี้เปลี่ยนแค่ตัวจุดชนวน คือเข้าเฉพาะเมื่อคู่แยกในวันที่การเปลี่ยนแปลงดัชนี MSCI มีผล กองทุน passive ที่อิง MSCI ต้องซื้อหรือขายหุ้นที่ถูกเพิ่ม ลด หรือเปลี่ยนน้ำหนัก ที่ราคาปิดของวันนั้นโดยไม่สนราคา ถ้าสองหุ้นในคู่ถูกเปลี่ยนน้ำหนักไม่เท่ากัน แรงนี้จะดันคู่ให้แยก ผู้ปิดช่องว่างคือคนที่รับอีกฝั่งตอนปิดตลาด แล้วทยอยปิดสถานะในวันต่อมา แรงบังคับหมดทันทีหลังวันมีผล
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่มีผล ขาที่ถูกเพิ่มน้ำหนักมากกว่าได้ผลตอบแทนดีกว่าคู่ของมันในช่วงปิดตลาด และส่วนต่างกลับบางส่วนภายใน 1–5 วัน
  2. การแยกขนาดเท่ากันในวันที่ไม่มีเหตุการณ์กลับน้อยกว่า ซึ่งเป็น baseline ของท่อเดิม
  3. การกลับมากขึ้นเมื่อปริมาณซื้อขายช่วงปิดตลาดของวันนั้นสูงเมื่อเทียบกับปกติของหุ้นตัวนั้น ข้อนี้คำอธิบายเรื่องข่าวไม่ทำนาย
- **ทดสอบเล็กสุด:** รวบรวมรายการหุ้นไทยที่ถูกเพิ่ม ลด หรือเปลี่ยนน้ำหนักในดัชนี MSCI ย้อนหลังหลายปีพร้อมวันมีผล จับคู่แต่ละตัวกับหุ้นกลุ่มเดียวกันที่ขนาดใกล้ที่สุดและไม่ถูกเปลี่ยน ทำ event study ของส่วนต่างคู่ตั้งแต่ 5 วันก่อนถึง 5 วันหลังวันมีผล เทียบกับวันสุ่มที่ไม่มีเหตุการณ์แต่ z-score ของคู่เท่ากัน ยังไม่ปรับพารามิเตอร์
- **ข้อมูลที่ต้องใช้:** รายการเปลี่ยนแปลงดัชนีและวันมีผล: ประกาศของ MSCI (ฟรี ยังไม่ได้ตรวจการเข้าถึงจาก environment นี้) · ราคาปิดและปริมาณซื้อขายช่วงปิดตลาดของหุ้นไทย: SET หรือโปรแกรมของโบรกเกอร์ ผู้ใช้ต้องดึง · กลุ่มอุตสาหกรรมของหุ้นไทย: SET
- **คำถามตอนทดสอบ:**
  - ประกาศออกก่อนวันมีผลหลายวัน คนที่เร็วกว่าอาจซื้อดักไว้ก่อน แรงดันจึงอาจเกิดตั้งแต่วันประกาศ ส่วนต่างขยับมากที่สุดวันไหน
  - จำนวนเหตุการณ์ในหุ้นไทยต่อปีพอให้ทดสอบไหม ถ้าไม่พอ รวมการปรับ SET50 หรือ SET100 และดัชนี FTSE ได้ไหม
  - ส่วนต่างที่กลับใน 1–5 วันใหญ่กว่าค่าธรรมเนียมและ tick ของรายย่อยไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 ตัวอย่างฝึก Steal & Swap กับผู้ใช้ (สลับแกนตัวจุดชนวนจากท่อ pairs)
- **บทเรียนและไอเดียลูก:** –

### I-077

**ถือขา short ผ่าน single stock futures แทนการยืมหุ้น แล้วใช้ส่วนลดของ futures เป็นตัวบอกหุ้นที่ยืมยาก**

- **ที่มา:** กรอบ Steal & Swap ของผู้ใช้ (แกนเครื่องมือเทรด), ความรู้ทั่วไปของผู้ช่วยเรื่อง single stock futures ใน TFEX และการยืมหุ้น (SBL) ในไทย ต้องตรวจกับเอกสารของ TFEX และ SET, Miller (1977, Journal of Finance) เรื่องความเห็นต่างกับข้อจำกัดการขาย short (จากความจำของผู้ช่วย ยังไม่ได้ตรวจ)
- **ตัวช่วยคิดที่ใช้:** สลับเครื่องมือ, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q3
- **ตลาด:** [[thai-equity]]
- **กลไกที่สมมติ:** โครงเดิมต้องขาย short ขาหนึ่ง ซึ่งรายย่อยในไทยยืมหุ้นได้จำกัดและมีต้นทุน ถ้าเปลี่ยนไปถือขานั้นด้วย single stock futures ต้นทุนจะเปลี่ยนเป็นค่าธรรมเนียมของ TFEX ส่วนต่างราคาเสนอซื้อขาย และการย้ายสัญญาทุกรอบ และได้ข้อมูลใหม่ติดมาด้วย ราคา futures ที่ยุติธรรมเท่ากับราคาหุ้นบวกดอกเบี้ยหักปันผลที่คาด ถ้า futures ซื้อขายต่ำกว่านั้นมาก ส่วนลดที่เหลือสะท้อนต้นทุนของการขาย short ผ่านหุ้น ในหุ้นที่ยืมยาก คนที่มองลบขาย short ไม่ได้ ราคาจึงสะท้อนแต่คนที่มองบวก และสูงเกินไปจนกว่าข่าวจะทำให้คนที่มองบวกเปลี่ยนใจ ไอเดียนี้จึงมีสองส่วน คือถือขา short ด้วย futures และใช้ส่วนลดเลือกว่าขาไหนควร short
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ส่วนลดของ futures ที่เกินดอกเบี้ยหักปันผล กระจุกในหุ้นที่ free float น้อย หรือรายย่อยถือมาก
  2. หุ้นที่ส่วนลดสูงได้ผลตอบแทนต่ำกว่าหุ้นกลุ่มเดียวกันในเดือนถัดไป
  3. ส่วนลดแคบลงหลังราคาหุ้นลดลงแรง เพราะความต้องการยืมหุ้นลดลง ข้อนี้คำอธิบายเรื่องคาดปันผลผิดไม่ทำนาย
- **ทดสอบเล็กสุด:** เก็บราคาที่ใช้ชำระรายวันของ single stock futures เดือนใกล้ และราคาหุ้นอ้างอิงทุกตัวที่มี futures คำนวณส่วนลดเกินค่ายุติธรรมเป็นรายเดือน โดยใช้ดอกเบี้ยระยะสั้นและปันผลที่ประกาศแล้ว แบ่งหุ้นเป็นห้ากลุ่มตามส่วนลด แล้วดูผลตอบแทนเทียบหุ้นกลุ่มอุตสาหกรรมเดียวกันในเดือนถัดไป พร้อมนับต้นทุนจริงของการถือขา short ผ่าน futures เทียบกับการยืมหุ้น
- **ข้อมูลที่ต้องใช้:** ราคารายวันของ single stock futures: TFEX แหล่งย้อนหลังยังต้องหา · ราคาหุ้นไทยรายวันและกลุ่มอุตสาหกรรม: SET ผู้ใช้ต้องดึง · ปันผลที่ประกาศและวัน XD: SET ยังต้องหาแหล่ง · ดอกเบี้ยระยะสั้น: ธนาคารแห่งประเทศไทย ยังไม่ได้ตรวจการเข้าถึง · ค่าธรรมเนียมยืมหุ้นของโบรกเกอร์ที่ผู้ใช้ใช้: ผู้ใช้ดูได้เอง
- **คำถามตอนทดสอบ:**
  - หุ้นปันผลสูงมีส่วนลดจากปันผลที่ยังไม่ประกาศ ถ้าคาดปันผลผิด ส่วนลดจะดูเหมือนยืมยาก แยกสองส่วนนี้อย่างไร เช่น ดูเฉพาะสัญญาที่ไม่มีวัน XD อยู่ในอายุสัญญา
  - futures บางตัวซื้อขายบาง ราคาปิดอาจไม่สะท้อนราคาจริง ราคาที่ใช้ชำระรายวันแก้ปัญหานี้ได้แค่ไหน
  - สำหรับการถือ 2–15 วัน ค่าธรรมเนียมและการย้ายสัญญาของ futures ถูกกว่าการยืมหุ้นจริงไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 ตัวอย่างฝึก Steal & Swap กับผู้ใช้ (สลับแกนเครื่องมือจากท่อ pairs)
- **บทเรียนและไอเดียลูก:** –

### I-078

**wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ**

- **ที่มา:** [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md), [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Item2Vec: Neural Item Embedding for Collaborative Filtering](papers/cards/2016-barkan-item2vec.md), [Word2Vec (สองงานต้นทาง)](papers/cards/2013-mikolov-word2vec.md), [E-commerce in Your Inbox: Product Recommendations at Scale](papers/cards/2015-grbovic-prod2vec.md), สายนำร่อง Word2Vec ของเล่ม "คำถามก่อนโมเดล" (docs/idea-part5-w2v.html ช่องที่ 7), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วยเรื่องข้อมูล on-chain และการบังคับปิดสถานะ ยังไม่ได้ตรวจกับเอกสารของ exchange
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **ตลาด:** [[crypto]]
- **กลไกที่สมมติ:** โครงเดิมคือ Strategy 3: กองทุนที่ถือหุ้นชุดเดียวกันถูกไถ่ถอนพร้อมกัน จึงขายหุ้นชุดนั้นพร้อมกัน ไอเดียนี้เปลี่ยนตะกร้าจากพอร์ตกองทุนใน 13F เป็น wallet และเปลี่ยนแรงบังคับจากการไถ่ถอนเป็นการบังคับปิดสถานะ เจ้าของ wallet ที่ถูกเรียกหลักประกันต้องขายเหรียญที่ถืออยู่ เหรียญที่มีเจ้าของกลุ่มเดียวกันจึงถูกขายพร้อมกันโดยไม่เกี่ยวกับข่าวของเหรียญนั้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่มีเจ้าของกลุ่มเดียวกัน ขยับไปด้วยกันมากกว่าเหรียญที่มูลค่าตลาดใกล้กันแต่เจ้าของคนละกลุ่ม หลังหักการขยับตามตลาดรวมแล้ว
  2. ความต่างในข้อ 1 ชัดขึ้นในวันที่มีการบังคับปิดสถานะก้อนใหญ่ และจางลงในวันปกติ
  3. หลังวันแบบนั้น ส่วนที่เหรียญขยับเกินเพื่อนที่เจ้าของคนละกลุ่ม กลับภายในไม่กี่วัน ถ้าเป็นข่าวจริงของกลุ่มเหรียญนั้น ส่วนต่างจะไม่กลับ
- **ทดสอบเล็กสุด:** เลือกเหรียญ 30–50 ตัวบน chain เดียว เก็บรายการถือครองของ wallet ณ วันเดียว นับการถือร่วมแล้วปรับด้วยความนิยม (PPMI) เพื่อหาเพื่อนบ้านห้าอันดับแรกของแต่ละเหรียญ แล้วเทียบ correlation ของผลตอบแทนรายวันในสามเดือนถัดไป ระหว่างคู่ที่เป็นเพื่อนบ้านกับคู่ที่มูลค่าตลาดใกล้กันแต่ไม่ใช่เพื่อนบ้าน ยังไม่ใช้ Word2Vec และยังไม่สร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** รายการถือครองของ wallet รายเหรียญ ณ วันหนึ่ง: ข้อมูล on-chain สาธารณะ แหล่งที่ดึงได้จริงยังต้องหา · ราคารายวันของเหรียญ: exchange ที่ผู้ใช้ใช้ · วันที่มีการบังคับปิดสถานะก้อนใหญ่: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - wallet หนึ่งใบไม่ใช่คนหนึ่งคน wallet ของ exchange และสัญญาอัจฉริยะถือแทนคนจำนวนมาก จะตัดหรือแยกกลุ่มนี้อย่างไร และผลเปลี่ยนไหมเมื่อตัด
  - เหรียญหลักและ stablecoin อยู่ในเกือบทุก wallet การปรับด้วยความนิยมพอไหม ตัวอย่างจำลองใน tools/idea_w2v_toy.py แสดงว่าถ้าไม่ปรับ ช่องเพื่อนบ้าน 60% ถูกตัวยอดนิยมครอง
  - ข้อมูลนี้ทุกคนเห็นเหมือนกัน ถ้าข้อ 1 และ 2 เป็นจริง การกลับตัวในข้อ 3 ยังเหลือหลังหักค่าธรรมเนียมและ funding ไหม ในกรอบถือ 2–15 วัน
  - เพื่อนบ้านจากการถือร่วมซ้ำกับการจัดกลุ่มตาม chain หรือประเภทของเหรียญแค่ไหน ถ้าซ้ำเกือบหมด ข้อมูล wallet ไม่ได้เพิ่มอะไร
  - ค้นสี่รอบแล้วไม่เจองานที่ทำแบบนี้ ซึ่งยังไม่ได้พิสูจน์ว่าไม่มี ควรค้นอีกรอบด้วยคำที่สาย on-chain ใช้ก่อนลงแรงทดสอบ
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 ช่องที่ 7 ของสายนำร่อง Word2Vec (ต่อสายจาก 13F ไป wallet)
- **บทเรียนและไอเดียลูก:** –
