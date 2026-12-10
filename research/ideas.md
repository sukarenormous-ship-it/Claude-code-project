# สมุดไอเดีย

ไอเดียที่รอทดสอบ กำลังทดสอบ และทดสอบแล้ว ขั้นตอนอยู่ในสกิล `.claude/skills/idea-lab/SKILL.md`

ไอเดียในสมุดนี้เขียนแบบเปิดรับก่อน และยังไม่ได้ตรวจ จะถูกตัดสินหลังการทดสอบเท่านั้น ด้วยกฎบัญชีหน้างานและคำทำนายของไอเดียเอง แบบฟอร์มจึงไม่มีช่องคะแนนหรือความเห็นโดยรวม ลำดับในตารางเป็นลำดับที่จดไว้ ไม่ใช่ลำดับความน่าสนใจ

ตารางสรุปสร้างจาก `ideas_tool.py sync` ให้แก้ที่แบบฟอร์มของแต่ละไอเดีย แล้วรัน sync

<!-- index:start -->
ทั้งหมด 185 ไอเดีย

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
| [I-078](#i-078) | wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ | Q1, Q2 | [2025-gabaix-asset-embeddings](papers/cards/2025-gabaix-asset-embeddings.md), [2014-anton-connected-stocks](papers/cards/2014-anton-connected-stocks.md), [2016-barkan-item2vec](papers/cards/2016-barkan-item2vec.md), [2013-mikolov-word2vec](papers/cards/2013-mikolov-word2vec.md), [2015-grbovic-prod2vec](papers/cards/2015-grbovic-prod2vec.md) | ยังพิสูจน์ไม่ได้ |
| [I-079](#i-079) | ความหนาแน่นของพื้นที่ข้อความในธีม crypto: ธีมที่เหรียญเขียนเอกสารเหมือนกันมากขึ้น ขยับพร้อมกันแล้วกลับตัวพร้อมกัน | Q2, Q4, Q1 | [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-080](#i-080) | ดัชนีธีมที่คัดหุ้นด้วยการนับคำ: หุ้นที่ข้อความเพิ่งข้ามเกณฑ์ถูกซื้อบังคับในวันปรับดัชนี แล้วกลับตัว | Q2, Q4 | [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md), [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md) | เปิด |
| [I-081](#i-081) | ข่าวเป็นคำค้น เหรียญเป็นเอกสาร: เหรียญที่เอกสารใกล้ข่าวแต่ไม่ถูกเอ่ยชื่อ ขยับตามช้า | Q1, Q4 | [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [1990-deerwester-lsa](papers/cards/1990-deerwester-lsa.md) | เปิด |
| [I-082](#i-082) | คู่ที่ LSA เชื่อมแต่คำนามตรงไม่เชื่อม: บริษัทที่ขายของเดียวกันด้วยศัพท์ต่างกัน ข่าวเดินช้าระหว่างกัน | Q1, Q3 | [1990-deerwester-lsa](papers/cards/1990-deerwester-lsa.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-083](#i-083) | ส่วนที่ LSA สร้างกลับไม่ได้คือความเฉพาะตัว: สมาชิก sector ETF ที่ข้อความไม่เหมือนกลุ่ม กลับตัวแรงหลังวันเงินไหลออก | Q2, Q1 | [1990-deerwester-lsa](papers/cards/1990-deerwester-lsa.md), [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md) | เปิด |
| [I-084](#i-084) | LSA บนเมทริกซ์ wallet × เหรียญ: แทนการนับถือร่วมดิบและ PPMI ของ I-078 ด้วยปัจจัยแฝงไม่กี่มิติ | Q1, Q2 | [1990-deerwester-lsa](papers/cards/1990-deerwester-lsa.md) | เปิด |
| [I-085](#i-085) | เหรียญที่เขียนเอกสารใหม่เข้าหาธีมร้อน: การถูกเพิ่มเข้า category ดันราคา แล้วกลับถ้าโค้ดไม่ได้เปลี่ยนตาม | Q2, Q4 | [2014-le-doc2vec](papers/cards/2014-le-doc2vec.md), [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md) | เปิด |
| [I-086](#i-086) | สองโมเดลให้เพื่อนบ้านไม่ตรงกัน: บริษัทที่ตัวตนกำกวมถูก flow ของสองกลุ่มลากสลับกัน | Q1, Q2 | [2014-le-doc2vec](papers/cards/2014-le-doc2vec.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-087](#i-087) | ข้อเสนอ governance ที่ไม่เหมือนข้อเสนอเก่า: แรงขายจาก treasury ที่มาตามเวลาทำงานจริงของข้อเสนอ | Q2, Q4 | [2014-le-doc2vec](papers/cards/2014-le-doc2vec.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md) | เปิด |
| [I-088](#i-088) | การเปลี่ยนที่ bag of words มองไม่เห็น: ประโยคที่คำเกือบเหมือนเดิมแต่ความหมายเปลี่ยน ใน 10-K ปีต่อปี | Q4, Q2 | [2017-vaswani-transformer](papers/cards/2017-vaswani-transformer.md), [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md) | เปิด |
| [I-089](#i-089) | ความเสี่ยงที่ขยับขึ้นอันดับ: ลำดับของหัวข้อใน Risk Factors ที่ตัววัดแบบนับคำมองไม่เห็น | Q4, Q2 | [2017-vaswani-transformer](papers/cards/2017-vaswani-transformer.md), [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-090](#i-090) | ตลาดไทย: อ่านลำดับประกาศเพิ่มทุนแบบ PP เพื่อหาวันที่หุ้นเพิ่มทุนราคาต่ำเริ่มซื้อขาย และแรงขายของผู้ได้รับจัดสรร | Q2, Q4, Q3 | [2017-vaswani-transformer](papers/cards/2017-vaswani-transformer.md), [2018-devlin-bert](papers/cards/2018-devlin-bert.md) | เปิด |
| [I-091](#i-091) | ตารางปลดล็อกที่อยู่แค่ใน docs: ให้ LLM อ่าน tokenomics ของเหรียญเล็กที่ปฏิทินปลดล็อกไม่ครอบคลุม แล้วดูแรงขายวันปลดล็อก | Q2, Q4 | [2017-vaswani-transformer](papers/cards/2017-vaswani-transformer.md) | เปิด |
| [I-092](#i-092) | ประกาศถอนเหรียญและป้าย monitoring ของ exchange: แรงขายบังคับจนถึงวันถอน แล้วฟื้นหลังวันถอน | Q2, Q4, Q3 | [2018-devlin-bert](papers/cards/2018-devlin-bert.md), [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md) | เปิด |
| [I-093](#i-093) | ตลาดไทย: หุ้นที่ผู้ถือหุ้นใหญ่นำไปค้ำประกันเงินกู้ ถูกบังคับขายเป็นทอดเมื่อราคาลง แล้วฟื้นเมื่อการบังคับขายจบ | Q2, Q4 | [2018-devlin-bert](papers/cards/2018-devlin-bert.md), [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md) | เปิด |
| [I-094](#i-094) | ให้โมเดลภาษาทายว่าสองบริษัทจะถูกกองทุนถือร่วมแค่ไหน: ส่วนที่ทายไม่ได้คือการถือร่วมที่ไม่มีเหตุผลทางธุรกิจ ซึ่งกลับตัว | Q1, Q2, Q4 | [2018-devlin-bert](papers/cards/2018-devlin-bert.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md) | เปิด |
| [I-095](#i-095) | ประโยคที่ถูกแทรกแบบไม่เข้ากับเรื่อง: ใช้ Next Sentence Prediction หาประโยคที่ทนายเติมเข้ามาใน MD&A | Q4, Q2 | [2018-devlin-bert](papers/cards/2018-devlin-bert.md), [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md), [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md) | เปิด |
| [I-096](#i-096) | เหรียญสองแบบ: ถือร่วมแต่เอกสารไม่เหมือนกัน กลับตัว ส่วนเอกสารเหมือนกันแต่ไม่ถือร่วม ตามกัน (ต่อจาก I-078) | Q1, Q2 | [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-097](#i-097) | ข้อเสนอ buyback และ fee switch ที่ความหมายใกล้ข้อเสนอที่เคยผ่านใน DAO อื่น: แรงซื้อตามกำหนดจาก treasury | Q2, Q4 | [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [2014-le-doc2vec](papers/cards/2014-le-doc2vec.md) | เปิด |
| [I-098](#i-098) | ตลาดไทย: บริษัทที่เพิ่มประโยคเรื่องธีมร้อนในประกาศหรือ 56-1 One Report ราคาขึ้นตามเงินรายย่อยไล่ธีม แล้วกลับถ้ารายได้ไม่ตาม | Q2, Q4 | [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md) | เปิด |
| [I-099](#i-099) | เหรียญที่ exchange เกาหลีเพิ่งรับเข้าซื้อขาย ลากเพื่อนบ้านที่เอกสารคล้ายกันขึ้นในวันเดียว แล้วเพื่อนบ้านกลับ | Q2, Q1 | [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md) | เปิด |
| [I-100](#i-100) | ใครจะถูกซื้อ: บริษัทเล็กที่คำอธิบายผลิตภัณฑ์ใกล้บริษัทใหญ่ที่มีเงินสดมาก | Q1, Q4 | [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-101](#i-101) | คู่แข่งของเป้าหมายหลังประกาศควบรวม: ตัวถัดไปที่จะถูกซื้อ หรือผู้แพ้ที่เจอคู่แข่งแข็งขึ้น | Q1, Q2 | [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-102](#i-102) | แรงขาย short ของ merger arbitrage ที่หุ้นผู้ซื้อในดีลแลกหุ้น: ราคาผู้ซื้อฟื้นหลังวันปิดดีล | Q2, Q1 | [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md) | เปิด |
| [I-103](#i-103) | การรวมเหรียญด้วยอัตราแลกตายตัว: merger arbitrage ของ crypto ที่ส่วนต่างถูกดึงกลับในวัน migration | Q2, Q3, Q1 | [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md) | เปิด |
| [I-104](#i-104) | TNIC ไทยจาก 56-1 One Report: หุ้นที่ธุรกิจจริงอยู่คนละกลุ่มกับหมวดของ SET ถูกเงินตามหมวดลากแล้วกลับ และตามข่าวของเพื่อนบ้านจริงช้า | Q1, Q2 | [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md), [1990-deerwester-lsa](papers/cards/1990-deerwester-lsa.md) | เปิด |
| [I-105](#i-105) | TNIC ของเหรียญ: เพื่อนบ้านจากคำนามในเอกสารโปรเจกต์ เทียบกับ category ที่เทรดเดอร์ใช้เป็นตะกร้า | Q1, Q2 | [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md), [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md) | เปิด |
| [I-106](#i-106) | เส้นที่ TNIC ตัดทิ้ง: คู่ที่ข้อความคล้ายแต่สัมพันธ์แนวดิ่ง คือแผนที่ลูกค้า–ซัพพลายเออร์ที่ได้ฟรี | Q1, Q3 | [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-107](#i-107) | ความเร็วที่บริษัทแยกตัวจากคู่แข่ง: ตัวเลขที่ Hoberg & Phillips ใช้ตอบคำถามเศรษฐศาสตร์ แต่ยังไม่ได้เทียบกับราคา | Q1, Q4 | [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md), [2010-hoberg-mergers-text](papers/cards/2010-hoberg-mergers-text.md), [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-108](#i-108) | พจนานุกรมการเงินของ crypto: คำที่ตัววัดความรู้สึกทั่วไปอ่านว่าลบแต่ในบริบทของเหรียญไม่ลบ เช่น burn, liquidation, slashing | Q4, Q2 | [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md), [2018-devlin-bert](papers/cards/2018-devlin-bert.md) | เปิด |
| [I-109](#i-109) | ตลาดไทย: น้ำเสียงของคำอธิบายและการวิเคราะห์ของฝ่ายจัดการรายไตรมาส ใช้แทน earnings surprise ของหุ้นที่ไม่มีนักวิเคราะห์ | Q4, Q2, Q3 | [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md), [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-110](#i-110) | ผู้บริหารเลี่ยงคำในรายการ: ช่องว่างระหว่างน้ำเสียงจากรายการคำกับน้ำเสียงจาก embedding กว้างขึ้นหลังรายการถูกเผยแพร่ | Q4, Q2 | [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md), [2019-reimers-sbert](papers/cards/2019-reimers-sbert.md), [2018-devlin-bert](papers/cards/2018-devlin-bert.md) | เปิด |
| [I-111](#i-111) | บริษัทที่ชื่ออุตสาหกรรมเป็นคำลบในพจนานุกรมทั่วไป: เหมือง น้ำมันดิบ มะเร็ง ยางรถ ถูกตัวอ่านข่าวที่ใช้พจนานุกรมผิดโดเมนขายผิดทาง แล้วราคากลับ | Q4, Q2 | [2011-loughran-liability-dictionary](papers/cards/2011-loughran-liability-dictionary.md) | เปิด |
| [I-112](#i-112) | Lazy Prices ของ 56-1 One Report: บริษัทไทยที่เปลี่ยนข้อความมาก โดยเฉพาะที่ไม่มีฉบับภาษาอังกฤษ ผลตอบแทนต่ำในเดือนต่อๆ มา | Q4, Q2, Q3 | [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md), [1975-salton-vector-space](papers/cards/1975-salton-vector-space.md) | เปิด |
| [I-113](#i-113) | Lazy Prices ของ crypto: การแก้ docs ส่วน tokenomics บน GitHub แบบเงียบๆ ทำนายผลตอบแทนติดลบในหลายสัปดาห์ถัดไป | Q4, Q2 | [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-114](#i-114) | สลับตัวจุดชนวนของ Lazy Prices: ถือหุ้นที่เปลี่ยนข้อความมากเฉพาะช่วง 2–15 วันรอบวันประกาศงบครั้งถัดไป | Q3, Q2, Q4 | [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-115](#i-115) | ใครอ่านแล้ว: log การดาวน์โหลดของ SEC บอกว่าบริษัทที่เปลี่ยนข้อความตัวไหนจะปรับราคาเร็ว ตัวไหนจะปรับช้า | Q2, Q4 | [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md) | เปิด |
| [I-116](#i-116) | วันที่ข่าวร้ายของ changer ถูกเปิดเผย: หุ้นที่กองทุนถือร่วมโดนขายตามแล้วกลับ ส่วนคู่แข่งที่ข้อความคล้ายลงแล้วไม่กลับ | Q1, Q2 | [2020-cohen-lazy-prices](papers/cards/2020-cohen-lazy-prices.md), [2016-hoberg-tnic](papers/cards/2016-hoberg-tnic.md) | เปิด |
| [I-117](#i-117) | PageRank บนกราฟผู้ถือเหรียญ: เหรียญที่จำนวน holder พุ่งแต่ PageRank ไม่ขยับ คือ holder ที่ปั่นจาก airdrop farming และจะถูกขายทิ้ง | Q1, Q2, Q4 | [1999-page-pagerank](papers/cards/1999-page-pagerank.md) | เปิด |
| [I-118](#i-118) | Rank sink บนกราฟผู้ถือ: กลุ่มเหรียญที่ wallet ถือวนกันเองโดยไม่ถือเหรียญอื่นคือกลุ่มที่คนในคุม และสัปดาห์ที่วงเริ่มรั่วคือสัปดาห์ที่เริ่มกระจายของ | Q1, Q2 | [1999-page-pagerank](papers/cards/1999-page-pagerank.md) | เปิด |
| [I-119](#i-119) | Personalized PageRank จากผู้ขายที่ถูกบังคับ: เมื่อกองทุนหรือบริษัทที่ล้มต้องเทเหรียญ เหรียญที่อยู่ใกล้พอร์ตนั้นบนกราฟถูกขายตามแล้วกลับ | Q2, Q1 | [1999-page-pagerank](papers/cards/1999-page-pagerank.md) | เปิด |
| [I-120](#i-120) | PageRank ของกราฟเงินหมุน: เหรียญที่เงินจากการ swap ไหลเข้าไปพักมากขึ้นติดกันหลายสัปดาห์คือปลายทางของ rotation ที่ยังเดินต่อ | Q1, Q4 | [1999-page-pagerank](papers/cards/1999-page-pagerank.md) | เปิด |
| [I-121](#i-121) | Label propagation ที่ clamp เหรียญที่ exchange ใหญ่เพิ่งรับเข้า: ส่งป้ายไปตามกราฟผู้ถือเพื่อทายตัวถัดไปที่จะถูกรับ | Q1, Q2, Q4 | [2002-zhu-label-propagation](papers/cards/2002-zhu-label-propagation.md) | เปิด |
| [I-122](#i-122) | ส่งป้ายแรงขายบังคับผ่านเหรียญที่ไม่มีป้าย: เหรียญที่ห่างสองขั้นจากเหรียญที่โดน unlock หรือ liquidation ก็ถูกกดแล้วกลับ | Q2, Q1 | [2002-zhu-label-propagation](papers/cards/2002-zhu-label-propagation.md) | เปิด |
| [I-123](#i-123) | ป้ายจากผู้ถือกับป้ายจาก CoinGecko ไม่ตรงกัน: เหรียญตามธีมที่ผู้ถือมองด้วยความล่าช้าหลายวัน แต่ถูกตะกร้า category ลากในวันเดียวแล้วกลับ | Q1, Q2 | [2002-zhu-label-propagation](papers/cards/2002-zhu-label-propagation.md) | เปิด |
| [I-124](#i-124) | เพื่อนบ้านที่มีเพื่อนน้อยส่งสัญญาณแรงกว่า: ใช้การถ่วง 1/√(d_i d_j) ของ GCN แยกสัญญาณจากเหรียญเฉพาะกลุ่มออกจากเหรียญ hub บนกราฟผู้ถือ | Q1, Q4 | [2017-kipf-gcn](papers/cards/2017-kipf-gcn.md) | เปิด |
| [I-125](#i-125) | ข่าวเดินทีละขั้น: เพื่อนของเพื่อนตามช้ากว่าเพื่อนตรง วัดความเร็วการกระจายข้อมูลด้วยจำนวนขั้นแบบชั้นของ GCN | Q1, Q4 | [2017-kipf-gcn](papers/cards/2017-kipf-gcn.md) | เปิด |
| [I-126](#i-126) | GCN ที่ยังไม่ฝึกเป็นตัวจัดกลุ่ม: คู่เหรียญในกลุ่มเดียวกันจาก embedding น้ำหนักสุ่มที่ราคาแยกกัน บรรจบใน 2–15 วัน | Q1, Q3 | [2017-kipf-gcn](papers/cards/2017-kipf-gcn.md), [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-127](#i-127) | GraphSAGE กับเหรียญที่เพิ่งเปิดซื้อขาย: ใช้เหรียญอื่นในพอร์ตของผู้ถือชุดแรกทายว่าใครจะเทขายใน 15 วันแรก | Q1, Q2, Q4 | [2017-hamilton-graphsage](papers/cards/2017-hamilton-graphsage.md) | เปิด |
| [I-128](#i-128) | ตัวเองกับเพื่อนบ้านแยกกัน: สัดส่วนน้ำหนักเพื่อนบ้านแบบ GraphSAGE ที่พุ่งขึ้นบอกว่าตลาดเทรดเหรียญเป็นตะกร้า และธีมใกล้หมดแรง | Q2, Q4 | [2017-hamilton-graphsage](papers/cards/2017-hamilton-graphsage.md) | เปิด |
| [I-129](#i-129) | กราฟนักพัฒนาร่วมบน GitHub: โปรเจกต์ใหม่ของทีมเดิมได้ embedding จากงานเก่าของทีมตั้งแต่วันแรก และเหรียญเก่าของทีมถูกขายเพื่อย้ายเงิน | Q1, Q4 | [2017-hamilton-graphsage](papers/cards/2017-hamilton-graphsage.md) | เปิด |
| [I-130](#i-130) | attention ที่ย้ายเพื่อนบ้าน: วันที่ GAT เริ่มให้น้ำหนักกับเพื่อนบ้านกลุ่มใหม่คือวันที่ตลาดเริ่มเทรดเหรียญนั้นในธีมใหม่ ก่อน category จะถูกแก้ | Q1, Q2, Q4 | [2018-velickovic-gat](papers/cards/2018-velickovic-gat.md) | เปิด |
| [I-131](#i-131) | เทรดเฉพาะวันที่ GAT กับ Const-GAT เห็นไม่ตรงกัน: เพื่อนบ้านที่กำลังมี flow บอกทิศได้ดีกว่าค่าเฉลี่ยของเพื่อนทุกตัว | Q2, Q4 | [2018-velickovic-gat](papers/cards/2018-velickovic-gat.md) | เปิด |
| [I-132](#i-132) | กราฟมีทิศของบริษัทโฮลดิ้งไทย: ราคาบริษัทลูกที่จดทะเบียนขยับก่อน บริษัทแม่ปรับตามช้าเพราะรายย่อยไม่ได้คิดมูลค่าแบบมองทะลุ | Q1, Q3 | [2018-velickovic-gat](papers/cards/2018-velickovic-gat.md) | เปิด |
| [I-133](#i-133) | ข้อความที่ขึ้นกับชนิดเส้นแบบ MPNN: wallet ร่วมที่เป็นคนจริงส่งสัญญาณนำ ส่วน wallet ร่วมที่เป็น contract หรือ exchange ไม่ส่ง | Q1, Q4 | [2017-gilmer-mpnn](papers/cards/2017-gilmer-mpnn.md) | เปิด |
| [I-134](#i-134) | master node เป็นพื้นที่ร่วมของตลาด: แยกส่วนที่เหรียญขยับเพราะเงินเข้าออกทั้งตลาดผ่าน ETF และ stablecoin ออกจากส่วนที่มาจากเพื่อนบ้าน แล้วเทรดเฉพาะส่วนหลัง | Q2, Q3, Q4 | [2017-gilmer-mpnn](papers/cards/2017-gilmer-mpnn.md), [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-135](#i-135) | บทเรียนเรื่อง feature ที่อาจมาจากกระบวนการเดียวกับเป้าใน MPNN: ตรวจว่าผลของกราฟผู้ถือมาจาก snapshot ที่เก็บหลังราคาขยับแค่ไหน และใช้เส้นที่เกิดหลังราคาขยับเป็นสัญญาณกลับตัว | Q3, Q4 | [2017-gilmer-mpnn](papers/cards/2017-gilmer-mpnn.md) | เปิด |
| [I-136](#i-136) | Input-output ของ crypto: L2 จ่ายค่าข้อมูลให้ Ethereum และ protocol จ่ายค่าบริการให้ oracle ผลตอบแทนของลูกค้านำซัพพลายเออร์ข้าม ecosystem ที่นักลงทุนแยกกันดู | Q1, Q3 | [2010-menzly-cross-predictability](papers/cards/2010-menzly-cross-predictability.md) | เปิด |
| [I-137](#i-137) | ตาราง input-output ของไทยกับหุ้น SET: ผลตอบแทนของหมวดลูกค้าและซัพพลายเออร์นำหุ้นไทยขนาดเล็กที่ไม่มีนักวิเคราะห์ดู | Q1, Q3 | [2010-menzly-cross-predictability](papers/cards/2010-menzly-cross-predictability.md) | เปิด |
| [I-138](#i-138) | Cross-industry momentum ผ่าน industry ETF ของสหรัฐฯ แบบถือรายสัปดาห์ และกลับทิศเมื่อการขยับของ ETF ลูกค้ามาจากการสร้างหรือไถ่ถอนหน่วย | Q1, Q2, Q3 | [2010-menzly-cross-predictability](papers/cards/2010-menzly-cross-predictability.md) | เปิด |
| [I-139](#i-139) | วันที่ exchange ใหญ่เปิด perp ของเหรียญคือวันที่นักลงทุนที่รู้ข้อมูลเข้า: การทำนายข้ามเหรียญควรหายไปหลังวันนั้น | Q1, Q2 | [2010-menzly-cross-predictability](papers/cards/2010-menzly-cross-predictability.md) | เปิด |
| [I-140](#i-140) | กราฟพอร์ต VC ของ crypto: เหรียญที่มี lead investor เดียวกันถูกขายพร้อมกันเมื่อกองทุนต้องการเงิน และวันปลดล็อกของเหรียญหนึ่งลากพี่น้องในพอร์ตแล้วกลับ | Q1, Q2 | [2018-chen-corporation-gcn](papers/cards/2018-chen-corporation-gcn.md) | เปิด |
| [I-141](#i-141) | เฉลี่ยเพื่อนบ้าน top-K ด้วยมือก่อนใช้ GCN: กราฟการลงทุนระหว่างบริษัทใน SET จาก 56-1 และหุ้นที่เพื่อนบ้านทางการลงทุนอยู่คนละหมวด | Q1, Q3 | [2018-chen-corporation-gcn](papers/cards/2018-chen-corporation-gcn.md) | เปิด |
| [I-142](#i-142) | เส้นการลงทุนจาก VC ในเครือ exchange: เหรียญที่ VC ของ exchange ลงทุนถูก exchange นั้นรับเข้าซื้อขายบ่อยกว่า และราคาเริ่มขยับตั้งแต่วันประกาศลงทุน | Q1, Q2 | [2018-chen-corporation-gcn](papers/cards/2018-chen-corporation-gcn.md) | เปิด |
| [I-143](#i-143) | ความสัมพันธ์ forked from ของ DeFi: ข่าวของ protocol ต้นฉบับไปถึงราคาของ fork ช้า และช่องโหว่ในโค้ดต้นฉบับลาก fork ลงแม้ไม่มีผู้ถือร่วม | Q1, Q2 | [2019-feng-temporal-relational-ranking](papers/cards/2019-feng-temporal-relational-ranking.md) | เปิด |
| [I-144](#i-144) | เส้นที่นับเฉพาะตอนสองฝั่งอยู่ในสภาพเดียวกัน: แปลง relation strength แบบ explicit ของ Feng เป็นกติกาง่ายที่ใช้สัญญาณเพื่อนบ้านเฉพาะช่วงที่สองตัวเพิ่งขยับคล้ายกัน | Q1, Q4 | [2019-feng-temporal-relational-ranking](papers/cards/2019-feng-temporal-relational-ranking.md) | เปิด |
| [I-145](#i-145) | ทวน RSR ด้วยบัญชีหน้างาน: ซื้อที่ราคาเปิดวันถัดไป ใช้ Wikidata ตามวันแก้ไข และนับผลแบบทบต้น แล้วดูว่าผล 98% ต่อปีเหลือเท่าไรในแต่ละขั้น | Q3, Q4 | [2019-feng-temporal-relational-ranking](papers/cards/2019-feng-temporal-relational-ranking.md), [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-146](#i-146) | ทดสอบทีละชนิดเส้นแบบ HATS ในตลาด crypto: เส้นแต่ละชนิดให้ทิศต่างกัน และกราฟรวมทำให้ทิศหักล้างกันเป็นศูนย์ | Q1, Q4 | [2019-kim-hats](papers/cards/2019-kim-hats.md) | เปิด |
| [I-147](#i-147) | ฟังเส้นชนิดไหนขึ้นกับสภาพตลาด: วันที่ liquidation สูงให้เชื่อเส้นผู้ถือร่วมแบบกลับตัว วันปกติให้เชื่อเส้นธุรกิจแบบตาม | Q2, Q4 | [2019-kim-hats](papers/cards/2019-kim-hats.md) | เปิด |
| [I-148](#i-148) | meta-path ผ่านคน: หุ้นไทยที่มีกรรมการร่วมกับบริษัทที่มีข่าวทุจริตถูกขายตามในวันเดียว แล้วกลับเฉพาะตัวที่ไม่มีธุรกรรมระหว่างกัน | Q1, Q2 | [2019-kim-hats](papers/cards/2019-kim-hats.md) | เปิด |
| [I-149](#i-149) | common-supplier ของ crypto: protocol ที่พึ่ง oracle หรือ bridge หรือ stablecoin ตัวเดียวกัน เมื่อผู้ให้บริการมีปัญหา ตัวที่คนรู้จักถูกขายก่อน ตัวที่เล็กกว่าตามช้า | Q1, Q2 | [2019-matsunaga-gnn-rolling-window](papers/cards/2019-matsunaga-gnn-rolling-window.md) | เปิด |
| [I-150](#i-150) | อายุของเส้นในกราฟผู้ถือ: เส้นที่เพิ่งเกิดเป็น flow ที่กลับตัว เส้นที่อยู่มาหลาย snapshot เป็นความสัมพันธ์ที่ตามกัน | Q1, Q2 | [2019-matsunaga-gnn-rolling-window](papers/cards/2019-matsunaga-gnn-rolling-window.md) | เปิด |
| [I-151](#i-151) | บริษัทที่ถูกตัดออกเพราะเพิ่งเข้าตลาดคือจุดที่กราฟมีข้อมูลมากที่สุด: หุ้นแม่ใน SET ถูกขายช่วงจองซื้อ IPO ของบริษัทลูกแล้วกลับ | Q2, Q1 | [2019-matsunaga-gnn-rolling-window](papers/cards/2019-matsunaga-gnn-rolling-window.md) | เปิด |
| [I-152](#i-152) | กลุ่มควบคุมแบบ StockGraphs สำหรับกราฟผู้ถือ: กราฟผู้ถือต้องชนะกราฟสุ่มที่ degree ใกล้กันและกราฟ category และชนะเฉพาะวันที่มีคนถูกบังคับขาย | Q3, Q4, Q1 | [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-153](#i-153) | เส้นที่กราฟราคามองไม่เห็น: ใช้เฉพาะเส้นในกราฟผู้ถือหรือกราฟข้อความที่ไม่อยู่ใน top-10 correlation เพราะส่วนที่ซ้อนกับราคาอาจไม่มีข้อมูลเพิ่ม | Q1, Q4 | [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-154](#i-154) | กราฟผู้ถือทายความผันผวน ไม่ใช่ทิศ: ใช้ความผันผวนของเพื่อนบ้านเป็นตัวกรองไม้ของกลยุทธ์อื่นในช่วงที่ผู้ถือร่วมกำลังถูกบังคับขาย | Q4, Q2 | [2026-asif1424-stockgraphs-null](papers/cards/2026-asif1424-stockgraphs-null.md) | เปิด |
| [I-155](#i-155) | γ ขาเข้ารายเหรียญ: เมื่อการโอนของเหรียญหนึ่งไหลเข้าหา address ไม่กี่ใบ คือแรงขายที่ต่อคิวเข้า exchange | Q2, Q1 | [2020-somin-erc20-network](papers/cards/2020-somin-erc20-network.md) | เปิด |
| [I-156](#i-156) | นาฬิกาของ airdrop farmer: γ ขาออกดิ่งวันแจก แล้วดีดกลับเมื่อ farmer ขายเสร็จ ใช้เวลาดีดกลับบอกจุดหมดแรงขาย | Q2 | [2020-somin-erc20-network](papers/cards/2020-somin-erc20-network.md) | เปิด |
| [I-157](#i-157) | γ ของทั้งเครือข่ายเป็นมาตรวัดว่ารายย่อยโอนกันเองหรือโอนผ่าน hub: ใช้บอกช่วงที่เหรียญเล็กชนะ BTC | Q4, Q2 | [2020-somin-erc20-network](papers/cards/2020-somin-erc20-network.md), [2025-mukhia-eoa-contract-scaling](papers/cards/2025-mukhia-eoa-contract-scaling.md) | เปิด |
| [I-158](#i-158) | เหรียญไหลออกจาก vesting และ claim contract สู่ EOA: นับถอยหลังแรงขายจาก unlock ที่ปฏิทินไม่ได้บอก | Q2, Q1 | [2025-mukhia-eoa-contract-scaling](papers/cards/2025-mukhia-eoa-contract-scaling.md) | เปิด |
| [I-159](#i-159) | กิจกรรมเท่ากันแต่คนต่างกัน: เหรียญที่การโอนเพิ่มจาก EOA กับ EOA ไปต่อ ส่วนเหรียญที่การโอนเพิ่มจาก contract กับ contract กลับ | Q4, Q2 | [2025-mukhia-eoa-contract-scaling](papers/cards/2025-mukhia-eoa-contract-scaling.md), [2019-li-ethereum-topology-price](papers/cards/2019-li-ethereum-topology-price.md) | เปิด |
| [I-160](#i-160) | ผู้ส่งที่ส่งซ้ำหาคู่เดิม: จับ market maker ที่ได้เหรียญยืมจากโปรเจกต์ขณะเติมสต็อกเข้า exchange | Q2, Q1 | [2025-mukhia-eoa-contract-scaling](papers/cards/2025-mukhia-eoa-contract-scaling.md), [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-161](#i-161) | ตัด contract ออกก่อนสร้างกราฟการถือร่วม: กราฟ PPMI ของผู้ใช้แยกกลุ่มเหรียญได้ชัดขึ้นและเพื่อนบ้านขยับด้วยกันมากขึ้นไหม | Q1, Q4 | [2025-mukhia-eoa-contract-scaling](papers/cards/2025-mukhia-eoa-contract-scaling.md) | เปิด |
| [I-162](#i-162) | กองทุนเปลี่ยนจากผู้สะสมเป็นผู้กระจายในเหรียญเดียว: ใช้ PCTB รายเหรียญของ wallet กองทุนเป็นสัญญาณแรงขายที่ทยอยออกหลายวัน | Q2, Q1 | [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-163](#i-163) | กองทุนล้ม: เหรียญที่กองทุนเป็นผู้สะสมรายใหญ่ถูกขายบังคับตามส่วนแบ่ง PageRank ของกองทุน แล้วฟื้นเมื่อการโอนออกจาก wallet ของกองทุนหยุด | Q2 | [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-164](#i-164) | กองทุนหมุนเงินจากเหรียญหนึ่งไปอีกเหรียญ: เครือข่ายหลาย token เห็นคู่ที่ wallet เดียวกันสะสมตัวหนึ่งขณะกระจายอีกตัว แล้วส่วนต่างกลับเมื่อการหมุนจบ | Q1, Q2, Q3 | [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-165](#i-165) | market maker ก่อนวัน listing: ปริมาณที่ wallet ป้าย market maker และนักลงทุนต้นทางส่งเข้า exchange ใหม่ก่อนเปิดซื้อขาย บอกขนาดของแรงขายช่วงแรก | Q2, Q3 | [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-166](#i-166) | VC ขายพอร์ตพร้อมกัน: วัน unlock ของเหรียญหนึ่งกดเหรียญอื่นที่มี VC ผู้นำรอบเดียวกันและปลดล็อกแล้ว | Q1, Q2 | [2023-mungo-coinvestment-network](papers/cards/2023-mungo-coinvestment-network.md) | เปิด |
| [I-167](#i-167) | จากขยับพร้อมกันเป็นขยับตาม: เพื่อนร่วม VC ทำนายวันถัดไปแบบตามกันหรือแบบกลับตัว ขึ้นกับว่าวันนั้นเป็นวันข่าวหรือวัน unlock | Q1, Q3 | [2023-mungo-coinvestment-network](papers/cards/2023-mungo-coinvestment-network.md), [2021-guo-crypto-network-momentum](papers/cards/2021-guo-crypto-network-momentum.md) | เปิด |
| [I-168](#i-168) | คู่ที่ VC เชื่อมแต่ wallet และเอกสารไม่เชื่อม: ขยับด้วยกันหลัง unlock เท่านั้น | Q1 | [2023-mungo-coinvestment-network](papers/cards/2023-mungo-coinvestment-network.md) | เปิด |
| [I-169](#i-169) | นักลงทุนร่วมแบบรายย่อย: เหรียญที่ออกผ่าน launchpool รอบใกล้กันมี farmer ชุดเดียวกันเป็นผู้ถือ ขยับด้วยกันช่วงแรกแล้วจางลง | Q1, Q2 | [2023-mungo-coinvestment-network](papers/cards/2023-mungo-coinvestment-network.md) | เปิด |
| [I-170](#i-170) | เรือที่จมกลับขึ้น: เหรียญท้องถิ่นของ chain ที่ถูกขายเพื่อย้ายเงินไป chain ที่กำลังร้อน ฟื้นใน 3–10 วันเมื่อความสนใจจางลง | Q2, Q3 | [2026-ma-cross-chain-spillover](papers/cards/2026-ma-cross-chain-spillover.md) | เปิด |
| [I-171](#i-171) | วัดเงินที่ย้ายจริง: net bridge flow และ stablecoin ที่ไหลข้าม chain อธิบายสหสัมพันธ์ติดลบข้าม chain ได้ไหม หรือเป็นความสนใจที่ไม่มีเงินย้าย | Q2, Q1 | [2026-ma-cross-chain-spillover](papers/cards/2026-ma-cross-chain-spillover.md) | เปิด |
| [I-172](#i-172) | beta ที่มาจากสูตร pool: เหรียญเล็กที่จับคู่กับ native token พุ่งตาม native token เป็นดอลลาร์ แล้วถูกขายเป็น native ทีละน้อยจนราคาในหน่วย native ลง | Q2, Q3 | [2026-ma-cross-chain-spillover](papers/cards/2026-ma-cross-chain-spillover.md) | เปิด |
| [I-173](#i-173) | สลับตัวจุดชนวนเป็นวัน TGE ของ chain ใหม่: เหรียญของ chain คู่แข่งประเภทเดียวกันถูกขายในสัปดาห์ airdrop ตามขนาดของ airdrop เทียบกับ TVL ของคู่แข่ง | Q2 | [2026-ma-cross-chain-spillover](papers/cards/2026-ma-cross-chain-spillover.md) | เปิด |
| [I-174](#i-174) | peer momentum ของ Guo บนชุมชนสมัยใหม่: ชุมชนจากกราฟผู้ถือร่วมกับกราฟเอกสารให้สัญญาณทิศตรงข้ามกันในกรอบ 2–15 วันไหม | Q1, Q3 | [2021-guo-crypto-network-momentum](papers/cards/2021-guo-crypto-network-momentum.md) | เปิด |
| [I-175](#i-175) | ใครตามช้าในชุมชน: เหรียญที่ไม่มี perp ไล่ตามเพื่อนที่มี perp และช่องว่างหายไปเมื่อมันได้ perp | Q3, Q1 | [2021-guo-crypto-network-momentum](papers/cards/2021-guo-crypto-network-momentum.md) | เปิด |
| [I-176](#i-176) | momentum ของชุมชนกลับทิศเมื่อ funding ของทั้งชุมชนร้อน: เพื่อนขึ้นวันนี้ ตามกันหนึ่งวัน แล้วกลับเมื่อ long ที่ใช้ leverage ถูกบังคับปิด | Q2, Q3 | [2021-guo-crypto-network-momentum](papers/cards/2021-guo-crypto-network-momentum.md) | เปิด |
| [I-177](#i-177) | เส้นมีทิศจาก Lasso ที่ Guo ใช้แค่เป็นวัตถุดิบ: ผู้ตามคือเหรียญที่ไม่มีคนทำราคาเร็ว และบทบาทนี้คงอยู่ข้ามหน้าต่างไหม | Q3, Q1 | [2021-guo-crypto-network-momentum](papers/cards/2021-guo-crypto-network-momentum.md) | เปิด |
| [I-178](#i-178) | รูปร่างกราฟบอกทิศ ไม่ใช่แค่ขนาด: ก้อนแตกออก (B0) คือการกระจายเหรียญก่อนขาย ส่วนวงปิด (B1) คือการโอนวนก่อนปั่นแล้วเท | Q4, Q2 | [2019-li-ethereum-topology-price](papers/cards/2019-li-ethereum-topology-price.md) | เปิด |
| [I-179](#i-179) | วันที่ TDA เห็นแต่ตัวนับธรรมดาไม่เห็น: precision ที่ Betti เพิ่มมาอยู่ในวันที่จำนวนรายการปกติไหม | Q4 | [2019-li-ethereum-topology-price](papers/cards/2019-li-ethereum-topology-price.md) | เปิด |
| [I-180](#i-180) | คู่เหรียญที่รูปร่างกราฟการโอน cointegrate กัน: มี market maker หรือทีมชุดเดียวกันอยู่เบื้องหลัง และส่วนต่างราคากลับใน 2–15 วัน | Q1, Q3 | [2019-li-ethereum-topology-price](papers/cards/2019-li-ethereum-topology-price.md), [2024-coquide-alameda-multitoken](papers/cards/2024-coquide-alameda-multitoken.md) | เปิด |
| [I-181](#i-181) | TDA บอกว่าจะขยับแรง funding บอกว่าฝั่งไหนจะถูกบังคับปิด: รวมสองสัญญาณให้ได้ทิศ | Q4, Q2 | [2019-li-ethereum-topology-price](papers/cards/2019-li-ethereum-topology-price.md) | เปิด |
| [I-182](#i-182) | CryptoGAT บนกราฟที่ไม่ใช่ราคา: เปลี่ยนกราฟสหสัมพันธ์เป็นกราฟการถือร่วมของ wallet แล้วดูว่า attention ได้อะไรเพิ่มในวันที่มีการบังคับปิดสถานะ | Q4, Q1 | [2026-peng-cryptogat](papers/cards/2026-peng-cryptogat.md) | เปิด |
| [I-183](#i-183) | อ่าน attention ของ CryptoGAT ว่าใครทำราคา: attention ที่กองบนเหรียญ hedge กับบนเหรียญเล็กในธีมเดียวกันให้สัญญาณที่อยู่ได้นานต่างกันไหม | Q4, Q3 | [2026-peng-cryptogat](papers/cards/2026-peng-cryptogat.md) | เปิด |
| [I-184](#i-184) | เส้นลบที่หายไปเมื่อใช้ค่าสัมบูรณ์: แยกเส้นบวกกับเส้นลบใน CryptoGAT แล้วดูว่าเส้นลบคือคู่ข้าม chain ที่แย่งเงินกันตาม Ma et al. ไหม | Q4, Q1, Q2 | [2026-peng-cryptogat](papers/cards/2026-peng-cryptogat.md), [2026-ma-cross-chain-spillover](papers/cards/2026-ma-cross-chain-spillover.md) | เปิด |
| [I-185](#i-185) | เหรียญที่หลุดจากที่เพื่อนบ้านในกราฟบอกในวันบังคับปิดสถานะ: กลับเข้าหาเพื่อนใน 2–5 วัน เฉพาะตัวที่ open interest ลด | Q2, Q3 | [2026-peng-cryptogat](papers/cards/2026-peng-cryptogat.md) | เปิด |
<!-- index:end -->

## งานหาข้อมูล

ไอเดียที่ขาดข้อมูลไม่ถูกลดอันดับ ข้อมูลที่ต้องหามาอยู่ที่นี่

| ข้อมูล | ใช้กับไอเดีย | แหล่งที่น่าจะได้ | ใครดึงได้ |
|---|---|---|---|
| 13F และ N-PORT (การถือของสถาบันและกองทุนรวมสหรัฐฯ) | [I-001](#i-001), [I-003](#i-003), [I-005](#i-005), [I-012](#i-012), [I-014](#i-014), [I-024](#i-024), [I-028](#i-028), [I-039](#i-039), [I-040](#i-040), [I-041](#i-041), [I-043](#i-043), [I-044](#i-044), [I-045](#i-045), [I-046](#i-046), [I-073](#i-073) | SEC EDGAR (ฟรี) ต้องหน่วงตามวันยื่นจริง · ฉบับที่ทำความสะอาดแล้ว: LSEG S34 ผ่าน WRDS, FactSet Ownership, CDA/Spectrum (ต้องซื้อ) | ผู้ใช้ (environment นี้เข้า sec.gov ไม่ได้ ตอบ 403) |
| ข้อความ 10-K (Item 1, Item 1A, MD&A, รายชื่อลูกค้ารายใหญ่) และวันยื่น | [I-003](#i-003), [I-006](#i-006), [I-008](#i-008), [I-010](#i-010), [I-016](#i-016), [I-030](#i-030), [I-031](#i-031), [I-032](#i-032), [I-033](#i-033), [I-034](#i-034), [I-037](#i-037), [I-041](#i-041), [I-049](#i-049), [I-050](#i-050), [I-052](#i-052), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-058](#i-058), [I-065](#i-065), [I-067](#i-067), [I-068](#i-068), [I-070](#i-070), [I-071](#i-071) | SEC EDGAR (ฟรี) | ผู้ใช้ (เหตุผลเดียวกัน) |
| คู่ลูกค้า–ซัพพลายเออร์ | [I-003](#i-003), [I-007](#i-007), [I-008](#i-008), [I-010](#i-010), [I-016](#i-016), [I-019](#i-019), [I-022](#i-022), [I-023](#i-023), [I-027](#i-027), [I-028](#i-028), [I-029](#i-029), [I-030](#i-030), [I-067](#i-067), [I-068](#i-068), [I-070](#i-070) | ชุด U.S. Customer Supplier Links ใน data library ของ Andrea Frazzini (ฟรี อ้างงาน Cohen & Frazzini 2008 การ์ด Ali & Hirshleifer บอกว่าครอบคลุมถึง 2006:05 ยังไม่ได้เปิดไฟล์ตรวจ) · Compustat Segments (ต้องซื้อ) · ดึงเองจากข้อความ 10-K ด้วย LLM | ผู้ช่วยดึงชุดของ Frazzini ได้ (ลองแล้ว หน้า data library เข้าได้) · Compustat ผู้ใช้ |
| ราคาและผลตอบแทนหุ้นสหรัฐฯ รายวันหรือรายเดือน ที่ปรับ corporate actions มีสมาชิกตามเวลาจริง และรวมหุ้นที่เลิกจดทะเบียน | เกือบทุกไอเดียที่ทดสอบในสหรัฐฯ | CRSP (ต้องซื้อ) · Yahoo หรือ stooq (ฟรี แต่ไม่มีหุ้นที่เลิกจดทะเบียน ความรู้ทั่วไปของผู้ช่วย ต้องตรวจ) · ชุดที่ผู้เขียนเปิดให้: Dolphin บน GitHub (611 หุ้น ถึง 2018) และ Molinari (ถึง 2020) ตามการ์ด | ผู้ใช้ (environment นี้เข้า Yahoo และ stooq ไม่ได้) |
| วันประกาศงบและ earnings surprise | [I-007](#i-007), [I-012](#i-012), [I-016](#i-016), [I-019](#i-019), [I-020](#i-020), [I-021](#i-021), [I-029](#i-029), [I-039](#i-039), [I-047](#i-047), [I-051](#i-051), [I-053](#i-053), [I-057](#i-057), [I-063](#i-063), [I-071](#i-071) | Compustat RDQ และ I/B/E/S (ต้องซื้อ) · วันยื่น 8-K Item 2.02 บน EDGAR (ฟรี ความรู้ทั่วไปของผู้ช่วย ต้องตรวจ) | ผู้ใช้ |
| นักวิเคราะห์: ใครวิเคราะห์หุ้นไหน ประมาณการ และคำแนะนำ | [I-007](#i-007), [I-019](#i-019), [I-020](#i-020), [I-021](#i-021), [I-022](#i-022), [I-023](#i-023), [I-033](#i-033), [I-055](#i-055), [I-061](#i-061), [I-068](#i-068), [I-073](#i-073) | I/B/E/S (ต้องซื้อ) · แหล่งฟรียังต้องหา | ยังต้องหา |
| ETF: holdings จำนวนหน่วย turnover และเงินไหลเข้าออก | [I-013](#i-013), [I-015](#i-015), [I-016](#i-016), [I-017](#i-017), [I-026](#i-026), [I-032](#i-032), [I-040](#i-040), [I-054](#i-054), [I-058](#i-058) | เว็บผู้ออกกองทุน (ฟรี ส่วนใหญ่มีแค่ของปัจจุบัน อาจต้องเริ่มเก็บเอง) · CRSP Mutual Fund (ต้องซื้อ) | ยังต้องหาแหล่งย้อนหลัง |
| กองทุนรวมสหรัฐฯ: เงินไหลเข้าออก สไตล์ และการเปลี่ยนผู้จัดการ | [I-012](#i-012), [I-014](#i-014), [I-024](#i-024), [I-040](#i-040), [I-045](#i-045) | CRSP Mutual Fund (ต้องซื้อ) · N-PORT และเอกสารแก้ไขหนังสือชี้ชวนบน EDGAR (ฟรี) | ผู้ใช้ |
| รหัสอุตสาหกรรมและประวัติการเปลี่ยน | [I-002](#i-002), [I-026](#i-026), [I-027](#i-027), [I-031](#i-031), [I-032](#i-032), [I-059](#i-059), [I-060](#i-060) | SIC บน EDGAR (ฟรี) · GICS ของ MSCI และ S&P (ต้องซื้อ) | ผู้ใช้ |
| ปัจจัยมาตรฐานและตัวแปรมหภาค (FF, UMD, STR, VIX, ตัวแปรจาก FRED) | [I-008](#i-008), [I-010](#i-010), [I-012](#i-012), [I-045](#i-045), [I-060](#i-060), [I-061](#i-061) | Ken French data library, FRED, Cboe (ฟรี) | ผู้ช่วย (ลองแล้ว ทั้งสามเว็บเข้าได้) |
| TNIC และ WTNIC ของ Hoberg และ Phillips | [I-019](#i-019), [I-051](#i-051), [I-052](#i-052), [I-053](#i-053), [I-054](#i-054) | Hoberg-Phillips data library (ฟรี) · WTNIC ผู้เขียนบอกว่าจะเปิดให้ ตามการ์ด | ผู้ช่วย (ลองแล้ว เว็บเข้าได้ ยังไม่ได้ตรวจว่ามี WTNIC) |
| feature และคำอธิบายบริษัทที่ Molinari et al. เปิดให้ | [I-035](#i-035), [I-036](#i-036), [I-037](#i-037), [I-038](#i-038) | ชุดข้อมูลของผู้เขียน (ฟรี ถึงปี 2020 ตามการ์ด) | ผู้ช่วย (ยังไม่ได้ตรวจที่อยู่ของไฟล์) |
| ราคาและโค้ดที่ Dolphin et al. เปิดให้ | [I-023](#i-023), [I-024](#i-024), [I-026](#i-026) | GitHub ของผู้เขียน (ฟรี 611 หุ้น ถึงปี 2018 ตามการ์ด) | ผู้ช่วย (ยังไม่ได้ตรวจ) |
| ข้อความเว็บไซต์ย้อนหลัง | [I-051](#i-051), [I-052](#i-052), [I-053](#i-053), [I-054](#i-054) | Internet Archive Wayback Machine (ฟรี) | ผู้ใช้ (ลองจาก environment นี้สองครั้ง การเชื่อมต่อถูกตัด) |
| บริษัทเอกชนและการระดมทุน | [I-051](#i-051) | Orbis และ Capital IQ (ต้องซื้อ) · แหล่งฟรียังต้องหา | ยังต้องหา |
| LLM และโมเดล embedding | [I-006](#i-006), [I-030](#i-030), [I-031](#i-031), [I-033](#i-033), [I-034](#i-034), [I-035](#i-035), [I-047](#i-047), [I-048](#i-048), [I-049](#i-049), [I-050](#i-050), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-058](#i-058), [I-065](#i-065), [I-067](#i-067), [I-068](#i-068), [I-069](#i-069), [I-070](#i-070), [I-071](#i-071) | โมเดลเปิดบน Hugging Face (ฟรี เช่น SBERT, FinBERT, Llama กับ SAE ของ EleutherAI ตามการ์ด) · Llama-3.3-70B ต้องมีเครื่องที่รันได้ · LLM API เสียเงิน (การ์ด Huang ใช้ DeepSeek-Chat) | Hugging Face เข้าได้จาก environment นี้ แต่เครื่องนี้ไม่มี GPU และมี RAM 15 GB จึงรันได้แค่โมเดลเล็กอย่าง SBERT หรือ FinBERT · ค่าใช้จ่าย API และเครื่องที่ใหญ่กว่า ผู้ใช้ตัดสิน |
| หุ้นไทย: ราคาเปิดและปิด ปริมาณ free float และสมาชิก SET50 หรือ SET100 ตามเวลาจริง | [I-009](#i-009), [I-011](#i-011), [I-015](#i-015), [I-018](#i-018), [I-025](#i-025), [I-042](#i-042), [I-062](#i-062), [I-064](#i-064), [I-066](#i-066), [I-069](#i-069), [I-072](#i-072), [I-074](#i-074) | SET (เช่น SETSMART ซึ่งต้องสมัคร ความรู้ทั่วไปของผู้ช่วย ต้องตรวจ) · โปรแกรมของโบรกเกอร์ที่ผู้ใช้มี | ผู้ใช้ (environment นี้เข้า set.or.th ไม่ได้ ตอบ 403) |
| NVDR และมูลค่าซื้อขายแยกตามประเภทนักลงทุน | [I-009](#i-009), [I-062](#i-062), [I-072](#i-072) | SET (ความรู้ทั่วไปของผู้ช่วย ต้องตรวจ) แหล่งย้อนหลังยังต้องหา | ผู้ใช้ |
| กองทุนไทย: พอร์ตรายหุ้นและเงินไหลเข้า SSF, RMF, ThaiESG | [I-011](#i-011), [I-042](#i-042), [I-066](#i-066) | fund factsheet และรายงานของกองทุน, AIMC, ก.ล.ต. (ยังไม่ได้ตรวจว่าละเอียดถึงรายหุ้นไหม) | เว็บ AIMC เข้าได้จาก environment นี้ แต่ยังไม่ได้ดูข้อมูล · เว็บ ก.ล.ต. ตอบ 403 ผู้ใช้ต้องดึง |
| 56-1 One Report และรายงานประจำปีของบริษัทไทย | [I-009](#i-009), [I-069](#i-069) | SET และ ก.ล.ต. แหล่งที่ดึงเป็นชุดได้ยังต้องหา | ผู้ใช้ (ทั้งสองเว็บตอบ 403) |
| SET50 index futures: ราคา open interest วันหมดอายุ และราคาที่ใช้ชำระ | [I-018](#i-018), [I-066](#i-066) | TFEX | ยังไม่ได้ตรวจ (ลองครั้งเดียว เว็บตอบ redirect) |
| ข้อมูลกำกับและข่าวของตลาดไทย: ยอด margin loan การกล่าวโทษของ ก.ล.ต. มาตรการกำกับการซื้อขาย และเวลาเผยแพร่งบ | [I-025](#i-025), [I-064](#i-064), [I-066](#i-066) | SET และ ก.ล.ต. ยังต้องหา | ผู้ใช้ |
| อื่นๆ: งบรายไตรมาส (รายได้และอัตรากำไร), ตารางจับคู่ชื่อบริษัทกับ ticker, วัน rebalance ดัชนี, ดัชนีข่าวรายหัวข้อ, ความสนใจของรายย่อย | [I-050](#i-050), [I-053](#i-053), [I-055](#i-055), [I-056](#i-056), [I-057](#i-057), [I-063](#i-063), [I-067](#i-067), [I-070](#i-070) | งบรายไตรมาส: Compustat (ต้องซื้อ) หรือ XBRL บน EDGAR (ฟรี ความรู้ทั่วไปของผู้ช่วย ต้องตรวจ) · ที่เหลือยังต้องหา | ผู้ใช้ หรือยังต้องหา |

ตรวจการเข้าถึงจาก environment นี้เมื่อ 2026-12-10 ด้วยการลองเปิดหน้าแรกของแต่ละเว็บครั้งเดียว ผลอาจเปลี่ยนได้ ข้อมูลที่ติดป้าย "ความรู้ทั่วไปของผู้ช่วย" ยังไม่ได้ตรวจกับแหล่งทางการ

## ไอเดีย

### I-001

**คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น**

- **ที่มา:** [Connected Stocks](papers/cards/2014-anton-connected-stocks.md), [Asset Embeddings](papers/cards/2025-gabaix-asset-embeddings.md), Strategy 3 ของคอร์ส (13F + Word2Vec)
- **ตัวช่วยคิดที่ใช้:** ข้อขัดแย้งเป็นการทดสอบ, กลับทิศ
- **คำถาม:** Q1, Q2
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
- **กลไกที่สมมติ:** โครงเดิมคือ Strategy 3: กองทุนที่ถือหุ้นชุดเดียวกันถูกไถ่ถอนพร้อมกัน จึงขายหุ้นชุดนั้นพร้อมกัน ไอเดียนี้เปลี่ยนตะกร้าจากพอร์ตกองทุนใน 13F เป็น wallet และเปลี่ยนแรงบังคับจากการไถ่ถอนเป็นการบังคับปิดสถานะ เจ้าของ wallet ที่ถูกเรียกหลักประกันต้องขายเหรียญที่ถืออยู่ เหรียญที่มีเจ้าของกลุ่มเดียวกันจึงถูกขายพร้อมกันโดยไม่เกี่ยวกับข่าวของเหรียญนั้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่มีเจ้าของกลุ่มเดียวกัน ขยับไปด้วยกันมากกว่าเหรียญที่มูลค่าตลาดใกล้กันแต่เจ้าของคนละกลุ่ม หลังหักการขยับตามตลาดรวมแล้ว
  2. ความต่างในข้อ 1 ชัดขึ้นในวันที่มีการบังคับปิดสถานะก้อนใหญ่ และจางลงในวันปกติ
  3. หลังวันแบบนั้น ส่วนที่เหรียญขยับเกินเพื่อนที่เจ้าของคนละกลุ่ม กลับภายในไม่กี่วัน ถ้าเป็นข่าวจริงของกลุ่มเหรียญนั้น ส่วนต่างจะไม่กลับ
- **ทดสอบเล็กสุด:** เลือกเหรียญ 30–50 ตัวบน chain เดียว เก็บรายการถือครองของ wallet ณ วันเดียว นับการถือร่วมแล้วปรับด้วยความนิยม (PPMI) เพื่อหาเพื่อนบ้านห้าอันดับแรกของแต่ละเหรียญ แล้วเทียบ correlation ของผลตอบแทนรายวันในสามเดือนถัดไป ระหว่างคู่ที่เป็นเพื่อนบ้านกับคู่ที่มูลค่าตลาดใกล้กันแต่ไม่ใช่เพื่อนบ้าน ยังไม่ใช้ Word2Vec และยังไม่สร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** รายการถือครองของ wallet รายเหรียญ ณ วันหนึ่ง: ข้อมูล on-chain สาธารณะ ดึงผู้ถืออันดับต้นได้จาก Blockscout โดยไม่ใช้ API key (ลองแล้ว 2026-12-10) รายการถือครองครบทุก address ยังต้องหาแหล่ง · ราคารายวันของเหรียญ: exchange ที่ผู้ใช้ใช้ · วันที่มีการบังคับปิดสถานะก้อนใหญ่: แหล่งยังต้องหา
- **คำถามตอนทดสอบ:**
  - การนับดิบได้ Spearman กับ residual correlation สูงกว่า PPMI ในการทดสอบมองย้อน (+0.245 เทียบ +0.176) ความนิยมของ token เองสัมพันธ์กับการขยับด้วยกันหลังหักตลาดไหม (research/tests/I-078/result.md)
  - ในวันที่ BTC ลงแรง เพื่อนบ้านจากการถือร่วมไม่ได้แยกจากตัวเทียบชัดขึ้น (+0.031 เทียบ +0.070 วันอื่น) ข้อมูลวันบังคับปิดสถานะจริงให้ภาพเดียวกันไหม
  - wallet หนึ่งใบไม่ใช่คนหนึ่งคน wallet ของ exchange และสัญญาอัจฉริยะถือแทนคนจำนวนมาก จะตัดหรือแยกกลุ่มนี้อย่างไร และผลเปลี่ยนไหมเมื่อตัด
  - เหรียญหลักและ stablecoin อยู่ในเกือบทุก wallet การปรับด้วยความนิยมพอไหม ตัวอย่างจำลองใน tools/idea_w2v_toy.py แสดงว่าถ้าไม่ปรับ ช่องเพื่อนบ้าน 60% ถูกตัวยอดนิยมครอง
  - ข้อมูลนี้ทุกคนเห็นเหมือนกัน ถ้าข้อ 1 และ 2 เป็นจริง การกลับตัวในข้อ 3 ยังเหลือหลังหักค่าธรรมเนียมและ funding ไหม ในกรอบถือ 2–15 วัน
  - เพื่อนบ้านจากการถือร่วมซ้ำกับการจัดกลุ่มตาม chain หรือประเภทของเหรียญแค่ไหน ถ้าซ้ำเกือบหมด ข้อมูล wallet ไม่ได้เพิ่มอะไร
  - ค้นสี่รอบแล้วไม่เจองานที่ทำแบบนี้ ซึ่งยังไม่ได้พิสูจน์ว่าไม่มี ควรค้นอีกรอบด้วยคำที่สาย on-chain ใช้ก่อนลงแรงทดสอบ
- **สถานะ:** ยังพิสูจน์ไม่ได้
- **ประวัติ:** 2026-12-10 ช่องที่ 7 ของสายนำร่อง Word2Vec (ต่อสายจาก 13F ไป wallet) · 2026-12-10 ดึงข้อมูลจริงมาดูวัตถุดิบ (ยังไม่ใช่การทดสอบ): ผู้ถือ 200 อันดับแรกของ token 24 ตัวบน Ethereum จาก Blockscout ด้วย tools/idea_onchain_coholding.py ข้อมูลอยู่ที่ research/data/onchain/holders-ethereum-2026-12-10.csv ที่เห็น: address ที่ติดอันดับหลาย token ที่สุดเกือบทั้งหมดเป็นกระเป๋า exchange, ตะกร้าที่ใช้นับได้มี 350 ใบ, นับดิบถูก CRV ครองและ PPMI แก้ได้, เพื่อนบ้านสามอันดับแรกอยู่กลุ่มเดียวกันตามที่จัดไว้ล่วงหน้า 36–47% เทียบกับเดาสุ่ม 13% ยังไม่ได้เทียบกับราคา คำทำนายทั้งสามข้อจึงยังไม่ได้ทดสอบ · 2026-12-10 ผู้ใช้สั่งทดสอบ ("ทำตามแนะนำทั้ง 3 ข้อ") เริ่มทดสอบคำทำนายข้อ 1 แบบมองย้อน 365 วัน แผนเขียนก่อนดึงราคาใน research/tests/I-078/result.md · 2026-12-10 [ตรวจ] คำตัดสิน ยังพิสูจน์ไม่ได้: เพื่อนบ้าน PPMI ขยับด้วยกันมากกว่าตัวขนาดใกล้กัน +0.067 (p = 0.001) แต่ทั้งตาราง Spearman +0.176 (p = 0.08) ผลพึ่งกลุ่ม meme ภาพการถือครองอยู่ท้ายช่วงราคา ขาดการทดสอบไปข้างหน้า (ราคา 2026-12-11 ถึง 2027-03-10) จักรวาลที่ใหญ่กว่า และข้อมูลวันบังคับปิดสถานะ
- **บทเรียนและไอเดียลูก:** การทดสอบมองย้อนรอบแรก (2026-12-10) เห็นคำทำนายข้อ 1 เฉพาะแบบเทียบเพื่อนบ้านกับตัวขนาดใกล้กัน และผลมาจาก SHIB, PEPE, FLOKI เป็นหลัก การนับดิบไม่แพ้ PPMI ลองไปสามรูปแบบ ยังไม่มีไอเดียลูก

### I-079

**ความหนาแน่นของพื้นที่ข้อความในธีม crypto: ธีมที่เหรียญเขียนเอกสารเหมือนกันมากขึ้น ขยับพร้อมกันแล้วกลับตัวพร้อมกัน**

- **ที่มา:** [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), I-072 (ความหนาแน่นของกราฟ residual ภายในธีมเป็นตัววัดความแออัด), I-037 (แนวคิดฮิตที่โผล่ใหม่ใน 10-K)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q4, Q1
- **กลไกที่สมมติ:** Salton วัดว่าเอกสารในพื้นที่ดัชนีกระจุกกันแค่ไหน และเสนอว่าพื้นที่ที่หนาแน่นแยกเอกสารออกจากกันได้ยาก ไอเดียนี้ใช้ความหนาแน่นเดียวกันวัดสิ่งอื่น คือความแออัดของธีม เมื่อธีมหนึ่งร้อน (เช่น AI agent หรือ RWA) ทีมโปรเจกต์ใหม่และโปรเจกต์เก่าที่ปรับตัวเขียนคำอธิบายด้วยคำชุดเดียวกัน เพื่อให้เข้า category ของเว็บรวบรวมข้อมูลและเข้าตะกร้าของเทรดเดอร์ที่ไล่ธีม เทรดเดอร์ที่ซื้อทั้งตะกร้าไม่ได้แยกเหรียญตามพื้นฐาน เหรียญในกลุ่มที่หนาแน่นจึงขึ้นพร้อมกัน เมื่อเงินไล่ธีมออก หรือสถานะ leverage ถูกบังคับปิด ตะกร้าทั้งตะกร้าถูกขายพร้อมกัน ส่วนที่ขยับเกินเพราะตะกร้ากลับในไม่กี่วัน ส่วนที่มาจากข่าวของเหรียญเองไม่กลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ค่าเฉลี่ย cosine ระหว่างคำอธิบายของเหรียญในธีมเดียวกัน (ความหนาแน่นของธีม) ที่เพิ่มขึ้นในเดือนหนึ่ง ตามมาด้วย correlation ของผลตอบแทนรายวันหลังหัก BTC ภายในธีมที่สูงขึ้นในเดือนถัดไป
  2. หลังวันที่ทั้งธีมลงแรง (ผลตอบแทนเฉลี่ยของธีมต่ำกว่า −2 sd) ธีมที่หนาแน่นสูงกลับตัวใน 2–10 วันมากกว่าธีมที่หนาแน่นต่ำ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ภายในธีมเดียวกัน เหรียญที่อยู่กลางกลุ่มหนาแน่น (ใกล้ centroid) กลับตัวมากกว่าเหรียญชายขอบ ทั้งที่ป้าย category เหมือนกัน ถ้าการขยับร่วมมาจากข่าวพื้นฐานของธีม ระยะจาก centroid ไม่ควรเกี่ยว
- **ทดสอบเล็กสุด:** เลือก 5 ธีมจาก category ของ CoinGecko เก็บคำอธิบายเหรียญภาพเดียว ณ ปัจจุบัน ทำ tf-idf กับ cosine หาความหนาแน่นของแต่ละธีมและระยะของแต่ละเหรียญจาก centroid แล้วทดสอบข้อ 3 ก่อน ด้วย event study ของวันที่ธีมลงแรงในหนึ่งปีที่ผ่านมา เทียบการกลับตัว 2–10 วันของเหรียญใกล้ centroid กับเหรียญชายขอบ ข้อ 1 ต้องมีภาพคำอธิบายย้อนหลังหลายเดือน จึงทำทีหลัง
- **ข้อมูลที่ต้องใช้:** คำอธิบายเหรียญและ category: CoinGecko API (ฟรีแบบจำกัดจำนวนครั้ง ไม่มีประวัติคำอธิบายย้อนหลัง ต้องใช้ Wayback Machine หรือเก็บไปข้างหน้า) · ราคารายวัน: API สาธารณะของ exchange ที่ผู้ใช้ใช้ (ฟรี) · วันที่มีการบังคับปิดสถานะก้อนใหญ่: แหล่งยังต้องหา (เหมือน I-078)
- **คำถามตอนทดสอบ:**
  - คำอธิบายบน CoinGecko เขียนโดยใครและอัปเดตบ่อยแค่ไหน ถ้าไม่ได้เปลี่ยนตามธีม ความหนาแน่นที่วัดได้คงที่และข้อ 1 ทดสอบไม่ได้ (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Salton เสนอความหนาแน่นเป็นตัววัดคุณภาพของดัชนีการค้นคืน ไม่ได้ผูกกับพฤติกรรมของคน การยืมไปวัดความแออัดเป็นสมมติฐานของเราเอง ตัววัดความแออัดแบบอื่น เช่น ความหนาแน่นของกราฟ residual ใน I-072 ให้ผลไปทางเดียวกันไหม (ที่มา: การ์ด Salton บทคัดย่อ, I-072)
  - การทดสอบมองย้อนของ I-078 พบว่าผลพึ่งกลุ่ม meme ธีมที่หนาแน่นสูงซ้ำกับกลุ่ม meme แค่ไหน ถ้าตัดกลุ่ม meme แล้วผลยังอยู่ไหม (ที่มา: research/tests/I-078/result.md)
  - ค่าธรรมเนียม spread และ funding ของการถือ 2–10 วันในเหรียญเล็กกินส่วนที่กลับตัวไปเท่าไร (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1975-salton-vector-space.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-080

**ดัชนีธีมที่คัดหุ้นด้วยการนับคำ: หุ้นที่ข้อความเพิ่งข้ามเกณฑ์ถูกซื้อบังคับในวันปรับดัชนี แล้วกลับตัว**

- **ที่มา:** [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ความรู้ทั่วไปของผู้ช่วย: ดัชนีธีมบางตัวใช้ NLP อ่านเอกสารบริษัทเพื่อคัดสมาชิก ยังไม่ได้ตรวจว่าตัวไหนและใช้กฎอะไร, I-076 (เข้าเฉพาะวันที่การปรับดัชนีมีผล)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** Salton และ Loughran & McDonald ใช้น้ำหนักคำตัดสินว่าเอกสารพูดถึงเรื่องอะไร ดัชนีธีมบางตัว (เช่น AI, blockchain, หุ่นยนต์) ใช้หลักเดียวกันคัดสมาชิก คือให้คะแนนบริษัทตามความถี่หรือน้ำหนักของคำในเอกสารบริษัท แล้วรับเฉพาะบริษัทที่คะแนนเกินเกณฑ์ เมื่อบริษัทหนึ่งเพิ่มคำของธีมลงใน 10-K หรือรายงานจนคะแนนข้ามเกณฑ์ ETF ที่อ้างอิงดัชนีนั้นถูกบังคับซื้อในวันที่การปรับดัชนีมีผล ไม่ว่าราคาจะเป็นเท่าไร คนที่รู้ล่วงหน้าคือคนที่คำนวณคะแนนตามวิธีของดัชนีได้เอง ผู้ดูแลกองทุนดัชนีต้องซื้อตามกำหนด ราคาถูกดันในวันมีผล แล้วกลับเมื่อแรงซื้อหมด เพราะพื้นฐานของบริษัทไม่ได้เปลี่ยนตามคำที่เพิ่ม
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นที่คะแนนคำข้ามเกณฑ์ก่อนรอบปรับดัชนี มีผลตอบแทนผิดปกติเป็นบวกช่วงวันประกาศรายชื่อถึงวันมีผล และกลับตัวใน 2–15 วันหลังวันมีผล
  2. ขนาดของการดันแปรตามมูลค่าที่ ETF ต้องซื้อหารด้วยมูลค่าซื้อขายเฉลี่ยรายวันของหุ้น
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: หุ้นที่คะแนนเกือบถึงเกณฑ์ (ใช้คำของธีมพอๆ กันแต่ไม่ถูกเลือก) ไม่มีการดันและการกลับตัวในช่วงเดียวกัน ถ้าราคาขึ้นเพราะตลาดชอบธีมที่บริษัทเพิ่งพูดถึง ทั้งสองกลุ่มควรขึ้นพอๆ กัน และควรขึ้นตั้งแต่วันยื่นเอกสาร ไม่ใช่วันปรับดัชนี
- **ทดสอบเล็กสุด:** หาดัชนีธีมหนึ่งตัวที่เปิดเผยว่าคัดด้วยข้อความและมีประวัติรายชื่อสมาชิก ดึงรายชื่อเข้าออกย้อนหลัง 3–5 รอบ ทำ event study รอบวันประกาศและวันมีผล เทียบกับหุ้นที่มีคำของธีมใน 10-K แต่ไม่ถูกเลือก (นับคำเองด้วย tf-idf จาก EDGAR) ยังไม่ต้องเลียนวิธีคัดให้ครบ
- **ข้อมูลที่ต้องใช้:** เอกสารวิธีคำนวณดัชนีและประวัติสมาชิก: เว็บผู้ทำดัชนีหรือผู้ออก ETF (มักฟรี ยังไม่ได้ตรวจ) · holdings รายวันของ ETF: เว็บผู้ออก (ฟรี) · 10-K: EDGAR (ฟรี) · ราคารายวันหุ้นสหรัฐฯ: แหล่งฟรีหรือ CRSP (ต้องซื้อ)
- **คำถามตอนทดสอบ:**
  - ดัชนีธีมตัวไหนคัดด้วยข้อความจริง และใช้ข้อความจากเอกสารประเภทใด (10-K ข่าว หรือรายงานรายได้) ถ้าวิธีคัดใช้ข้อมูลรายได้ร่วมด้วย ต้องนิยามหุ้นที่เกือบถึงเกณฑ์ในข้อ 3 ใหม่ (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Loughran & McDonald เตือนว่าถ้าผู้บริหารรู้ว่ามีรายการคำที่มีผลต่อราคา จะเลี่ยงคำนั้น กรณีนี้แรงจูงใจกลับทิศ คือบริษัทเติมคำเพื่อเข้าดัชนี บริษัทที่เติมคำแบบนี้มีลักษณะร่วมไหม เช่น เพิ่งเพิ่มทุน (ที่มา: การ์ด Loughran & McDonald หน้า 44)
  - เงินใน ETF ธีมที่คัดด้วยข้อความมีขนาดพอจะดันราคาหุ้นที่สภาพคล่องสูงไหม หรือเห็นเฉพาะหุ้นเล็ก
  - การปรับดัชนีหลัก (S&P 500, MSCI) มีรูปแบบดันแล้วกลับ ดัชนีธีมให้รูปแบบเดียวกันในสเกลเล็กกว่าไหม และหลังดัชนีเหล่านี้เปิดตัวหลายปี ผลยังอยู่ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1975-salton-vector-space.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-081

**ข่าวเป็นคำค้น เหรียญเป็นเอกสาร: เหรียญที่เอกสารใกล้ข่าวแต่ไม่ถูกเอ่ยชื่อ ขยับตามช้า**

- **ที่มา:** [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [Indexing by Latent Semantic Analysis](papers/cards/1990-deerwester-lsa.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), I-031 (ข่าวของ sector แฝงเดินช้ากว่า sector ตามป้าย)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** ในงานของ Salton คำค้นกับเอกสารอยู่ในพื้นที่เดียวกัน และเอกสารที่ใกล้คำค้นถูกคืนกลับแม้ชื่อไม่ตรงกัน ไอเดียนี้ใช้ข่าวหรือประกาศเป็นคำค้น (เช่น กฎหมาย stablecoin ฉบับใหม่ การอนุมัติ ETF ของเหรียญหนึ่ง การอัปเกรดของ chain) และใช้คำอธิบายของเหรียญเป็นเอกสาร เทรดเดอร์ส่วนใหญ่อ่านพาดหัวแล้วซื้อขายเหรียญที่ถูกเอ่ยชื่อทันที เหรียญที่ได้รับผลแบบเดียวกันแต่ไม่ถูกเอ่ยชื่อต้องรอให้มีคนเขียนบทวิเคราะห์ต่อ หรือรอให้ผู้ดูแลตะกร้าธีมเพิ่มเข้าไป ราคาจึงไล่ตามในวันต่อๆ มา ส่วนเหรียญที่ถูกเอ่ยชื่อถูกซื้อเกินในวันแรกและกลับบางส่วน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังข่าวใหญ่ เหรียญที่ไม่ถูกเอ่ยชื่อแต่ cosine กับข้อความข่าวอยู่กลุ่มบน มีผลตอบแทนหลังหัก BTC ไปทางเดียวกับข่าวในวันที่ 1–10 มากกว่าเหรียญที่ cosine ต่ำ
  2. เหรียญที่ถูกเอ่ยชื่อขยับมากในวันที่ 0 แล้วกลับบางส่วนใน 2–10 วัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในวันที่ 1–10 สองกลุ่มไปคนละทาง (กลุ่มไม่ถูกเอ่ยชื่อไปต่อ กลุ่มถูกเอ่ยชื่อกลับ) ถ้าเป็นแค่ beta ของธีม ทั้งสองกลุ่มควรขยับในวันที่ 0 พร้อมกัน ถ้าเป็นแค่การตอบสนองเกินเพราะความสนใจ ทั้งสองกลุ่มควรกลับ
- **ทดสอบเล็กสุด:** เลือกข่าว 20–30 ข่าวในสองปีที่ผ่านมาที่ระบุเวลาได้ ใช้ข้อความข่าวหนึ่งย่อหน้าเป็นคำค้น ทำ tf-idf cosine (แล้วลอง SBERT เป็นรูปแบบที่สอง) กับคำอธิบายเหรียญ 200 ตัว แบ่งเหรียญเป็นกลุ่มถูกเอ่ยชื่อ กลุ่มใกล้ข่าวแต่ไม่ถูกเอ่ยชื่อ และกลุ่มไกล แล้วดูผลตอบแทนสะสมวันที่ 0 และวันที่ 1–10
- **ข้อมูลที่ต้องใช้:** ข้อความข่าวพร้อมเวลา: ประกาศทางการและข่าวจากสำนักข่าว crypto (ฟรี เก็บเอง) · คำอธิบายเหรียญ: CoinGecko หรือเว็บโปรเจกต์ (ฟรี ภาพย้อนหลังจาก Wayback Machine) · ราคารายวัน: API ของ exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - คำอธิบายเหรียญเป็นภาพปัจจุบัน ถ้าใช้กับข่าวสองปีก่อน เหรียญที่แก้คำอธิบายหลังข่าวเพื่อเกาะกระแสจะถูกนับเป็นเหรียญใกล้ข่าว ต้องใช้ภาพก่อนวันข่าว (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 1)
  - การเลือกข่าวเองเสี่ยงเลือกเฉพาะข่าวที่จำได้ว่าราคาขยับ จะนิยามชุดข่าวล่วงหน้าแบบไหน เช่น ทุกประกาศของหน่วยงานกำกับหนึ่งแห่ง (ที่มา: ขั้น 4 ข้อ 2 ของสกิล)
  - Deerwester อ้างว่าคนสองคนเลือกคำหลักเดียวกันน้อยกว่า 20% ของครั้ง tf-idf ที่จับคำตรงพลาดเหรียญที่ใช้คำต่างจากข่าวแค่ไหน และ SBERT หรือ LSA จับเพิ่มได้เท่าไร (ที่มา: การ์ด LSA หน้า 392)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1975-salton-vector-space.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-082

**คู่ที่ LSA เชื่อมแต่คำนามตรงไม่เชื่อม: บริษัทที่ขายของเดียวกันด้วยศัพท์ต่างกัน ข่าวเดินช้าระหว่างกัน**

- **ที่มา:** [Indexing by Latent Semantic Analysis](papers/cards/1990-deerwester-lsa.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), I-002 (เทรดเฉพาะคู่ที่ตัวหาเส้นเชื่อมแบบใหม่เชื่อม แต่กลุ่มอุตสาหกรรมไม่เชื่อม), I-033
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** TNIC ดูว่าสองบริษัทมีคำนามตรงกันหรือไม่ บริษัทที่ขายของคล้ายกันแต่ใช้ศัพท์คนละชุด เช่น บริษัทเก่าที่เรียกสินค้าด้วยชื่อเดิม กับบริษัทใหม่ที่ใช้ศัพท์การตลาดใหม่ จึงไม่ถูกเชื่อม LSA ตั้งใจรวมคำที่มักอยู่ด้วยกันเป็นแนวคิดเดียว จึงเชื่อมคู่แบบนี้ได้ นักวิเคราะห์และกองทุนที่ใช้กลุ่มอุตสาหกรรมหรือ TNIC เป็นรายชื่อคู่แข่งไม่ได้ดูคู่นี้พร้อมกัน เมื่อบริษัทหนึ่งมีข่าว ราคาของอีกบริษัทจึงปรับตามช้าจนกว่าข่าวของมันเองจะออก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในคู่ที่ LSA cosine อยู่กลุ่มบนแต่ TNIC ไม่เชื่อม ผลตอบแทนเดือนนี้ของขาหนึ่งทำนายผลตอบแทนเดือนหน้าของอีกขา (lead-lag) มากกว่าในคู่ที่ทั้งสองวิธีเชื่อม
  2. ในคู่ที่ทั้งสองวิธีเชื่อม correlation ของผลตอบแทนวันเดียวกันสูง แต่ lead-lag ต่ำ เพราะมีคนดูทั้งคู่พร้อมกันอยู่แล้ว
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: lead-lag ในคู่ที่สองวิธีไม่ตรงกันแรงขึ้นรอบวันประกาศงบของขาที่นำ และหายไปเมื่อสองขามีนักวิเคราะห์ร่วม ถ้าเป็นแค่ความเสี่ยงร่วมที่ไม่ได้วัด ไม่ควรขึ้นกับนักวิเคราะห์ร่วม
- **ทดสอบเล็กสุด:** ใช้ Item 1 ของ 10-K ปีเดียว ราว 1,000 บริษัท ทำ LSA 100 มิติ เทียบกับ TNIC-3 ปีเดียวกัน ทำตาราง 2×2 (LSA สูงหรือต่ำ × TNIC เชื่อมหรือไม่เชื่อม) แล้ววัด lead-lag รายเดือนในปีถัดไปของแต่ละช่อง
- **ข้อมูลที่ต้องใช้:** 10-K: EDGAR (ฟรี) · TNIC-3: Hoberg-Phillips Data Library (ฟรี) · ผลตอบแทนรายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรี · นักวิเคราะห์ร่วม: I/B/E/S (ต้องซื้อ) ใช้เฉพาะข้อ 3
- **คำถามตอนทดสอบ:**
  - ไอเดียนี้ซ้อนกับ I-002 และ I-033 ซึ่งใช้ embedding รุ่นใหม่ ในตัวอย่างเดียวกัน LSA เชื่อมคู่ชุดเดียวกับ embedding รุ่นใหม่ไหม ถ้าใช่ ไอเดียนี้คือ baseline ที่ถูกกว่าของ I-002
  - สไลด์สอนของ Phillips บอกว่า TNIC ใช้แค่มีคำหรือไม่มีคำ (0/1) ถ้าตัวงานใช้น้ำหนักแบบอื่น ช่อง TNIC ไม่เชื่อมแต่ LSA เชื่อมจะเล็กลงแค่ไหน (ที่มา: การ์ด TNIC สไลด์ 26 ยังไม่ได้ตรวจกับตัวงาน)
  - Deerwester ทดสอบกับชุดเอกสารราวพันฉบับ (MED 1,033 ฉบับ) การเลือก k ราว 100 ใช้กับ 10-K หลายพันฉบับได้ไหม ผลไวต่อ k แค่ไหน ควรกำหนด k ก่อนดูผล (ที่มา: การ์ด LSA หน้า 391 และ 400)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1990-deerwester-lsa.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-002?
- **บทเรียนและไอเดียลูก:** –

### I-083

**ส่วนที่ LSA สร้างกลับไม่ได้คือความเฉพาะตัว: สมาชิก sector ETF ที่ข้อความไม่เหมือนกลุ่ม กลับตัวแรงหลังวันเงินไหลออก**

- **ที่มา:** [Indexing by Latent Semantic Analysis](papers/cards/1990-deerwester-lsa.md), [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), I-054 (ตะกร้า ETF ที่ไม่ตรงกับคู่แข่งตามเว็บ), I-032 (บริษัทที่อยู่ผิดกลุ่ม)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Deerwester ตั้งใจให้พื้นที่ k มิติสร้างเมทริกซ์เดิมกลับได้ไม่ครบ เพราะถือว่าส่วนที่เหลือเป็น noise สำหรับบริษัท ส่วนที่เหลือคือสิ่งที่บริษัทพูดถึงตัวเองแต่ไม่มีใครในกลุ่มพูดเหมือน ใกล้กับสิ่งที่ Hoberg & Phillips 2010 เรียกว่าศักยภาพที่จะมีผลิตภัณฑ์เฉพาะ ในวันที่ sector ETF ถูกไถ่ถอนมาก ผู้ดูแล ETF ขายหุ้นทุกตัวในตะกร้าตามน้ำหนัก ไม่ได้ดูว่าหุ้นตัวไหนมีธุรกิจเหมือนกลุ่ม หุ้นที่เฉพาะตัวสูงถูกขายไปด้วยทั้งที่ข่าวของ sector เกี่ยวกับมันน้อย ราคาจึงเบี่ยงโดยไม่มีพื้นฐานรองรับ และกลับเมื่อคนที่ดูพื้นฐานเข้ามาซื้อ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันที่ sector ETF มีเงินไหลออกสูง (กลุ่มบน 5% ของวัน) สมาชิกที่ residual ของ LSA สูงกลับตัวใน 2–10 วันมากกว่าสมาชิกที่ residual ต่ำ
  2. ในวันประกาศงบของบริษัทใหญ่ของ sector (ข่าวพื้นฐานของกลุ่ม) สมาชิกที่ residual สูงขยับตามน้อยกว่าสมาชิกที่ residual ต่ำ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ข้อ 1 และข้อ 2 เกิดพร้อมกัน คือหุ้นเฉพาะตัวไม่ค่อยตามข่าวของกลุ่ม แต่ตาม flow ของกลุ่มแล้วกลับ ถ้าหุ้นเฉพาะตัวแค่มี beta กับกลุ่มต่ำ ควรขยับน้อยทั้งในวันข่าวและวัน flow
- **ทดสอบเล็กสุด:** เลือก sector ETF สหรัฐฯ 3–5 ตัว ทำ LSA บน Item 1 ของสมาชิก คำนวณ residual ของแต่ละบริษัท (ระยะระหว่าง vector เดิมกับที่สร้างกลับจาก k มิติ) หาวันที่จำนวนหน่วยลดลงมากที่สุด แล้วเทียบการกลับตัว 2–10 วันของสมาชิก residual สูงกับต่ำ
- **ข้อมูลที่ต้องใช้:** holdings และจำนวนหน่วยรายวันของ ETF: เว็บผู้ออก (ฟรี ประวัติจำนวนหน่วยย้อนหลังอาจต้องเก็บเองหรือซื้อ) · 10-K: EDGAR (ฟรี) · ราคารายวัน: แหล่งฟรีหรือ CRSP
- **คำถามตอนทดสอบ:**
  - residual ของ LSA สูงเพราะบริษัทเฉพาะตัว หรือเพราะ 10-K ยาวและมีคำหายากมาก ต้องคุมความยาวเอกสารไหม (ที่มา: การ์ด Lazy Prices หน้า 2 บอกว่า 10-K ยาวขึ้นราว 6 เท่าตั้งแต่ปี 1995)
  - ไอเดียนี้ใกล้ I-054 และ I-032 ซึ่งวัดความไม่ตรงด้วยคู่แข่งจากเว็บและ embedding ตัววัดแบบไหนแยกผลในข้อ 3 ได้ชัดกว่า
  - จำนวนหน่วยที่ลดลงเป็นตัวแทนของการขายจริงได้แค่ไหน เพราะการไถ่ถอนแบบส่งหุ้นคืน (in-kind) อาจไม่ทำให้เกิดการขายในตลาด (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1990-deerwester-lsa.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-084

**LSA บนเมทริกซ์ wallet × เหรียญ: แทนการนับถือร่วมดิบและ PPMI ของ I-078 ด้วยปัจจัยแฝงไม่กี่มิติ**

- **ที่มา:** [Indexing by Latent Semantic Analysis](papers/cards/1990-deerwester-lsa.md), I-078 (wallet เป็นตะกร้า), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตลาด, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** LSA ถือว่าเมทริกซ์คำ × เอกสารเดิมเป็นหลักฐานที่ผู้เขียนเรียกว่า unreliable เพราะคนใช้คำไม่ตรงกัน จึงบีบให้เหลือปัจจัยแฝง ข้อมูล on-chain มีปัญหาคล้ายกัน wallet หนึ่งใบไม่ใช่คนหนึ่งคน คนหนึ่งคนกระจายเหรียญหลาย wallet และ wallet ของ exchange ถือแทนคนจำนวนมาก การนับถือร่วมตรงๆ จึงมี noise สูง กลไกราคายังเป็นแบบ I-078 คือกลุ่มเจ้าของเดียวกันถูกเรียกหลักประกันหรือถอนเงินพร้อมกัน จึงขายเหรียญที่ตนถือพร้อมกันโดยไม่สนข่าวของเหรียญ ปัจจัยแฝงจาก SVD ควรจับ “กลุ่มเจ้าของ” ได้ใกล้กว่าการนับดิบ เพราะรวม wallet ที่ถือชุดคล้ายกันเข้าด้วยกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เพื่อนบ้านในพื้นที่ SVD ขยับด้วยกันหลังหักตลาดในช่วงราคาไปข้างหน้า (หลังวันที่ถ่ายภาพการถือครอง) มากกว่าเพื่อนบ้านจากการนับดิบและจาก PPMI
  2. ความต่างในข้อ 1 ยังอยู่เมื่อตัดกลุ่ม meme ออก
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ความได้เปรียบของ SVD ชัดขึ้นในวันที่มีการบังคับปิดสถานะก้อนใหญ่ ถ้า SVD แค่ลด noise ทั่วไป ความได้เปรียบควรเท่ากันทุกวัน
- **ทดสอบเล็กสุด:** ใช้ข้อมูลผู้ถือ 200 อันดับแรกของ token 24 ตัวที่ I-078 เก็บไว้แล้ว ทำ SVD ของเมทริกซ์ wallet × token หลังตัด wallet ของ exchange ลอง k = 3, 5, 8 (กำหนดชุดนี้ไว้ก่อนดูผล เพราะ token มีน้อย) เทียบ Spearman ระหว่างความคล้ายกับ residual correlation ในช่วงราคาไปข้างหน้า กับผลเดิมของการนับดิบ (+0.245) และ PPMI (+0.176)
- **ข้อมูลที่ต้องใช้:** research/data/onchain/holders-ethereum-2026-12-10.csv (มีแล้ว) · Blockscout (ฟรี ไม่ใช้ API key) · ราคารายวัน: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - ในการทดสอบมองย้อนของ I-078 การนับดิบได้ Spearman สูงกว่า PPMI การบีบด้วย SVD ไปทางไหนในจักรวาล 24 token (ที่มา: research/tests/I-078/result.md)
  - Deerwester ใช้ k ราว 100 กับคำหลายพันคำ เมื่อมี token แค่ 24 ตัว k ต้องเล็กมาก ผลไวต่อ k แค่ไหน (ที่มา: การ์ด LSA บทคัดย่อ)
  - ควรตัด wallet ของ exchange และสัญญาอัจฉริยะก่อน SVD หรือปล่อยให้ SVD แยกเป็นปัจจัยหนึ่งเอง ผลเปลี่ยนไหม (ที่มา: I-078 คำถามตอนทดสอบ)
  - ข้อมูลวันบังคับปิดสถานะยังไม่มีแหล่ง ข้อ 3 จึงยังทดสอบไม่ได้ (ที่มา: I-078)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1990-deerwester-lsa.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-078?
- **บทเรียนและไอเดียลูก:** –

### I-085

**เหรียญที่เขียนเอกสารใหม่เข้าหาธีมร้อน: การถูกเพิ่มเข้า category ดันราคา แล้วกลับถ้าโค้ดไม่ได้เปลี่ยนตาม**

- **ที่มา:** [Distributed Representations of Sentences and Documents (Paragraph Vector / Doc2Vec)](papers/cards/2014-le-doc2vec.md), [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), I-026 (embedding เคลื่อนออกจากกลุ่มเดิม ทำนายการเปลี่ยนรหัส GICS), I-037
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, รวมสองงาน
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** Paragraph Vector ให้ vector ของเอกสารใหม่ได้โดยตรึงโมเดลเดิมไว้ เอกสารฉบับใหม่ของโปรเจกต์เดิมจึงวางลงในพื้นที่เดียวกับฉบับเก่า และวัดได้ว่าเคลื่อนไปทางไหน เมื่อธีมหนึ่งร้อน โปรเจกต์บางตัวเขียน docs และหน้าเว็บใหม่ให้ฟังเป็นธีมนั้น (rebrand) เว็บรวบรวมข้อมูลเพิ่มเหรียญเข้า category ใหม่ เทรดเดอร์ที่ไล่ธีมและบอตที่ซื้อทั้ง category ซื้อตาม ราคาขึ้นทั้งที่ธุรกิจยังเหมือนเดิม คนที่รู้ช้าคือคนที่ไม่ได้ดูว่าโค้ดเปลี่ยนตามหรือไม่ เมื่อเงินไล่ธีมย้ายไปที่อื่น ราคาของเหรียญที่เปลี่ยนแค่คำกลับ ส่วนเหรียญที่โค้ดเปลี่ยนจริงไม่กลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่ vector ของเอกสารเคลื่อนเข้าหา centroid ของธีมร้อนมากที่สุดในไตรมาส มีปริมาณซื้อขายผิดปกติและผลตอบแทนบวกในสัปดาห์ที่ถูกเพิ่มเข้า category ใหม่
  2. ในเหรียญกลุ่มนั้น ผลตอบแทน 5–30 วันหลังถูกเพิ่มเข้า category ติดลบเมื่อเทียบกับเหรียญที่ไม่ได้ rebrand
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: การกลับตัวในข้อ 2 เกิดเฉพาะเหรียญที่ repository บน GitHub ไม่มี commit ใหม่ในส่วนที่เกี่ยวกับธีม ถ้าการ rebrand คือการเปลี่ยนธุรกิจจริง ราคาไม่ควรกลับไม่ว่าโค้ดจะเปลี่ยนหรือไม่
- **ทดสอบเล็กสุด:** เลือกธีมร้อนหนึ่งธีมในหนึ่งปีที่ผ่านมา ดึงคำอธิบายหรือหน้า docs ของเหรียญ 100–200 ตัวจาก Wayback ก่อนและหลังธีมเริ่ม ทำ PV-DBOW ผสม PV-DM ตามคำแนะนำของผู้เขียน และ tf-idf เป็น baseline วัดการเคลื่อนเข้าหาธีม แล้วจับวันที่ถูกเพิ่มเข้า category กับจำนวน commit ใน repository ช่วงเดียวกัน
- **ข้อมูลที่ต้องใช้:** เอกสารย้อนหลัง: Wayback Machine (ฟรี) หรือประวัติ commit ของ repository docs บน GitHub (ฟรี) · วันที่ถูกเพิ่มเข้า category: ยังต้องหา (อาจต้องเก็บภาพ category รายวันไปข้างหน้า) · GitHub API: ฟรี จำกัดจำนวนครั้ง · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - Le & Mikolov ได้ vector ของเอกสารใหม่จากการรัน gradient descent อีกรอบ ผลขึ้นกับการสุ่มและจำนวนรอบ การเคลื่อนที่วัดได้เป็นการเปลี่ยนจริงหรือ noise ของการฝึก ต้องวัดซ้ำหลาย seed (ที่มา: การ์ด Doc2Vec หัวข้อ 2.2)
  - ไอเดียนี้ใกล้ I-026 ในหุ้น GICS มีเงินที่ต้องตามรหัส ส่วน category ของเว็บรวบรวมข้อมูล crypto มีเงินที่ถูกบังคับตามจริงไหม หรือเป็นแค่ความสนใจ
  - commit บน GitHub วัดการเปลี่ยนธุรกิจได้แค่ไหน โปรเจกต์ที่พัฒนาใน repository ส่วนตัวจะถูกนับเป็นไม่เปลี่ยน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-le-doc2vec.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-086

**สองโมเดลให้เพื่อนบ้านไม่ตรงกัน: บริษัทที่ตัวตนกำกวมถูก flow ของสองกลุ่มลากสลับกัน**

- **ที่มา:** [Distributed Representations of Sentences and Documents (Paragraph Vector / Doc2Vec)](papers/cards/2014-le-doc2vec.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), I-036 (บริษัทสะพานใน MST), I-040 (หุ้นที่มีสองตัวตน)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Le & Mikolov เสนอสองแบบ คือ PV-DM ที่ใช้คำข้างเคียง และ PV-DBOW ที่คล้าย skip-gram และแนะนำให้ใช้ร่วมกันเพราะแต่ละแบบเห็นเอกสารไม่เหมือนกัน สำหรับบริษัทส่วนใหญ่ เพื่อนบ้านจากสองแบบ (และจาก TNIC) ตรงกัน บริษัทที่เพื่อนบ้านจากแต่ละวิธีไม่ตรงกันคือบริษัทที่ตัวตนกำกวม เช่น มีสองธุรกิจ หรือกำลังเปลี่ยนธุรกิจ นักลงทุนแต่ละกลุ่มจัดมันไว้คนละกลุ่ม กองทุนธีมหนึ่งถือมันในฐานะสมาชิกกลุ่ม A อีกกองถือในฐานะกลุ่ม B ราคาจึงถูก flow ของสองกลุ่มลากสลับกัน และส่วนที่ถูกลากกลับเมื่อ flow ของกลุ่มนั้นหมด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่เพื่อนบ้านสิบอันดับแรกจากสองวิธีซ้อนกันน้อย มี beta ต่อกลุ่มเพื่อนบ้านแต่ละกลุ่มที่แกว่งระหว่างหน้าต่าง 60 วันมากกว่าบริษัทที่เพื่อนบ้านตรงกัน
  2. หลังวันที่กลุ่มเพื่อนบ้านกลุ่มหนึ่งขยับแรงจาก flow (เช่น ETF ของกลุ่มนั้นมีเงินไหลออกมาก) บริษัทที่กำกวมกลับตัวใน 2–10 วันมากกว่าสมาชิกหลักของกลุ่ม
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในวันข่าวพื้นฐานของกลุ่ม บริษัทที่กำกวมตามข่าวเพียงบางส่วนและไม่กลับ แต่ในวัน flow ตามเต็มแล้วกลับ ถ้าความกำกวมเป็นแค่ noise ของโมเดล วันข่าวกับวัน flow ไม่ควรต่างกัน
- **ทดสอบเล็กสุด:** ทำ PV-DM และ PV-DBOW บน Item 1 ของ 10-K ปีเดียว (เช่นด้วย gensim) หาเพื่อนบ้านสิบอันดับแรก วัดการซ้อนกันของสองวิธีและกับ TNIC แล้วทดสอบข้อ 1 ด้วย rolling beta รายวันในปีถัดไป
- **ข้อมูลที่ต้องใช้:** 10-K: EDGAR (ฟรี) · TNIC: Hoberg-Phillips (ฟรี) · ราคา: แหล่งฟรีหรือ CRSP · flow ของ ETF: เว็บผู้ออก (ฟรีบางส่วน)
- **คำถามตอนทดสอบ:**
  - ความไม่ตรงกันของสองแบบอาจมาจากการฝึกที่ไม่นิ่ง ไม่ใช่ตัวตนของบริษัท บริษัทเดิมยังกำกวมเมื่อฝึกใหม่ด้วย seed อื่นไหม (ที่มา: การ์ด Doc2Vec หัวข้อ 2.2)
  - ไอเดียนี้ซ้อนกับ I-036 (บริษัทสะพานที่ราคาควรเป็นค่าผสมของสองกลุ่ม) ถ้าบริษัทสะพานใน MST กับบริษัทกำกวมตามนิยามนี้เป็นชุดเดียวกัน ควรรวมเป็นไอเดียเดียว
  - Le & Mikolov ทดสอบกับรีวิวหนังและประโยค การ์ดยังไม่ได้อ่านรายละเอียดหัวข้อ 3.1–3.2 พฤติกรรมของ Paragraph Vector กับเอกสารยาวแบบ 10-K ยังไม่รู้ (ที่มา: การ์ด Doc2Vec สถานะการตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-le-doc2vec.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-036?
- **บทเรียนและไอเดียลูก:** –

### I-087

**ข้อเสนอ governance ที่ไม่เหมือนข้อเสนอเก่า: แรงขายจาก treasury ที่มาตามเวลาทำงานจริงของข้อเสนอ**

- **ที่มา:** [Distributed Representations of Sentences and Documents (Paragraph Vector / Doc2Vec)](papers/cards/2014-le-doc2vec.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วยเรื่อง DAO, Snapshot และ timelock ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** ข้อเสนอส่วนใหญ่ของ DAO เป็นเรื่องซ้ำๆ เช่น ปรับพารามิเตอร์หรือให้ทุนเล็กๆ vector ของข้อเสนอเหล่านี้อยู่ใกล้กัน ข้อเสนอที่อยู่ไกลจากประวัติของ DAO เดียวกันมักเป็นเรื่องใหม่ที่เปลี่ยนอุปทาน เช่น ขายเหรียญใน treasury เพื่อแลกเป็น stablecoin เพิ่ม emission หรือปลดล็อกเหรียญของทีม เมื่อผ่านโหวต การทำงานจริงถูกล็อกไว้ด้วย timelock หรือรอ multisig ถึงเวลาที่กำหนด แล้ว treasury หรือผู้รับเหรียญขายตามแผนโดยไม่สนราคา ผู้ถือส่วนใหญ่ไม่อ่าน forum และรู้ตอนเห็นเหรียญถูกโอนเข้า exchange แรงขายจึงกระจุกรอบเวลาทำงานจริง แล้วราคาฟื้นเมื่อการขายจบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ข้อเสนอที่ระยะห่างจากข้อเสนอเก่าของ DAO เดียวกัน (novelty) สูง ตามมาด้วยปริมาณการโอนเหรียญเข้า exchange ที่สูงขึ้นหลังเวลาทำงานจริง
  2. ผลตอบแทนผิดปกติติดลบช่วงตั้งแต่ปิดโหวตถึงเวลาทำงานจริงบวกไม่กี่วัน และฟื้นบางส่วนใน 5–15 วันหลังการขายจบ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลกระจุกที่เวลาทำงานจริง ไม่ใช่วันโพสต์ข้อเสนอ ถ้าเป็นข่าวร้ายที่ตลาดรับรู้ ราคาควรปรับในวันโพสต์หรือวันปิดโหวต และไม่ฟื้น
- **ทดสอบเล็กสุด:** ดึงข้อเสนอทั้งหมดของ DAO 10–20 แห่งจาก Snapshot (และ Tally สำหรับโหวต on-chain) ทำ embedding (PV-DBOW หรือ SBERT กำหนดไว้ก่อน) วัด novelty เทียบข้อเสนอก่อนหน้าของ DAO เดียวกัน คัดข้อเสนอ novelty สูงที่ผ่านโหวต 30–50 ข้อ ทำ event study รอบสามเวลา คือวันโพสต์ วันปิดโหวต และเวลาทำงานจริง
- **ข้อมูลที่ต้องใช้:** Snapshot GraphQL API (ฟรี ยังไม่ได้ลองจาก environment นี้) · Tally หรือข้อมูล on-chain ของสัญญา governor (ฟรี) · การโอนเข้า exchange: Blockscout หรือ explorer (ฟรี) · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - โหวตบน Snapshot เป็นแบบ off-chain ที่ไม่บังคับให้ทำตาม เวลาทำงานจริงต้องดูจากธุรกรรมของ multisig จะระบุได้อย่างเป็นระบบไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - novelty สูงอาจเป็นข้อเสนอที่เพิ่มแรงซื้อ เช่น buyback ต้องแยกทิศตามประเภทข้อเสนอก่อน (ดูไอเดีย buyback จากการ์ด SBERT ในรอบเดียวกัน)
  - Le & Mikolov พบว่าการใช้ PV-DM ร่วมกับ PV-DBOW นิ่งกว่าในงานของเขา ข้อเสนอ DAO สั้นและใช้ศัพท์เฉพาะ จะใช้ embedding แบบไหนต้องกำหนดไว้ก่อนดูผล (ที่มา: การ์ด Doc2Vec หัวข้อ 2.3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2014-le-doc2vec.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-088

**การเปลี่ยนที่ bag of words มองไม่เห็น: ประโยคที่คำเกือบเหมือนเดิมแต่ความหมายเปลี่ยน ใน 10-K ปีต่อปี**

- **ที่มา:** [Attention Is All You Need (Transformer)](papers/cards/2017-vaswani-transformer.md), [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Lazy Prices วัดการเปลี่ยนของ 10-K ด้วยคำ คือ cosine, Jaccard และการนับคำที่เพิ่มหรือลบ Transformer ให้ตัวแทนของคำที่ขึ้นกับคำรอบข้าง จึงเห็นการเปลี่ยนที่คำแทบไม่ต่าง เช่น “we may experience supply disruptions” กลายเป็น “we have experienced supply disruptions” หรือคำปฏิเสธที่หายไปหนึ่งคำ นักลงทุนที่ใช้ตัววัดแบบนับคำ รวมถึงกองทุนเชิงปริมาณที่ทำตาม Lazy Prices หลังงานเผยแพร่ ไม่เห็นการเปลี่ยนแบบนี้ ข่าวในประโยคเหล่านี้จึงเข้าราคาช้ากว่าการเปลี่ยนที่นับคำเห็น จนกว่าเหตุการณ์จริงจะถูกรายงานในงบหรือข่าว
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่ตัววัดแบบคำบอกว่าเปลี่ยนน้อย (Sim_Cosine สูง) แต่ตัววัดจาก embedding ระดับประโยคบอกว่าเปลี่ยนมาก มีผลตอบแทน 1–6 เดือนถัดไปต่ำกว่าบริษัทที่สองตัววัดบอกว่าเปลี่ยนน้อยทั้งคู่
  2. ผลในข้อ 1 ยังอยู่เมื่อใส่ตัววัดของ Lazy Prices ใน regression เดียวกัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลของการเปลี่ยนที่คำมองไม่เห็นไม่อ่อนลงหลังปี 2018 (ปีที่ Lazy Prices ออกเป็น NBER working paper) ขณะที่ผลของการเปลี่ยนที่คำเห็นอ่อนลง ถ้าทั้งสองมาจากความเสี่ยงชุดเดียวกัน ควรอ่อนลงพร้อมกันหรือไม่อ่อนลงทั้งคู่
- **ทดสอบเล็กสุด:** เลือกหมวด Risk Factors ของ 10-K ราว 500 บริษัทสองปีติดกัน จับคู่ประโยคปีนี้กับประโยคที่ใกล้ที่สุดของปีก่อนด้วย SBERT นับคู่ที่ Jaccard ของคำสูงแต่ cosine ของ SBERT ต่ำ (ความหมายเปลี่ยนโดยคำแทบไม่เปลี่ยน) รวมเป็นตัววัดต่อบริษัท แล้วจัดพอร์ตห้ากลุ่มแบบ Lazy Prices เข้าเดือนหลังวันยื่น ถือ 3 เดือน
- **ข้อมูลที่ต้องใช้:** 10-K: EDGAR (ฟรี) · โมเดล SBERT: sentence-transformers (ฟรี) · ผลตอบแทนรายเดือน: CRSP (ต้องซื้อ) หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - SBERT ถูกฝึกกับคู่ประโยคทั่วไป (SNLI, MultiNLI) ไวต่อการเปลี่ยนแบบ may เป็น have หรือการปฏิเสธแค่ไหน ควรทดสอบกับคู่ประโยคตัวอย่างก่อน (ที่มา: การ์ด SBERT หัวข้อ 3.1)
  - ถ้าใช้ LLM รุ่นใหม่แทน SBERT จะมีปัญหา lookahead ตามวันตัดข้อมูลของโมเดลไหม (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 1, I-006)
  - Lazy Prices บอกว่าตัววัดของตนไม่ได้อ่านความหมายหรือน้ำเสียง ถ้าตัววัดใหม่จับน้ำเสียงไปด้วย ผลอาจซ้ำกับตัววัดน้ำเสียงของ Loughran & McDonald ต้องคุมไหม (ที่มา: การ์ด Lazy Prices เชิงอรรถ 9)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-vaswani-transformer.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-089

**ความเสี่ยงที่ขยับขึ้นอันดับ: ลำดับของหัวข้อใน Risk Factors ที่ตัววัดแบบนับคำมองไม่เห็น**

- **ที่มา:** [Attention Is All You Need (Transformer)](papers/cards/2017-vaswani-transformer.md), [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), ความรู้ทั่วไปของผู้ช่วย: แนวทางของ SEC ให้เรียงความเสี่ยงที่สำคัญก่อน ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Transformer ต้องใส่ข้อมูลตำแหน่งเพิ่มเอง เพราะ attention อย่างเดียวไม่รู้ลำดับ ตัววัดของ Lazy Prices ก็ไม่รู้ลำดับเช่นกัน ถ้าบริษัทย้ายหัวข้อความเสี่ยงหนึ่งจากอันดับที่ 20 ขึ้นมาอันดับ 3 โดยไม่เปลี่ยนคำ cosine และ Jaccard แทบไม่ขยับ ทนายและฝ่ายบริหารที่เรียงความเสี่ยงรู้ว่าเรื่องไหนหนักขึ้น นักลงทุนที่อ่านเฉพาะข้อความที่เพิ่มใหม่ หรือดูตัววัดแบบนับคำ ไม่เห็นการย้ายนี้ ราคาจึงปรับเมื่อความเสี่ยงนั้นเกิดจริงในข่าวหรืองบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่มีหัวข้อความเสี่ยงขยับขึ้นอย่างน้อย 5 อันดับ มีผลตอบแทนผิดปกติติดลบใน 1–6 เดือนถัดไป เมื่อคุมตัววัดของ Lazy Prices แล้ว
  2. หัวข้อที่ขยับขึ้นมีโอกาสปรากฏใน 8-K หรือข่าวในปีถัดไปสูงกว่าหัวข้อที่อันดับคงที่
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลเกิดแม้ในบริษัทที่ Sim_Cosine ของหมวด Risk Factors สูงมาก (ข้อความแทบไม่เปลี่ยน) และทยอยเกิดหลังวันยื่น ถ้าตลาดอ่านลำดับอยู่แล้ว ผลควรอยู่ที่วันยื่นเอกสาร
- **ทดสอบเล็กสุด:** แยกหัวข้อย่อยของ Item 1A (หัวข้อตัวหนาหรือประโยคแรกของแต่ละข้อ) ของบริษัท 300–500 แห่งสองปีติดกัน จับคู่หัวข้อข้ามปีด้วย SBERT แล้วนับการขยับอันดับ ทำ event study รายเดือนหลังวันยื่น เทียบกลุ่มที่มีหัวข้อขยับขึ้นแรงกับกลุ่มที่ลำดับคงที่
- **ข้อมูลที่ต้องใช้:** 10-K Item 1A: EDGAR (ฟรี มีหมวด Risk Factors ใน 10-K ตั้งแต่ราวปี 2005 ตามความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ) · 8-K: EDGAR (ฟรี) · ผลตอบแทน: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - บริษัทเรียงความเสี่ยงตามความสำคัญจริงไหม หรือเรียงตามหมวดตายตัว ถ้าเรียงตามหมวด การขยับอันดับวัดการจัดหมวดใหม่ ไม่ใช่ความสำคัญ (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Lazy Prices มีตัววัดแยกสำหรับ Risk Factors (Section IV.B–C) และ Sim_Simple นับด้วยการเทียบแบบ diff ซึ่งนับการย้ายย่อหน้าเป็นการลบและเพิ่ม ตัววัดนั้นจับการย้ายหัวข้อไปแล้วบางส่วนหรือไม่ (ที่มา: การ์ด Lazy Prices หน้า 13–14)
  - การแยกหัวข้อจาก HTML ของ 10-K ผิดบ่อยแค่ไหน ต้องตรวจด้วยมือกี่ฉบับก่อนใช้
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-vaswani-transformer.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-090

**ตลาดไทย: อ่านลำดับประกาศเพิ่มทุนแบบ PP เพื่อหาวันที่หุ้นเพิ่มทุนราคาต่ำเริ่มซื้อขาย และแรงขายของผู้ได้รับจัดสรร**

- **ที่มา:** [Attention Is All You Need (Transformer)](papers/cards/2017-vaswani-transformer.md), [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ความรู้ทั่วไปของผู้ช่วยเรื่องการเสนอขายหุ้นเพิ่มทุนแบบเฉพาะเจาะจง (PP) และช่วงห้ามขายในตลาดไทย ยังไม่ได้ตรวจกับประกาศ ก.ล.ต.
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q2, Q4, Q3
- **กลไกที่สมมติ:** บริษัทไทยที่เพิ่มทุนแบบ PP ขายหุ้นใหม่ให้ผู้ลงทุนเฉพาะรายในราคาต่ำกว่าตลาด เรื่องนี้กระจายอยู่ในประกาศหลายฉบับตามลำดับ คือ มติคณะกรรมการ อนุมัติผู้ถือหุ้น ผลการจัดสรร จดทะเบียนเพิ่มทุน และวันที่หุ้นใหม่เริ่มซื้อขาย แต่ละฉบับเขียนคนละรูปแบบ ผู้ได้รับจัดสรรที่ได้หุ้นราคาต่ำมีแรงจูงใจขายทันทีที่หุ้นใหม่ซื้อขายได้หรือพ้นช่วงห้ามขาย เพื่อเก็บส่วนต่าง โดยไม่สนว่าราคาตลาดเป็นเท่าไร รายย่อยที่ถือหุ้นอยู่ไม่ได้ต่อประกาศเหล่านี้เข้าด้วยกัน จึงไม่รู้ว่าอุปทานก้อนใหญ่จะเข้ามาวันไหน โมเดลแบบ Transformer อ่านประกาศภาษาไทยหลายรูปแบบได้ จึงใช้ดึงวันที่ จำนวนหุ้น และส่วนลดออกมาเป็นตาราง ราคาถูกกดรอบวันที่หุ้นใหม่เข้าตลาด แล้วฟื้นเมื่อแรงขายหมด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนผิดปกติรอบวันที่หุ้น PP เริ่มซื้อขาย (หรือวันพ้นช่วงห้ามขาย) ติดลบ และขนาดแปรตาม ส่วนลด × จำนวนหุ้นใหม่ ÷ free float
  2. ปริมาณซื้อขายผิดปกติสูงในช่วงเดียวกัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ราคาฟื้นบางส่วนใน 2–15 วันหลังจากนั้น และการกดกระจุกที่วันเริ่มซื้อขายของหุ้นใหม่ ไม่ใช่วันประกาศมติ ถ้า PP เป็นข่าวร้ายของพื้นฐาน (บริษัทขาดเงิน) ราคาควรปรับตั้งแต่วันประกาศและไม่ฟื้น
- **ทดสอบเล็กสุด:** เก็บประกาศเพิ่มทุนแบบ PP ของบริษัทใน SET และ mai ย้อนหลัง 2–3 ปี 30–50 กรณี ให้ LLM ดึงวันที่สำคัญ จำนวนหุ้น และราคาเสนอขายเป็นตาราง ตรวจด้วยมือ 10 กรณี แล้วทำ event study รอบวันประกาศมติและวันที่หุ้นใหม่เริ่มซื้อขาย
- **ข้อมูลที่ต้องใช้:** ประกาศบริษัทจดทะเบียน: เว็บ SET (ฟรีแบบดูทีละฉบับ การดึงเป็นชุดยังต้องหา) · ราคาและปริมาณรายวันหุ้นไทย: ผู้ใช้ต้องดึงเอง (ตามแถวหุ้นไทยในงานหาข้อมูล) · LLM ที่อ่านภาษาไทย
- **คำถามตอนทดสอบ:**
  - กฎช่วงห้ามขายของหุ้น PP ในไทยใช้กับกรณีราคาต่ำกว่าตลาดเกินเกณฑ์หรือไม่ และนานเท่าไร วันที่ผู้ได้รับจัดสรรขายได้จริงคือวันไหน (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - ผู้ได้รับจัดสรรบางรายเป็นพันธมิตรเชิงกลยุทธ์ที่ไม่ขาย ต้องแยกจากนักลงทุนการเงินไหม และแยกได้จากข้อความในประกาศหรือไม่
  - Vaswani et al. ทดสอบกับงานแปลภาษา ไม่ได้ทดสอบการดึงข้อมูลจากประกาศภาษาไทย ความแม่นของการดึงวันที่และตัวเลขต้องวัดก่อนใช้ (ที่มา: การ์ด Transformer ทำที่ไหน)
  - หุ้นที่เพิ่มทุนแบบ PP บ่อยมักเป็นหุ้นเล็กสภาพคล่องต่ำ spread กินส่วนที่ฟื้นไปเท่าไร (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-vaswani-transformer.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-091

**ตารางปลดล็อกที่อยู่แค่ใน docs: ให้ LLM อ่าน tokenomics ของเหรียญเล็กที่ปฏิทินปลดล็อกไม่ครอบคลุม แล้วดูแรงขายวันปลดล็อก**

- **ที่มา:** [Attention Is All You Need (Transformer)](papers/cards/2017-vaswani-transformer.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, เลนส์ของรายย่อย (ของผู้ใช้): กรอบเวลา 2–15 วันและสินทรัพย์นอกเรดาร์, ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วย: มีเว็บทำปฏิทินการปลดล็อกสำหรับเหรียญใหญ่ ยังไม่ได้ตรวจว่าครอบคลุมแค่ไหน
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่, สลับตลาด
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** เหรียญส่วนใหญ่มีตาราง vesting ของทีมและนักลงทุนรอบแรก เขียนไว้ใน whitepaper หรือหน้า tokenomics เมื่อถึงวันปลดล็อก นักลงทุนรอบแรกที่ได้ต้นทุนต่ำ และกองทุนที่ต้องคืนเงินให้ผู้ลงทุนของตน มีแรงจูงใจขายไม่ว่าราคาจะเป็นเท่าไร สำหรับเหรียญใหญ่ มีเว็บทำปฏิทินการปลดล็อกให้ ตลาดจึงเห็นล่วงหน้า แต่เหรียญเล็กนอกเรดาร์มีตารางอยู่ใน docs เท่านั้น เขียนเป็นภาษาปนตาราง (เช่น cliff 12 เดือน แล้วปลดรายเดือน 24 เดือน) และไม่มีใครคำนวณวันให้ ผู้ถือรายย่อยจึงรู้ช้า Transformer อ่านข้อความยาวที่ปนตารางแบบนี้และแปลงเป็นวันที่ได้ แรงขายวันปลดล็อกในเหรียญกลุ่มนี้กดราคามากกว่าเหรียญที่อยู่ในปฏิทิน แล้วฟื้นเมื่อการขายจบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. รอบวันปลดล็อกที่คำนวณจาก docs ผลตอบแทนหลังหัก BTC ติดลบ และการโอนเข้า exchange จาก address ของนักลงทุนรอบแรกสูงขึ้น
  2. ผลในข้อ 1 แรงกว่าในเหรียญที่ไม่อยู่ในปฏิทินการปลดล็อก
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในเหรียญที่อยู่ในปฏิทิน ราคาลดลงก่อนวันปลดล็อก (มีคนขายล่วงหน้า) แต่ในเหรียญที่ไม่อยู่ในปฏิทิน ราคาลดลงหลังวันปลดล็อก ถ้าเป็นแค่แนวโน้มขาลงของเหรียญใหม่ จังหวะไม่ควรต่างกันตามการอยู่ในปฏิทิน
- **ทดสอบเล็กสุด:** เลือกเหรียญเล็ก 30–50 ตัวที่เข้าตลาดในช่วง 1–3 ปีที่ผ่านมา ให้ LLM อ่าน docs แล้วแปลงตาราง vesting เป็นวันที่และจำนวน ตรวจด้วยมือ 10 ตัว ทำ event study รอบวันปลดล็อก แยกตามว่าอยู่ในปฏิทินการปลดล็อกหรือไม่
- **ข้อมูลที่ต้องใช้:** whitepaper และหน้า tokenomics: เว็บโปรเจกต์หรือ GitHub (ฟรี) · ปฏิทินการปลดล็อกของเหรียญใหญ่: เว็บติดตาม (บางส่วนฟรี ยังไม่ได้ตรวจ) · การโอน on-chain: Blockscout หรือ explorer (ฟรี) · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - ตาราง vesting ใน docs ตรงกับสัญญา vesting บน chain ไหม ถ้าไม่ตรง ควรใช้ข้อมูล chain เป็นวันจริง และใช้ docs เป็นแค่สิ่งที่รายย่อยเห็น (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - ทีมแก้ตาราง vesting ภายหลังและแก้ docs เงียบๆ ได้ จะใช้ภาพ docs ณ วันไหน (เชื่อมกับไอเดีย Lazy Prices ของ docs บน GitHub ในรอบเดียวกัน)
  - เหรียญเล็กหลายตัวไม่มี perpetual ให้ short ผลนี้ใช้ได้แค่ฝั่งหลีกเลี่ยงหรือฝั่งซื้อหลังการขายจบหรือไม่ (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 2–3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-vaswani-transformer.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-092

**ประกาศถอนเหรียญและป้าย monitoring ของ exchange: แรงขายบังคับจนถึงวันถอน แล้วฟื้นหลังวันถอน**

- **ที่มา:** [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วยเรื่องประกาศถอนเหรียญและป้าย monitoring ของ exchange ยังไม่ได้ตรวจกับประกาศจริง
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q2, Q4, Q3
- **กลไกที่สมมติ:** เมื่อ exchange ใหญ่ประกาศถอนเหรียญ ผู้ถือที่เก็บเหรียญบน exchange นั้นต้องขายหรือถอนออกก่อนวันกำหนด สัญญา perpetual ของเหรียญถูกปิดและชำระ market maker ลดสถานะ และผลิตภัณฑ์ที่ถือได้เฉพาะเหรียญที่อยู่บน exchange หลักต้องขาย ทั้งหมดเป็นการขายตามกำหนดเวลาโดยไม่สนราคา ป้าย monitoring (ประกาศว่าเหรียญอาจถูกถอน) เป็นขั้นก่อนหน้าที่บางคนขายล่วงหน้า ข้อความประกาศมีหลายแบบ (ถอนบางคู่เทรด ถอนทั้งเหรียญ ปิด margin ปิด perpetual) ตัวจำแนกที่ fine-tune จาก BERT ด้วยตัวอย่างไม่มาก แยกประเภทและดึงวันที่ได้ เมื่อผ่านวันถอน ผู้ขายบังคับหมดไป ราคาที่ถูกกดเกินควรฟื้นบางส่วนบนตลาดที่ยังซื้อขาย
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. จากวันประกาศถึงวันถอน ผลตอบแทนหลังหัก BTC ติดลบต่อเนื่อง และปริมาณซื้อขายบน exchange ที่ถอนสูงผิดปกติ
  2. 2–15 วันหลังวันถอน ผลตอบแทนบนตลาดที่ยังซื้อขายเป็นบวกเมื่อเทียบกับเหรียญขนาดใกล้กันที่ไม่ถูกถอน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: การฟื้นยึดกับวันถอน ไม่ใช่วันประกาศ และแรงกว่าในประกาศถอนทั้งเหรียญ (ผู้ถือต้องย้าย) มากกว่าประกาศถอนแค่บางคู่เทรด ถ้าการถอนเป็นข่าวร้ายของพื้นฐาน ราคาไม่ควรฟื้นหลังวันถอน
- **ทดสอบเล็กสุด:** เก็บประกาศถอนเหรียญของ exchange ใหญ่หนึ่งแห่งย้อนหลังสองปี จัดประเภทด้วยมือก่อน (ยังไม่ต้อง fine-tune BERT) ดึงวันประกาศและวันถอน แล้วทำ event study บนราคาของ exchange อื่นที่ยังซื้อขาย ถ้าเห็นรูปแบบ ค่อยดูว่าตัวจำแนกช่วยขยายไปหลาย exchange ได้ไหม
- **ข้อมูลที่ต้องใช้:** ประกาศของ exchange: หน้า announcement ของแต่ละแห่ง (ฟรี ต้องเก็บเอง ยังไม่ได้ลองเข้าจาก environment นี้) · ราคาข้าม exchange: API สาธารณะ (ฟรี) · BERT หรือโมเดลขนาดเล็กสำหรับจัดประเภท (ฟรี)
- **คำถามตอนทดสอบ:**
  - หลังวันถอน เหรียญยังมีสภาพคล่องพอบน exchange อื่นไหม ราคาที่ใช้วัดการฟื้นต้องเป็นราคาที่ซื้อได้จริงบน exchange ที่ผู้ใช้ใช้ (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 2)
  - เหรียญที่ถูกถอนมักเป็นเหรียญที่ราคาลงยาวมาก่อน ตัวเทียบขนาดใกล้กันต้องจับคู่ผลตอบแทนย้อนหลังด้วยไหม
  - Devlin et al. fine-tune ด้วย output layer เดียว แต่ไม่ได้บอกว่างานแบบนี้ต้องใช้ตัวอย่างกี่ข้อ จำนวนประกาศที่มีพอไหม หรือรายการคำแบบ Loughran & McDonald ให้ผลพอกัน (ที่มา: การ์ด BERT บทคัดย่อ, การ์ด Loughran & McDonald)
  - ป้าย monitoring ที่ไม่ได้ตามด้วยการถอน ราคาฟื้นเร็วกว่าไหม ข้อนี้แยกแรงขายจากความกลัวออกจากแรงขายบังคับ
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-devlin-bert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-093

**ตลาดไทย: หุ้นที่ผู้ถือหุ้นใหญ่นำไปค้ำประกันเงินกู้ ถูกบังคับขายเป็นทอดเมื่อราคาลง แล้วฟื้นเมื่อการบังคับขายจบ**

- **ที่มา:** [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ความรู้ทั่วไปของผู้ช่วย: การนำหุ้นไปค้ำประกันและการบังคับขายหุ้นของผู้ถือหุ้นใหญ่ในตลาดไทยเคยเป็นข่าว ยังไม่ได้ตรวจว่ามีการเปิดเผยเป็นระบบที่ไหน
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตลาด, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** ผู้ถือหุ้นใหญ่บางรายนำหุ้นของตนไปค้ำประกันเงินกู้หรือบัญชี margin เมื่อราคาหุ้นลงถึงระดับที่หลักประกันไม่พอ ผู้ให้กู้ขายหุ้นออกโดยไม่สนราคา การขายนั้นกดราคาลงต่อ ทำให้หุ้นที่ค้ำส่วนอื่นถึงระดับบังคับขายตาม เป็นการขายเป็นทอด ร่องรอยของเรื่องนี้กระจายอยู่ในข้อความ เช่น รายงานการเปลี่ยนแปลงการถือหลักทรัพย์ของผู้บริหาร ข่าวชี้แจงของบริษัท และประโยคเรื่องการจำนำหุ้นใน 56-1 One Report ตัวจำแนกประโยคที่ fine-tune จากโมเดลแบบ BERT ภาษาไทยหาประโยคเหล่านี้ได้ คนที่รู้ช้าคือรายย่อยที่เห็นแค่ราคาลงแรง เมื่อการบังคับขายจบ ราคาที่ลงเกินพื้นฐานฟื้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ตลาดลงแรง หุ้นที่มีร่องรอยการค้ำประกันลงมากกว่าหุ้นขนาดและ beta ใกล้กันที่ไม่มีร่องรอย
  2. หลังลำดับวันลงแรงที่ปริมาณสูงผิดปกติ (ร่องรอยของการบังคับขาย) หุ้นกลุ่มนี้ฟื้นใน 2–15 วันมากกว่าตัวเทียบที่ลงเท่ากัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: การลงแรงกระจุกที่ระดับราคาใกล้จุดบังคับขาย (ถ้าคำนวณได้จากสัญญาหรืออัตราหลักประกันที่เปิดเผย) ไม่กระจายทุกระดับราคา ถ้าการลงมาจากข่าวพื้นฐาน ไม่ควรมีระดับราคาที่พิเศษ
- **ทดสอบเล็กสุด:** ค้นข่าวและประกาศของบริษัทจดทะเบียนไทยย้อนหลัง 5 ปีด้วยคำว่า จำนำ ค้ำประกัน บังคับขาย forced sell ด้วยมือก่อน คัดกรณีที่ระบุวันได้ 15–30 กรณี ดูราคาก่อนและหลังวันบังคับขาย ยังไม่ต้อง fine-tune โมเดล
- **ข้อมูลที่ต้องใช้:** ประกาศและข่าวบริษัทจดทะเบียน: เว็บ SET (ฟรีแบบดูทีละฉบับ) · รายงานการเปลี่ยนแปลงการถือหลักทรัพย์ของผู้บริหาร: เว็บ ก.ล.ต. (ฟรี ตามความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ) · 56-1 One Report: SET หรือ ก.ล.ต. · ราคาหุ้นไทยรายวัน: ผู้ใช้ต้องดึงเอง · โมเดลภาษาไทย เช่น WangchanBERTa (ฟรี)
- **คำถามตอนทดสอบ:**
  - ตลาดไทยบังคับให้เปิดเผยการนำหุ้นไปค้ำประกันไหม ถ้าไม่ ร่องรอยในข้อความจะครอบคลุมแค่กรณีที่เป็นข่าวแล้ว ซึ่งเป็นการเลือกตัวอย่างหลังเหตุการณ์ (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ, เช็กลิสต์บัญชีหน้างานข้อ 1)
  - BERT ฝึกบน BooksCorpus และ English Wikipedia โมเดลภาษาไทยที่มีอ่านภาษาประกาศทางการเงินได้แม่นแค่ไหน ต้องวัดก่อนใช้ (ที่มา: การ์ด BERT หัวข้อ 3.1)
  - หุ้นที่ถูกบังคับขายบางตัวมีปัญหาพื้นฐานหรือธรรมาภิบาลจริงและไม่ฟื้น จะแยกกรณีที่ผู้ถือหุ้นใหญ่มีปัญหาส่วนตัวออกจากกรณีที่บริษัทมีปัญหาได้อย่างไร
  - มาตรการกำกับการซื้อขายของตลาดไทย (เช่น การบังคับใช้บัญชี cash balance) เกิดในช่วงเดียวกันบ่อยไหม ซึ่งเป็นแรงขายบังคับอีกแหล่ง (ที่มา: แถวข้อมูลกำกับของตลาดไทยในงานหาข้อมูลของสมุด)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-devlin-bert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-094

**ให้โมเดลภาษาทายว่าสองบริษัทจะถูกกองทุนถือร่วมแค่ไหน: ส่วนที่ทายไม่ได้คือการถือร่วมที่ไม่มีเหตุผลทางธุรกิจ ซึ่งกลับตัว**

- **ที่มา:** [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), I-041 (สองแผนที่ไม่ตรงกัน: ใกล้กันในพอร์ตแต่ไกลกันในธุรกิจ), I-001 (คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น), เลนส์ความสัมพันธ์สามแหล่งในสกิล idea-lab
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อมูลเดิม กลไกใหม่, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q2, Q4
- **กลไกที่สมมติ:** BERT เทียบสองข้อความโดยป้อนคู่กันเข้าโมเดล แล้ว fine-tune ด้วย output layer เดียว ไอเดียนี้ fine-tune ให้ทายระดับการถือร่วมใน 13F ของคู่บริษัทจากคำอธิบายธุรกิจสองฉบับ ส่วนที่โมเดลทายได้คือการถือร่วมที่มีเหตุผลทางธุรกิจ ส่วนที่ทายไม่ได้ (residual) คือการถือร่วมจากเหตุอื่น เช่น สไตล์ ดัชนี หรือผู้จัดการคนเดียวกัน เมื่อกองทุนเหล่านั้นถูกไถ่ถอน ทั้งสองหุ้นถูกขายพร้อมกันโดยไม่มีข่าวร่วม ราคาจึงกลับ ส่วนคู่ที่ข้อความใกล้แต่แทบไม่มีกองทุนถือร่วม คือคู่ที่ข่าวเดินช้า เพราะไม่มีผู้จัดการที่ดูทั้งสองตัว
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่ residual บวกสูง (ถือร่วมมากกว่าที่ข้อความทาย) แสดง cross-stock reversal: ขาที่ขยับเกินอีกขาในเดือนนี้กลับในเดือนหน้า
  2. คู่ที่ residual ลบสูง (ข้อความใกล้แต่ถือร่วมน้อย) แสดง lead-lag แบบตามกัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: เครื่องหมายของการทำนายข้ามหุ้นตรงข้ามกันระหว่างกลุ่มในข้อ 1 และข้อ 2 ถ้าการถือร่วมกับข้อความวัดสิ่งเดียวกัน (ความคล้ายของธุรกิจ) ทั้งสองกลุ่มควรให้เครื่องหมายเดียวกัน
- **ทดสอบเล็กสุด:** ยังไม่ต้อง fine-tune: ทำ regression ง่ายของการถือร่วม (จำนวนกองทุนที่ถือทั้งคู่ ปรับด้วยขนาด) บน cosine ของ TNIC หรือ SBERT ในปีเดียว แบ่งคู่ตาม residual แล้ววัดการทำนายข้ามหุ้นรายเดือนในปีถัดไป ถ้ารูปแบบเห็น ค่อยลอง BERT แบบป้อนคู่
- **ข้อมูลที่ต้องใช้:** 13F: EDGAR (ฟรี ต้องจัดรูปเอง) · TNIC: Hoberg-Phillips (ฟรี) · 10-K Item 1: EDGAR (ฟรี) · ผลตอบแทนรายเดือน: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - ไอเดียนี้ใกล้ I-041 ซึ่งแบ่งคู่ตามสองแกน ส่วนที่เพิ่มคือ residual ต่อเนื่องจากโมเดลที่ทายการถือร่วม สองวิธีให้คู่ชุดเดียวกันไหม
  - Reimers & Gurevych ชี้ว่า BERT แบบป้อนคู่ต้องรันทุกคู่ (10,000 ประโยคใช้ราว 65 ชั่วโมง) คู่บริษัทหลายล้านคู่ต่อปีต้องกรองด้วย SBERT ก่อนไหม (ที่มา: การ์ด SBERT บทคัดย่อ)
  - 13F มาช้าถึง 45 วันหลังสิ้นไตรมาส ต้องใช้วันยื่นจริง (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 1)
  - รุ่น on-chain ของไอเดียเดียวกันอยู่ในไอเดียจากการ์ด SBERT ในรอบนี้ ผลในหุ้นกับในเหรียญไปทางเดียวกันไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-devlin-bert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-041?
- **บทเรียนและไอเดียลูก:** –

### I-095

**ประโยคที่ถูกแทรกแบบไม่เข้ากับเรื่อง: ใช้ Next Sentence Prediction หาประโยคที่ทนายเติมเข้ามาใน MD&A**

- **ที่มา:** [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** BERT ถูกฝึกให้บอกว่าประโยค B ตามหลังประโยค A จริงหรือไม่ ความสามารถนี้ใช้หาประโยคที่ไม่เข้ากับประโยครอบข้างได้ 10-K ส่วนใหญ่คัดลอกจากปีก่อนแล้วแก้เล็กน้อย เมื่อเกิดเรื่องที่ทนายบอกว่าต้องเปิดเผย (คดีความ ลูกค้ารายใหญ่ลดคำสั่งซื้อ การผิดเงื่อนไขเงินกู้) ประโยคใหม่มักถูกแทรกกลางย่อหน้าเดิม แทนการเขียนย่อหน้าใหม่ ผู้อ่านที่อ่านผ่านๆ เห็นย่อหน้าที่คุ้นเคยแล้วข้ามไป ตัววัดของ Lazy Prices นับประโยคนี้เท่ากับการแก้เล็กน้อยอื่นๆ ข่าวในประโยคที่ถูกแทรกจึงเข้าราคาช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. จำนวนประโยคใหม่ที่ NSP ให้คะแนนต่ำกับประโยครอบข้าง ทำนายผลตอบแทนติดลบ 1–6 เดือนถัดไป เมื่อคุม Sim_Cosine ของเอกสารแล้ว
  2. ประโยคที่ถูกแทรกแบบนี้มีคำในรายการ litigious หรือ uncertainty ของ Loughran & McDonald มากกว่าประโยคใหม่ที่เข้ากับเรื่อง
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ประโยคใหม่จำนวนเท่ากันแต่เข้ากับเรื่อง (NSP สูง) ไม่ทำนายผลตอบแทน ถ้าผลของ Lazy Prices มาจากปริมาณการเปลี่ยนล้วนๆ สองแบบควรทำนายเท่ากัน
- **ทดสอบเล็กสุด:** เลือก MD&A ของ 300 บริษัทสองปีติดกัน หาประโยคใหม่ด้วย diff รันโมเดล NSP กับประโยคก่อนและหลัง แบ่งประโยคใหม่เป็นแบบเข้ากับเรื่องและแบบแทรก นับต่อบริษัท แล้วจัดพอร์ตตามสัดส่วนประโยคแทรก
- **ข้อมูลที่ต้องใช้:** 10-K MD&A: EDGAR (ฟรี) · BERT ที่มีหัว NSP (ฟรี) · รายการคำ Loughran & McDonald (ฟรี) · ผลตอบแทน: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - NSP ถูกฝึกกับหนังสือและ Wikipedia คะแนนกับภาษากฎหมายใน 10-K มีความหมายไหม ต้องดูตัวอย่างด้วยตาก่อน (ที่มา: การ์ด BERT หัวข้อ 3.1)
  - ประโยคที่ไม่เข้ากับเรื่องอาจเกิดจากการแยกประโยคผิดหรือการตัดตารางในขั้นทำความสะอาด จะกรองอย่างไร (ที่มา: การ์ด Lazy Prices หน้า 11)
  - ผลซ้ำกับตัววัดของ Lazy Prices ที่แยกตามหมวด เช่น Legal Proceedings แค่ไหน (ที่มา: การ์ด Lazy Prices Section IV.B–C)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-devlin-bert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-096

**เหรียญสองแบบ: ถือร่วมแต่เอกสารไม่เหมือนกัน กลับตัว ส่วนเอกสารเหมือนกันแต่ไม่ถือร่วม ตามกัน (ต่อจาก I-078)**

- **ที่มา:** [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), I-078 (wallet เป็นตะกร้า), I-041, ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), เลนส์ความสัมพันธ์สามแหล่งในสกิล idea-lab
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, สลับตลาด, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** I-078 พบว่าเพื่อนบ้านจากการถือร่วมใน wallet ขยับด้วยกันมากกว่าตัวเทียบ แต่ผลพึ่งกลุ่ม meme ซึ่งเป็นกลุ่มที่ทั้งถือร่วมกันและเขียนเอกสารคล้ายกัน เลนส์ความสัมพันธ์สามแหล่งบอกว่าความสัมพันธ์ต่างแหล่งควรให้ทิศต่างกัน ไอเดียนี้แยกสองแหล่งด้วย SBERT บนคำอธิบายเหรียญ คู่ที่ถือร่วมแต่เอกสารไกลกันถูกผูกด้วยคนถือ เมื่อกลุ่มเจ้าของถูกบังคับปิดสถานะหรือถอนเงิน ทั้งคู่ถูกขายพร้อมกันโดยไม่มีข่าวร่วม จึงกลับตัว คู่ที่เอกสารใกล้แต่ไม่มีคนถือร่วมถูกผูกด้วยธุรกิจ ข่าวของตัวหนึ่ง (การอัปเกรด การถูกโจมตี) เกี่ยวกับอีกตัว แต่ไม่มีกลุ่มคนที่ดูทั้งสองตัว ข่าวจึงเดินช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่ถือร่วมสูงแต่ SBERT cosine ต่ำ: ส่วนที่ขาหนึ่งขยับเกินอีกขาในวันที่ตลาดลงแรง กลับใน 2–10 วัน
  2. คู่ที่ SBERT cosine สูงแต่ถือร่วมต่ำ: ผลตอบแทนหลังหัก BTC ของขาหนึ่งในวันนี้ทำนายของอีกขาในวันที่ 1–5 ในทิศเดียวกัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ทิศของการทำนายข้ามเหรียญตรงข้ามกันระหว่างสองช่อง และผลของกลุ่ม meme ใน I-078 อยู่ในช่องที่ทั้งสองแหล่งสูง ถ้าสองแหล่งวัดสิ่งเดียวกัน ช่องที่แหล่งหนึ่งสูงอีกแหล่งต่ำควรไม่มีผล
- **ทดสอบเล็กสุด:** ใช้ token 24 ตัวและการถือร่วมจาก I-078 ที่มีอยู่ เพิ่ม SBERT cosine ของคำอธิบายเหรียญ แบ่งคู่ 276 คู่เป็นสี่ช่อง วัดข้อ 1 และข้อ 2 ในช่วงราคาเดียวกับ I-078 ก่อน แล้วรอช่วงราคาไปข้างหน้า
- **ข้อมูลที่ต้องใช้:** research/data/onchain/holders-ethereum-2026-12-10.csv (มีแล้ว) · คำอธิบายเหรียญ: CoinGecko หรือเว็บโปรเจกต์ (ฟรี) · sentence-transformers (ฟรี) · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - 276 คู่แบ่งสี่ช่องได้ช่องละราว 70 คู่ และหลายคู่ใช้เหรียญเดียวกัน ความไม่อิสระระหว่างคู่ทำให้ p-value ดูดีเกินจริงไหม (ที่มา: ข้อมูลผู้ถือของ I-078 มี 24 token ส่วนการทดสอบใน research/tests/I-078/result.md ใช้ 16 token)
  - SBERT ถูกฝึกกับประโยคทั่วไป คำอธิบายเหรียญมีศัพท์เฉพาะมาก cosine ยังแยกธุรกิจได้ไหม ควรเทียบกับ tf-idf ก่อน (ที่มา: การ์ด SBERT หัวข้อ 3.1)
  - ยังไม่มีข้อมูลวันบังคับปิดสถานะ ใช้วันที่ BTC ลงแรงแทนไปก่อน ซึ่งใน I-078 เพื่อนบ้านไม่ได้แยกจากตัวเทียบชัดขึ้นในวันแบบนั้น (+0.031 เทียบ +0.070) (ที่มา: I-078)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-reimers-sbert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-078?
- **บทเรียนและไอเดียลูก:** –

### I-097

**ข้อเสนอ buyback และ fee switch ที่ความหมายใกล้ข้อเสนอที่เคยผ่านใน DAO อื่น: แรงซื้อตามกำหนดจาก treasury**

- **ที่มา:** [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [Distributed Representations of Sentences and Documents (Paragraph Vector / Doc2Vec)](papers/cards/2014-le-doc2vec.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วยเรื่องโปรโตคอลที่ใช้รายได้ซื้อเหรียญคืน ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, กลับทิศ, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** บางโปรโตคอลเปลี่ยนให้รายได้ค่าธรรมเนียมถูกใช้ซื้อเหรียญของตัวเองคืนตามกำหนด (buyback) เมื่อข้อเสนอแบบนี้ผ่าน สัญญาหรือ treasury ซื้อเหรียญทุกวันหรือทุกสัปดาห์โดยไม่สนราคา เป็นผู้ซื้อที่ถูกบังคับ ตรงข้ามกับข้อเสนอขาย treasury ในไอเดียจากการ์ด Doc2Vec ข้อเสนอแบบนี้เขียนต่างกันในแต่ละ DAO แต่ความหมายคล้ายกัน SBERT ค้นข้อเสนอใหม่ที่ความหมายใกล้ข้อเสนอ buyback ที่เคยผ่านได้เร็วทั้งคลัง ผู้ถือส่วนใหญ่ไม่ได้อ่าน forum และไม่ได้คำนวณว่าแรงซื้อต่อวันเทียบกับปริมาณซื้อขายเท่าไร ราคาจึงทยอยปรับตามแรงซื้อจริง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังข้อเสนอแบบ buyback ผ่านและเริ่มทำงาน ผลตอบแทนหลังหัก BTC เป็นบวกทยอยตลอดช่วงที่ซื้อ
  2. ขนาดของผลแปรตามมูลค่าซื้อต่อวันหารด้วยมูลค่าซื้อขายเฉลี่ยรายวัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลแปรตามขนาดแรงซื้อ ไม่ใช่ตามความสนใจ (จำนวนผู้โหวตหรือยอดเข้าชม forum) และหยุดเมื่อ buyback หยุด ถ้าเป็นข่าวดีที่ตลาดตีราคาครั้งเดียว ราคาควรขึ้นครั้งเดียวรอบวันผ่านโหวต
- **ทดสอบเล็กสุด:** ใช้ SBERT ค้นข้อเสนอใน Snapshot ที่ใกล้ข้อความตัวอย่างของ buyback หรือ fee switch 3–5 ข้อความ คัดด้วยมือให้เหลือ 15–30 กรณีที่ผ่านและทำงานจริง วัดแรงซื้อจริงจากธุรกรรมของ address ที่ซื้อคืน แล้วเทียบผลตอบแทนช่วงที่ซื้อกับก่อนและหลัง
- **ข้อมูลที่ต้องใช้:** Snapshot GraphQL API (ฟรี ยังไม่ได้ลอง) · ธุรกรรมของ address ที่ซื้อคืน: explorer (ฟรี) · ราคาและปริมาณ: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - แรงซื้อจาก buyback ประกาศล่วงหน้าและคาดได้ ตามทฤษฎีตลาดควรตีราคาล่วงหน้าทั้งหมด ข้อ 1 วัดตรงๆ ว่าเกิดหรือไม่ (ที่มา: ความรู้ทั่วไปของผู้ช่วย)
  - ทีมบางทีมขายเหรียญจาก treasury ในเวลาเดียวกับ buyback แรงซื้อสุทธิอาจเป็นศูนย์ ต้องดู flow สุทธิของทุก address ที่เกี่ยวข้อง
  - SBERT ทำงานระดับประโยคและใช้ MEAN pooling ข้อเสนอ DAO ยาวหลายย่อหน้า จะใช้ย่อหน้าแรก สรุป หรือเฉลี่ยทั้งข้อเสนอ ต้องกำหนดก่อน (ที่มา: การ์ด SBERT หัวข้อ 3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-reimers-sbert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-098

**ตลาดไทย: บริษัทที่เพิ่มประโยคเรื่องธีมร้อนในประกาศหรือ 56-1 One Report ราคาขึ้นตามเงินรายย่อยไล่ธีม แล้วกลับถ้ารายได้ไม่ตาม**

- **ที่มา:** [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), I-037 (แนวคิดฮิตที่โผล่ใหม่ใน 10-K: ราคากระโดดแล้วกลับตัว), ความรู้ทั่วไปของผู้ช่วยเรื่องหุ้นธีมในตลาดไทย ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** ตลาดไทยมีธีมที่เงินรายย่อยไล่เป็นช่วงๆ บริษัทที่ประกาศเข้าสู่ธุรกิจของธีม ผ่านประกาศลงทุน การตั้งบริษัทย่อย หรือประโยคใหม่ในส่วนลักษณะการประกอบธุรกิจของ 56-1 One Report ถูกรายย่อยที่ค้นหาหุ้นธีมซื้อ ประโยคเหล่านี้เขียนต่างกันมาก SBERT วัดได้ว่าประโยคใหม่ใกล้คำอธิบายของธีมแค่ไหน ราคาขึ้นในไม่กี่วันหลังประกาศ ถ้ารายได้จากธุรกิจใหม่ไม่ปรากฏในงบไตรมาสถัดๆ ไป ผู้ซื้อที่ใช้ margin ถูกเรียกหลักประกันหรือหมดความสนใจ ราคากลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนผิดปกติวันที่ 0–5 หลังประโยคหรือประกาศเรื่องธีมเป็นบวก และสูงกว่าในหุ้นเล็ก
  2. ผลตอบแทน 15–60 วันหลังจากนั้นติดลบ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: การกลับตัวในข้อ 2 ไม่เกิดในบริษัทที่งบสองไตรมาสถัดไปมีรายได้จากส่วนงานใหม่ ถ้าการขึ้นเป็นการตีราคาธุรกิจใหม่ที่ถูกต้อง ไม่ควรกลับไม่ว่ารายได้จะมาเร็วหรือช้า
- **ทดสอบเล็กสุด:** กำหนดธีมไทย 2–3 ธีมย้อนหลัง เขียนคำอธิบายธีมสั้นๆ ค้นประกาศบริษัทที่ใกล้คำอธิบายด้วย SBERT แบบ multilingual (หรือค้นด้วยคำง่ายๆ ก่อน) คัด 30–50 กรณี ทำ event study วันที่ 0–5 และ 15–60 แล้วแยกตามว่ามีรายได้ส่วนงานใหม่ในสองไตรมาสถัดไปหรือไม่
- **ข้อมูลที่ต้องใช้:** ประกาศบริษัทจดทะเบียน: เว็บ SET (ฟรีแบบดูทีละฉบับ) · 56-1 One Report: SET หรือ ก.ล.ต. (แหล่งดึงเป็นชุดยังต้องหา) · งบรายไตรมาสแยกส่วนงาน: SET (ฟรีแบบดูทีละฉบับ) · ราคาหุ้นไทย: ผู้ใช้ต้องดึงเอง · SBERT multilingual (ฟรี)
- **คำถามตอนทดสอบ:**
  - ไอเดียนี้คือรุ่นไทยของ I-037 ซึ่งใช้ 10-K และ feature จาก SAE ถ้าทดสอบทั้งสองตลาด ผลไปทางเดียวกันไหม
  - SBERT ในงานทดสอบกับภาษาอังกฤษ โมเดล multilingual อ่านภาษาไทยในประกาศได้แม่นแค่ไหน (ที่มา: การ์ด SBERT ทำที่ไหน)
  - การเลือกธีมย้อนหลังเลือกเฉพาะธีมที่รู้แล้วว่าร้อน จะนิยามธีมก่อนเห็นราคาได้อย่างไร (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 1)
  - มาตรการกำกับการซื้อขายที่ตลาดไทยใช้กับหุ้นที่ขึ้นแรง เป็นตัวจุดชนวนการกลับตัวในข้อ 2 หรือเปล่า ถ้าใช่ วันที่มาตรการมีผลน่าจะเป็นตัวจับเวลาที่แม่นกว่า
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-reimers-sbert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-037?
- **บทเรียนและไอเดียลูก:** –

### I-099

**เหรียญที่ exchange เกาหลีเพิ่งรับเข้าซื้อขาย ลากเพื่อนบ้านที่เอกสารคล้ายกันขึ้นในวันเดียว แล้วเพื่อนบ้านกลับ**

- **ที่มา:** [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วยเรื่องผลของการรับเหรียญเข้าซื้อขายบน exchange เกาหลี ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** เมื่อ exchange ที่มีรายย่อยมากประกาศรับเหรียญใหม่ เหรียญนั้นได้ผู้ซื้อกลุ่มใหม่ที่ก่อนหน้านี้ซื้อไม่ได้ ราคาจึงขึ้นด้วยเหตุผลที่มีอยู่จริง คือการเข้าถึงที่เปลี่ยนถาวร แต่เทรดเดอร์ที่เห็นข่าวยังซื้อเหรียญที่ดูคล้ายกัน (ธีมเดียวกัน คำอธิบายใกล้กัน) โดยหวังว่าจะเป็นตัวถัดไป เพื่อนบ้านเหล่านั้นไม่ได้มีผู้ซื้อกลุ่มใหม่จริง การขึ้นของมันจึงเป็นแรงซื้อชั่วคราว คนที่ซื้อด้วย leverage ถูกปิดสถานะเมื่อราคาย่อ เพื่อนบ้านจึงกลับในไม่กี่วัน ขณะที่เหรียญที่ถูกรับจริงกลับน้อยกว่า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. วันประกาศ เพื่อนบ้าน SBERT ห้าอันดับแรกของเหรียญที่ถูกรับมีผลตอบแทนหลังหัก BTC เป็นบวก
  2. ใน 2–10 วันถัดไป เพื่อนบ้านกลับตัวมากกว่าเหรียญที่ถูกรับ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: เพื่อนบ้านที่ภายหลังถูก exchange เดียวกันรับจริงไม่กลับ ส่วนเพื่อนบ้านที่ไม่ถูกรับกลับ ถ้าการขึ้นวันแรกเป็นการตีราคาข่าวของทั้งธีม สองแบบควรไม่กลับพอๆ กัน
- **ทดสอบเล็กสุด:** เก็บประกาศรับเหรียญของ exchange เกาหลีหนึ่งแห่งย้อนหลังหนึ่งปี หาเพื่อนบ้านห้าอันดับแรกจาก SBERT ของคำอธิบายเหรียญ (ใช้ภาพก่อนวันประกาศถ้าหาได้) ทำ event study วันที่ 0 และ 1–10 ของเหรียญที่ถูกรับและของเพื่อนบ้าน
- **ข้อมูลที่ต้องใช้:** ประกาศของ exchange: หน้า notice (ฟรี ภาษาเกาหลี ยังไม่ได้ลองเข้า) · คำอธิบายเหรียญ: CoinGecko (ฟรี) · ราคารายชั่วโมงและรายวัน: exchange ที่ผู้ใช้ใช้ (ฟรี)
- **คำถามตอนทดสอบ:**
  - เวลาประกาศเป็นเวลาเกาหลี ราคาที่ใช้ต้องเริ่มหลังเวลาประกาศจริง ไม่ใช่ราคาปิดของวันเดียวกัน (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 2)
  - เพื่อนบ้านจาก SBERT ต่างจากเพื่อนบ้านตาม category ของเว็บรวบรวมข้อมูลไหม ถ้าเหมือนกันเกือบหมด ใช้ category แทนได้ (ที่มา: การ์ด SBERT ต่างจากวิธีทั่วไปตรงไหน)
  - เหรียญที่ถูกรับบางตัวขึ้นก่อนประกาศ ต้องดูผลตอบแทนก่อนวันที่ 0 ด้วย และตัดกรณีที่ขึ้นมาก่อนแล้วไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-reimers-sbert.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-100

**ใครจะถูกซื้อ: บริษัทเล็กที่คำอธิบายผลิตภัณฑ์ใกล้บริษัทใหญ่ที่มีเงินสดมาก**

- **ที่มา:** [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** Hoberg & Phillips พบว่าบริษัทควบรวมกับบริษัทที่ใช้ภาษาอธิบายสินทรัพย์คล้ายกันมากกว่า ไอเดียนี้ใช้ข้อนั้นไปข้างหน้า คือทำนายว่าใครจะเป็นเป้าหมาย บริษัทใหญ่ที่มีเงินสดสะสมและผู้บริหารที่ถูกกดดันให้เติบโตต้องหาเป้าหมายที่เข้ากับธุรกิจตน บริษัทเล็กที่คำอธิบายใกล้บริษัทเหล่านี้หลายรายมีโอกาสถูกเสนอซื้อพร้อม premium นักลงทุนส่วนใหญ่ไม่ได้คำนวณความใกล้นี้ ราคาจึงยังไม่รวมโอกาสนั้นไว้ครบ เมื่อมีการเสนอซื้อ ราคาของเป้าหมายกระโดด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในบริษัทเล็ก ผลรวมความคล้าย (cosine) กับบริษัทใหญ่ที่มีเงินสดต่อสินทรัพย์สูง ทำนายความน่าจะเป็นที่จะถูกประกาศซื้อในปีถัดไป เหนือ baseline ที่ใช้ขนาดและ SIC
  2. พอร์ตบริษัทเล็กกลุ่มที่คะแนนนี้สูงสุดได้ผลตอบแทนผิดปกติเป็นบวกในปีถัดไป
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ถ้าตัดวันรอบการประกาศซื้อออก ผลตอบแทนส่วนเกินในข้อ 2 หายเกือบหมด ถ้าคะแนนนี้จับแค่ปัจจัยความเสี่ยงหรือคุณภาพของธุรกิจ ผลควรกระจายทุกวัน
- **ทดสอบเล็กสุด:** ใช้ TNIC ปีหนึ่ง หาบริษัทใหญ่ที่มีเงินสดสูง คำนวณคะแนนความใกล้ของบริษัทเล็กกับกลุ่มนั้น ดึงการประกาศซื้อกิจการในปีถัดไปจาก EDGAR (8-K, SC TO-T) แล้วทำ logit ง่ายเทียบกับ baseline ที่ใช้แค่ขนาดและ SIC
- **ข้อมูลที่ต้องใช้:** TNIC: Hoberg-Phillips (ฟรี) · เงินสดและสินทรัพย์: XBRL จาก EDGAR (ฟรี) หรือ Compustat (ต้องซื้อ) · การประกาศซื้อกิจการ: EDGAR (ฟรี ต้องจัดรูป) หรือ SDC (ต้องซื้อ) · ราคา: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - ข้อค้นพบของ Hoberg & Phillips มองจากดีลที่เกิดแล้ว ความคล้ายทำนายดีลล่วงหน้าได้ไหมเมื่อใช้เฉพาะข้อมูล ณ วันนั้น (ที่มา: การ์ด Hoberg & Phillips 2010 บทคัดย่อข้อ 1, เช็กลิสต์บัญชีหน้างานข้อ 1)
  - การซื้อกิจการเกิดไม่บ่อย พอร์ตหนึ่งปีอาจมีดีลไม่กี่ดีล ความแปรปรวนของผลตอบแทนพอร์ตสูงแค่ไหน ต้องใช้กี่ปีจึงเห็นข้อ 2
  - ผลในข้อ 2 แยกจากปัจจัยขนาดเล็กและ value ได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-hoberg-mergers-text.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-101

**คู่แข่งของเป้าหมายหลังประกาศควบรวม: ตัวถัดไปที่จะถูกซื้อ หรือผู้แพ้ที่เจอคู่แข่งแข็งขึ้น**

- **ที่มา:** [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md)
- **ตัวช่วยคิดที่ใช้:** ข้อขัดแย้งเป็นการทดสอบ, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** เมื่อมีการประกาศซื้อบริษัทหนึ่ง คู่แข่งที่คำอธิบายใกล้เป้าหมายมีสองเรื่องที่ขัดกัน เรื่องแรก นักลงทุนคิดว่าคู่แข่งจะเป็นเป้าหมายถัดไป จึงซื้อ เรื่องที่สอง ผู้ซื้อกับเป้าหมายรวมกันแล้วแข็งขึ้น คู่แข่งจะเสียส่วนแบ่ง Hoberg & Phillips วัดว่าเป้าหมายใกล้คู่แข่งที่ใกล้ที่สุดของผู้ซื้อแค่ไหน แล้วใช้อธิบายกำไรของดีล ตัวเลขชนิดนี้ใช้แยกสองเรื่องได้ คู่แข่งที่ใกล้ทั้งเป้าหมายและผู้ซื้อที่มีศักยภาพรายอื่นมีแนวโน้มเป็นตัวถัดไป คู่แข่งที่ใกล้เป้าหมายแต่ไกลจากผู้ซื้อรายอื่นจะเจอแค่คู่แข่งที่แข็งขึ้น นักลงทุนที่ซื้อคู่แข่งทุกตัวพร้อมกันในวันประกาศรู้ช้าว่าตัวไหนเป็นแบบไหน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. วันประกาศ คู่แข่งที่ใกล้เป้าหมายทั้งหมดขยับไปทางเดียวกัน ไม่แยกตามแบบ
  2. วันที่ 2–60 หลังประกาศ คู่แข่งแบบตัวถัดไปไปต่อ ส่วนคู่แข่งแบบผู้แพ้กลับหรือลงต่อ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ความต่างในข้อ 2 แปรตามจำนวนผู้ซื้อที่มีศักยภาพที่ใกล้คู่แข่งตัวนั้น ถ้าการขยับร่วมเป็นแค่การตีราคาใหม่ของทั้งอุตสาหกรรม ไม่ควรมีความต่างนี้
- **ทดสอบเล็กสุด:** เลือกการประกาศซื้อบริษัทจดทะเบียนสหรัฐฯ 50–100 ดีล หาคู่แข่งของเป้าหมายจาก TNIC แบ่งตามความใกล้กับผู้ซื้อที่มีศักยภาพ (บริษัทใหญ่ที่เงินสดสูงใน TNIC เดียวกัน นิยามไว้ก่อน) แล้วทำ event study วันที่ 0 และ 2–60
- **ข้อมูลที่ต้องใช้:** TNIC: Hoberg-Phillips (ฟรี) · ดีลและวันประกาศ: EDGAR (ฟรี ต้องจัดรูป) หรือ SDC (ต้องซื้อ) · เงินสด: XBRL จาก EDGAR (ฟรี) · ราคา: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - การ์ดยังไม่ได้อ่านฉบับเต็ม บทคัดย่อบอกว่ากำไรสูงกว่าเมื่อเป้าหมายไม่ใกล้คู่แข่งของผู้ซื้อ แต่ไม่ได้บอกว่าวัดราคาของคู่แข่งด้วยหรือไม่ (ที่มา: การ์ด Hoberg & Phillips 2010 สถานะการตรวจ)
  - นิยามผู้ซื้อที่มีศักยภาพต้องกำหนดก่อนดูผล มิฉะนั้นเสี่ยงปรับนิยามจนเห็นความต่าง (ที่มา: ขั้น 4 ข้อ 2 ของสกิล)
  - คู่แข่งตัวเล็กมีสภาพคล่องต่ำ ผลวันที่ 2–60 หลังหักค่าธรรมเนียมเหลือเท่าไร (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-hoberg-mergers-text.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-102

**แรงขาย short ของ merger arbitrage ที่หุ้นผู้ซื้อในดีลแลกหุ้น: ราคาผู้ซื้อฟื้นหลังวันปิดดีล**

- **ที่มา:** [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ความรู้ทั่วไปของผู้ช่วยเรื่อง merger arbitrage ในดีลแลกหุ้น ยังไม่ได้ตรวจกับงานวิจัย, I-076 (เข้าเฉพาะวันที่การปรับดัชนีมีผล)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** ในดีลที่จ่ายด้วยหุ้น กองทุน merger arbitrage ซื้อหุ้นเป้าหมายและ short หุ้นผู้ซื้อตามอัตราแลก การ short นี้เป็นการ hedge ตามสูตร ไม่ได้มาจากมุมมองต่อผู้ซื้อ ราคาของผู้ซื้อจึงถูกกดช่วงหลังประกาศ ดีลที่ธุรกิจคล้ายกัน (cosine สูง) ตามข้อค้นพบของ Hoberg & Phillips มีผลตอบแทนและกำไรจริงสูงกว่า จึงน่าจะดึงเงิน arbitrage เข้ามามากกว่า เมื่อดีลปิด arbitrageur ได้หุ้นผู้ซื้อจากการแลกมาปิด short ของตน แรงขายหมด และกองทุนดัชนีที่ต้องปรับน้ำหนักของผู้ซื้อตามจำนวนหุ้นใหม่ต้องซื้อในวันที่ดัชนีปรับ ราคาผู้ซื้อจึงฟื้นรอบวันปิดดีล
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนผิดปกติของผู้ซื้อในดีลแลกหุ้น วันที่ 1–15 หลังวันปิดดีลเป็นบวก
  2. ผลในข้อ 1 แรงกว่าในดีลแลกหุ้นเทียบกับดีลเงินสด และแรงกว่าเมื่อ short interest ของผู้ซื้อเพิ่มมากหลังประกาศ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลยึดกับวันปิดดีลและวันปรับดัชนีที่ตามมา ไม่ใช่วันประกาศ และแรงขึ้นตามความคล้ายของข้อความระหว่างผู้ซื้อกับเป้าหมาย ถ้าการฟื้นเป็นการที่ตลาดค่อยๆ เห็นประโยชน์ของการควบรวม ไม่ควรกระจุกรอบวันปิดดีล
- **ทดสอบเล็กสุด:** เลือกดีลแลกหุ้นระหว่างบริษัทจดทะเบียนสหรัฐฯ 40–80 ดีลในห้าปี หาวันปิดดีลจาก 8-K ทำ event study ราคาผู้ซื้อรอบวันปิดดีล เทียบกับดีลเงินสด แล้วแบ่งครึ่งตาม cosine จาก TNIC
- **ข้อมูลที่ต้องใช้:** ดีลและวันปิด: EDGAR 8-K และ S-4 (ฟรี ต้องจัดรูป) · short interest: FINRA (ฟรี รายครึ่งเดือน ตามความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ) · TNIC (ฟรี) · ราคา: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - เงิน merger arbitrage ในดีลแลกหุ้นใหญ่พอจะกดราคาผู้ซื้อซึ่งมักเป็นบริษัทใหญ่ไหม ผลอาจเห็นเฉพาะเมื่อเป้าหมายใหญ่เมื่อเทียบกับผู้ซื้อ ควรแบ่งตามสัดส่วนขนาดด้วย
  - Hoberg & Phillips วัดผลตอบแทนรอบดีลและกำไรระยะยาว ไม่ได้วัดราคาผู้ซื้อรอบวันปิด (เท่าที่บทคัดย่อบอก) ข้อ 3 จึงเป็นสมมติฐานของเราเอง (ที่มา: การ์ด Hoberg & Phillips 2010 บทคัดย่อ)
  - ตลาดไทยมีดีลแลกหุ้นและ tender offer ที่ทำให้หุ้นออกจากดัชนี กลไกเดียวกันใช้ได้ไหม และมีจำนวนดีลพอทดสอบไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-hoberg-mergers-text.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-103

**การรวมเหรียญด้วยอัตราแลกตายตัว: merger arbitrage ของ crypto ที่ส่วนต่างถูกดึงกลับในวัน migration**

- **ที่มา:** [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความเชื่อของผู้ใช้: เริ่มจากจุดที่มีคนถูกบังคับซื้อขายโดยไม่สนราคา, ความรู้ทั่วไปของผู้ช่วย: มีกรณีรวมเหรียญหลายโปรเจกต์เป็นเหรียญเดียวด้วยอัตราแลกตายตัว ยังไม่ได้ตรวจรายละเอียด
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, สลับเครื่องมือ
- **คำถาม:** Q2, Q3, Q1
- **กลไกที่สมมติ:** บางโปรเจกต์ crypto รวมกันหรือย้ายไปเหรียญใหม่ โดยประกาศอัตราแลกตายตัวผ่านข้อเสนอ governance ราคาเหรียญเก่า × อัตราแลก กับราคาเหรียญใหม่จึงควรเท่ากันเมื่อถึงช่วงแลก ก่อนนั้นส่วนต่างเปิดได้ เพราะผู้ถือบน exchange ที่ไม่รองรับการแลกต้องขายหรือย้ายเหรียญ ผลิตภัณฑ์บางตัวถือเหรียญใหม่ไม่ได้ตามกติกา และ perpetual ของเหรียญเก่าถูกปิด ทั้งหมดเป็นการขายตามกำหนดโดยไม่สนราคา ส่วนต่างถูกดึงกลับด้วยสัญญาแลก ไม่ใช่ความเห็นของตลาด งานของ Hoberg & Phillips เพิ่มอีกข้อ คือการรวมระหว่างผู้ที่ภาษาอธิบายใกล้กันเกิดบ่อยกว่า ข้อความจึงอาจทายได้ว่าคู่โปรเจกต์ไหนจะรวมกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ส่วนต่างระหว่างเหรียญเก่า × อัตราแลก กับเหรียญใหม่ กว้างขึ้นรอบประกาศว่า exchange ใหญ่ไม่รองรับการแลก และหดเข้าหาศูนย์เมื่อการแลกเปิดจริง
  2. ส่วนต่างที่กว้างกว่าค่าธรรมเนียมการแลกและต้นทุนเวลารอ ปิดลงภายในช่วงการแลกที่กำหนด
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ฝั่งที่ราคาต่ำกว่าคือฝั่งที่ผู้ถือถูกบังคับขาย ไม่ใช่ฝั่งที่มีข่าวร้าย และคู่โปรเจกต์ที่เอกสารใกล้กันในวันนี้ประกาศรวมกันในอนาคตบ่อยกว่าคู่สุ่ม
- **ทดสอบเล็กสุด:** หากรณีรวมหรือย้ายเหรียญด้วยอัตราแลกตายตัว 5–10 กรณี ดึงราคารายชั่วโมงของทั้งสองขา คำนวณส่วนต่างตั้งแต่ประกาศถึงปิดการแลก แล้ววางเหตุการณ์ (exchange ประกาศรองรับหรือไม่ วันปิด perpetual) บนเส้นเวลา
- **ข้อมูลที่ต้องใช้:** ข้อเสนอ governance และประกาศ migration: forum ของโปรเจกต์และ Snapshot (ฟรี) · ราคารายชั่วโมง: exchange (ฟรี) · ประกาศของ exchange เรื่องการรองรับ: หน้า announcement (ฟรี)
- **คำถามตอนทดสอบ:**
  - จำนวนกรณีรวมเหรียญมีน้อย ผลจากไม่กี่กรณีบอกได้ว่าโครงนี้เกิดหรือไม่ แต่ไม่บอกว่าโอกาสเกิดบ่อยแค่ไหน
  - การแลกต้องทำผ่านสัญญาหรือ bridge ที่มีความเสี่ยงทางเทคนิค ส่วนต่างที่เห็นอาจเป็นค่าตอบแทนความเสี่ยงนั้น ไม่ใช่แรงขายบังคับ จะแยกอย่างไร
  - การเก็บส่วนต่างต้อง short ขาหนึ่ง มี perpetual ให้ไหม และ funding เท่าไร (ที่มา: Steal & Swap ข้อ 2 ของสกิล: เขียนให้ตรงว่าอะไรบรรจบกับอะไร)
  - ข้อที่ว่าผู้ที่เอกสารใกล้กันรวมกันบ่อยกว่ามาจากบริษัทสหรัฐฯ ที่มีตลาดควบรวมจริง การตัดสินใจของ DAO ต่างกันมาก ข้อนี้ยังใช้ได้ไหม (ที่มา: การ์ด Hoberg & Phillips 2010 บทคัดย่อข้อ 1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-hoberg-mergers-text.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-104

**TNIC ไทยจาก 56-1 One Report: หุ้นที่ธุรกิจจริงอยู่คนละกลุ่มกับหมวดของ SET ถูกเงินตามหมวดลากแล้วกลับ และตามข่าวของเพื่อนบ้านจริงช้า**

- **ที่มา:** [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), [Indexing by Latent Semantic Analysis](papers/cards/1990-deerwester-lsa.md), I-031 (Soft GICS), I-032 (บริษัทที่อยู่ผิดกลุ่ม), I-069 (ส่งต่อข้อความจาก 56-1 One Report)
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** หมวดอุตสาหกรรมของ SET หยาบ และจัดบริษัทไว้หมวดเดียวตายตัว TNIC ให้แต่ละบริษัทมีเพื่อนบ้านของตัวเองจากคำอธิบายธุรกิจที่กฎหมายบังคับให้เขียน ในไทยข้อความที่ใกล้เคียงคือส่วนลักษณะการประกอบธุรกิจใน 56-1 One Report กองทุนและเงินต่างชาติที่ซื้อขายตามหมวด (กองทุนรายหมวด การลดน้ำหนักทั้งหมวด) ซื้อขายบริษัทตามป้ายของ SET ไม่ใช่ตามธุรกิจจริง บริษัทที่ธุรกิจจริงใกล้หมวดอื่นจึงถูกเงินของหมวดตามป้ายลากแล้วกลับ ขณะที่ข่าวของเพื่อนบ้านจริงซึ่งอยู่หมวดอื่นเดินมาถึงช้า เพราะนักวิเคราะห์ไทยแบ่งความดูแลตามหมวด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่เพื่อนบ้าน TNIC ไทยส่วนใหญ่อยู่นอกหมวด SET ของตน กลับตัวใน 2–15 วันหลังวันที่ดัชนีหมวดตามป้ายขยับแรงโดยไม่มีข่าวของบริษัทเอง
  2. ผลตอบแทนเดือนนี้ของเพื่อนบ้าน TNIC นอกหมวดทำนายผลตอบแทนเดือนหน้าของบริษัทนั้นในทิศเดียวกัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ข้อ 1 (กลับตามหมวดป้าย) และข้อ 2 (ตามเพื่อนบ้านจริง) เกิดพร้อมกันในหุ้นตัวเดียว ถ้าหมวดของ SET ถูกต้องและ TNIC เป็นแค่ noise จะเห็นการตามหมวดป้ายแต่ไม่เห็นการตามเพื่อนบ้าน
- **ทดสอบเล็กสุด:** ดึงส่วนลักษณะการประกอบธุรกิจของ 56-1 One Report ปีเดียวของบริษัทใน SET100 ตัดคำภาษาไทย เก็บเฉพาะคำนาม ทำ cosine แบบมีหรือไม่มีคำ (0/1) ตามสไลด์ของ Phillips และ LSA เป็นรูปแบบที่สอง ตั้งเกณฑ์ให้หยาบพอๆ กับหมวดของ SET แล้วทดสอบข้อ 2 ด้วยผลตอบแทนรายเดือนในปีถัดไป
- **ข้อมูลที่ต้องใช้:** 56-1 One Report: SET หรือ ก.ล.ต. (แหล่งดึงเป็นชุดยังต้องหา) · ตัวตัดคำและติดป้ายชนิดคำภาษาไทย เช่น PyThaiNLP (ฟรี) · ราคาหุ้นไทยและดัชนีหมวด: ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - TNIC เลือกเฉพาะคำนามและตัดคำภูมิศาสตร์ ตัวติดป้ายชนิดคำภาษาไทยแม่นพอไหม และบริษัทไทยหลายแห่งเขียนส่วนนี้สั้น cosine ของข้อความสั้นนิ่งไหม (ที่มา: การ์ด TNIC Readme ข้อ 2)
  - SET100 มีราว 100 บริษัท เกณฑ์ที่ให้โอกาสเชื่อม 2.05% แบบ TNIC-3 ให้เพื่อนบ้านต่อบริษัทน้อยมาก ต้องปรับเกณฑ์หรือขยายเป็นทั้งตลาดไหม (ที่มา: การ์ด TNIC ข้อ 4)
  - บริษัทในเครือเดียวกันอาจเขียนคำอธิบายคล้ายกันเพราะใช้ทีมเขียนรายงานชุดเดียวกัน จะเกิดเพื่อนบ้านปลอมไหม (เชื่อมกับ I-069)
  - ไอเดียนี้คือรุ่นไทยของ I-031 และ I-032 ถ้าทดสอบทั้งสองตลาด ผลไปทางเดียวกันไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2016-hoberg-tnic.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-031?
- **บทเรียนและไอเดียลูก:** –

### I-105

**TNIC ของเหรียญ: เพื่อนบ้านจากคำนามในเอกสารโปรเจกต์ เทียบกับ category ที่เทรดเดอร์ใช้เป็นตะกร้า**

- **ที่มา:** [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), I-078
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** ในตลาด crypto ป้าย category ของเว็บรวบรวมข้อมูลทำหน้าที่คล้ายรหัสอุตสาหกรรม เทรดเดอร์ที่ไล่ธีม ดัชนี และผลิตภัณฑ์ตะกร้าใช้ป้ายนี้ เหรียญหนึ่งมีได้หลายป้าย และป้ายถูกติดตามการตลาดของโปรเจกต์ คำนามในเอกสารโปรเจกต์ (สิ่งที่โปรโตคอลทำจริง เช่น lending, oracle, bridge, perpetual) บอกเพื่อนบ้านทางธุรกิจได้ตรงกว่า เมื่อป้ายกับคำนามไม่ตรงกัน เหรียญถูกเงินตามป้ายลากในวันที่ธีมขยับแล้วกลับ ส่วนข่าวของเพื่อนบ้านทางธุรกิจ เช่น เหตุโจมตีโปรโตคอลประเภทเดียวกัน หรือกฎใหม่ที่กระทบประเภทนั้น เดินมาถึงช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่เหรียญที่ TNIC ของเหรียญเชื่อมแต่ category ไม่เชื่อม มี lead-lag รายวันในทิศเดียวกันมากกว่าคู่ที่ category เชื่อมแต่ TNIC ไม่เชื่อม
  2. คู่ที่ category เชื่อมแต่ TNIC ไม่เชื่อม ขยับด้วยกันในวันเดียวกันสูง และส่วนที่ขยับเกินกลับใน 2–10 วัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: หลังเหตุโจมตีโปรโตคอล เหรียญที่ TNIC ใกล้โปรโตคอลที่ถูกโจมตีลงต่อในวันที่ 1–5 ขณะที่เหรียญใน category เดียวกันแต่ TNIC ไกลฟื้น ถ้าเป็นแค่ความกลัวทั้งธีม สองกลุ่มควรขยับเหมือนกัน
- **ทดสอบเล็กสุด:** ดึงหน้า docs หลักของเหรียญ 150–300 ตัว เก็บคำนาม ตัดชื่อ chain และชื่อเฉพาะ คำนวณ cosine แบบ 0/1 ตั้งเกณฑ์ให้จำนวนคู่เท่ากับคู่ที่ category เชื่อม แล้วทดสอบข้อ 3 ก่อนด้วยเหตุโจมตี 10–20 ครั้งที่ระบุวันได้
- **ข้อมูลที่ต้องใช้:** docs ของโปรเจกต์: เว็บหรือ GitHub (ฟรี) · category: CoinGecko (ฟรี) · รายการเหตุโจมตีพร้อมวัน: ฐานข้อมูลสาธารณะเรื่อง hack (ฟรี ยังไม่ได้ตรวจ) · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - docs ของโปรเจกต์ใช้คำทางการตลาดมาก การเก็บเฉพาะคำนามแบบ TNIC กรองได้พอไหม (ที่มา: การ์ด TNIC Readme ข้อ 2)
  - เหตุโจมตีที่เหรียญของโปรโตคอลมีราคาในตลาดมีกี่ครั้ง พอสำหรับข้อ 3 ไหม
  - คู่ที่ category เชื่อมแต่ TNIC ไม่เชื่อมอาจถูกถือร่วมโดยกลุ่มเดียวกัน (I-078) จะแยกผลของป้ายออกจากผลของการถือร่วมได้ไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2016-hoberg-tnic.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-106

**เส้นที่ TNIC ตัดทิ้ง: คู่ที่ข้อความคล้ายแต่สัมพันธ์แนวดิ่ง คือแผนที่ลูกค้า–ซัพพลายเออร์ที่ได้ฟรี**

- **ที่มา:** [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), Cohen & Frazzini (2008) Economic Links ผ่านไอเดีย I-007 ถึง I-010, เลนส์ความสัมพันธ์สามแหล่งในสกิล idea-lab
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** TNIC ตัดคู่ที่สัมพันธ์แนวดิ่งออกด้วยตาราง input/output เพราะต้องการเฉพาะคู่แข่ง คู่ที่ถูกตัดคือคู่ที่คำอธิบายใกล้กันพอจะผ่านเกณฑ์ แต่อยู่คนละขั้นของห่วงโซ่ เช่น ผู้ผลิตชิ้นส่วนกับผู้ประกอบ คู่แบบนี้ผูกกันด้วยกระแสเงินสด ข่าวของลูกค้ากระทบรายได้ของซัพพลายเออร์ เลนส์ความสัมพันธ์สามแหล่งบอกว่าความสัมพันธ์แบบนี้ให้ข่าวเดินช้า และตัวที่ตามหลังไล่ตาม นักวิเคราะห์ที่ดูแลตามอุตสาหกรรมไม่ได้ดูทั้งคู่ ข่าวจึงเดินจากฝั่งปลายน้ำไปฝั่งต้นน้ำช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในคู่ที่ข้อความคล้ายและอยู่ในคู่อุตสาหกรรมที่สัมพันธ์แนวดิ่งตามตาราง I/O ผลตอบแทนเดือนนี้ของฝั่งปลายน้ำทำนายผลตอบแทนเดือนหน้าของฝั่งต้นน้ำ
  2. ในคู่แนวนอน (คู่แข่งใน TNIC) lead-lag น้อยกว่าและไม่มีทิศชัด
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: lead-lag ไม่สมมาตร ปลายน้ำนำต้นน้ำมากกว่าต้นน้ำนำปลายน้ำ แม้คุมขนาดแล้ว ถ้าเป็นแค่หุ้นใหญ่นำหุ้นเล็ก ทิศควรขึ้นกับขนาด ไม่ใช่ตำแหน่งในห่วงโซ่
- **ทดสอบเล็กสุด:** คำนวณ cosine ของ Item 1 ทุกคู่ในปีเดียว (หรือใช้ไฟล์ความคล้ายที่ยังไม่ตัดแนวดิ่ง ถ้าผู้เขียนเผยแพร่) เก็บคู่ที่ผ่านเกณฑ์และอยู่ในคู่อุตสาหกรรมที่ตาราง I/O ของ BEA บอกว่าซื้อขายกันมาก ระบุฝั่งต้นน้ำปลายน้ำจากตาราง แล้ววัด lead-lag รายเดือนโดยคุมขนาด เทียบกับคู่ลูกค้าที่บริษัทเปิดเผยเป็น baseline
- **ข้อมูลที่ต้องใช้:** 10-K: EDGAR (ฟรี) · ตาราง input/output: BEA (ฟรี) · TNIC: Hoberg-Phillips (ฟรี) · ผลตอบแทน: CRSP หรือแหล่งฟรี · คู่ลูกค้าที่เปิดเผย: Compustat segment (ต้องซื้อ) หรือดึงเองจาก 10-K
- **คำถามตอนทดสอบ:**
  - รายละเอียดการตัดแนวดิ่งอยู่ในตัวงานซึ่งยังไม่ได้อ่าน ถ้าตัดในระดับอุตสาหกรรม คู่ที่ถูกตัดจะรวมคู่แข่งที่บังเอิญอยู่ในคู่อุตสาหกรรมแนวดิ่งด้วย (ที่มา: การ์ด TNIC ข้อ 5)
  - I-028 อ้าง Pinchuk (2023) ว่า customer momentum อ่อนลงหลังปี 2004 คู่จากข้อความให้ภาพเดียวกันไหม (ที่มา: I-028)
  - ไอเดียนี้ซ้อนกับ I-007 ถึง I-010 ที่ใช้คู่ลูกค้าที่บริษัทเปิดเผย ส่วนที่เพิ่มคือคู่ที่บริษัทไม่ได้เปิดเผย มีคู่แบบนี้มากแค่ไหน
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2016-hoberg-tnic.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-107

**ความเร็วที่บริษัทแยกตัวจากคู่แข่ง: ตัวเลขที่ Hoberg & Phillips ใช้ตอบคำถามเศรษฐศาสตร์ แต่ยังไม่ได้เทียบกับราคา**

- **ที่มา:** [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](papers/cards/2010-hoberg-mergers-text.md), [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), I-056 (ป้ายความสัมพันธ์ที่เปลี่ยนเป็นคู่แข่งระหว่างปี)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา, กลับทิศ
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** TNIC เปลี่ยนรายปี และผู้เขียนพบว่า R&D และการโฆษณาตามมาด้วยการแยกตัวจากคู่แข่ง บริษัทที่ความคล้ายเฉลี่ยกับเพื่อนบ้านลดลงเร็วคือบริษัทที่กำลังสร้างตลาดของตัวเอง อัตรากำไรมีแนวโน้มสูงขึ้นเพราะคู่แข่งน้อยลง ทางกลับกัน บริษัทที่มีเพื่อนบ้านใหม่เข้ามามาก (ความคล้ายเฉลี่ยเพิ่ม) คือบริษัทที่มีผู้บุกตลาด อัตรากำไรจะถูกกด นักลงทุนดูงบที่ผ่านมาซึ่งยังไม่สะท้อนการเปลี่ยนนี้ และนักวิเคราะห์ยังใช้กลุ่มเทียบเดิม จึงรู้ช้า ราคาปรับเมื่ออัตรากำไรเปลี่ยนในงบปีต่อๆ ไป
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่ความคล้ายเฉลี่ยกับเพื่อนบ้านลดลงมากที่สุดในปีนี้ มีอัตรากำไรขั้นต้นเพิ่มในสองปีถัดไป และผลตอบแทนผิดปกติเป็นบวกในปีถัดไป
  2. บริษัทที่จำนวนเพื่อนบ้านใหม่เพิ่มมากที่สุด มีอัตรากำไรลดลงและผลตอบแทนติดลบ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลในข้อ 1 ยังอยู่หลังคุมระดับ R&D และค่าโฆษณา ถ้าราคาตอบสนองแค่ต่อการลงทุนใน R&D ตัววัดการแยกตัวไม่ควรเพิ่มอะไร
- **ทดสอบเล็กสุด:** ใช้ไฟล์ TNIC ที่มีค่าความคล้ายรายคู่สองปีติดกัน คำนวณการเปลี่ยนของความคล้ายเฉลี่ยกับเพื่อนบ้านและจำนวนเพื่อนบ้านใหม่ต่อบริษัท จัดพอร์ตห้ากลุ่ม ถือหนึ่งปี เริ่มหลังวันยื่น 10-K เทียบกับพอร์ตที่จัดตาม R&D ต่อยอดขาย
- **ข้อมูลที่ต้องใช้:** TNIC: Hoberg-Phillips (ฟรี) · R&D และค่าโฆษณา: XBRL จาก EDGAR (ฟรี) หรือ Compustat · ผลตอบแทน: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - ข้อ 2 คือด้านเดียวกับ I-056 ในรูปตัวเลข ควรรวมหรือทดสอบพร้อมกัน
  - ความคล้ายที่ลดลงอาจมาจากการเขียน 10-K ใหม่ทั้งฉบับ ไม่ใช่ธุรกิจเปลี่ยน ต้องคุมตัววัดการเปลี่ยนของ Lazy Prices ไหม (ที่มา: การ์ด Lazy Prices ต่างจากวิธีทั่วไปตรงไหน)
  - ช่วงข้อมูล TNIC ใน Readme (1996) กับหน้าแรกของเว็บ (1989) ไม่ตรงกัน ต้องตรวจก่อนกำหนดช่วงทดสอบ (ที่มา: การ์ด TNIC ทำที่ไหน)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2016-hoberg-tnic.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K) · รวมกับ I-056?
- **บทเรียนและไอเดียลูก:** –

### I-108

**พจนานุกรมการเงินของ crypto: คำที่ตัววัดความรู้สึกทั่วไปอ่านว่าลบแต่ในบริบทของเหรียญไม่ลบ เช่น burn, liquidation, slashing**

- **ที่มา:** [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10), ความรู้ทั่วไปของผู้ช่วย: มีบอตและบริการที่ให้คะแนนความรู้สึกของข่าว crypto ยังไม่ได้ตรวจว่าใช้วิธีไหน
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Loughran & McDonald พบว่าคำลบเกือบสามในสี่ของพจนานุกรมทั่วไปไม่ได้ลบในบริบทการเงิน ข้อความ crypto มีปัญหาเดียวกันอีกชั้น burn (ทำลายเหรียญ ลดอุปทาน) เป็นข่าวดีของผู้ถือ liquidation และ slashing เป็นกลไกปกติของระบบ ตัวให้คะแนนความรู้สึกทั่วไป หรือแม้แต่รายการคำการเงินของหุ้น อ่านผิด บอตและเทรดเดอร์ที่ซื้อขายตามคะแนนความรู้สึกของข่าวโดยอัตโนมัติจึงขายเมื่อเห็นประกาศ burn หรือการปรับพารามิเตอร์ liquidation ราคาขยับผิดทิศในชั่วโมงแรก แล้วกลับเมื่อคนที่อ่านเนื้อหาจริงเข้ามา
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในประกาศที่คะแนนจากตัววัดทั่วไปกับคะแนนจากรายการคำ crypto ขัดกัน ราคาในชั่วโมงแรกไปตามทิศของตัววัดทั่วไป
  2. ใน 1–5 วันถัดไป ราคาของประกาศกลุ่มนั้นกลับไปทางทิศของรายการคำ crypto
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในประกาศที่สองตัววัดเห็นตรงกัน ไม่มีการกลับแบบนี้ ถ้าการกลับเป็นแค่ noise ของเหรียญเล็ก ควรเห็นในทั้งสองกลุ่ม
- **ทดสอบเล็กสุด:** เก็บประกาศทางการของโปรเจกต์ (บล็อก บัญชีทางการ) 200–500 ฉบับพร้อมเวลา ให้คะแนนด้วยตัววัดทั่วไป (Harvard หรือ VADER) และรายการคำ crypto ที่สร้างจากการอ่านประกาศ 100 ฉบับแรกด้วยมือตามวิธีของ Loughran & McDonald (ไม่ใช้ฉบับเหล่านี้ทดสอบ) แบ่งกลุ่มขัดกันกับตรงกัน แล้วดูผลตอบแทนรายชั่วโมงและรายวัน
- **ข้อมูลที่ต้องใช้:** ประกาศพร้อมเวลา: บล็อกและบัญชีทางการ (ฟรี เก็บเอง) · ราคารายชั่วโมง: exchange (ฟรี) · พจนานุกรม Harvard และ Loughran & McDonald (ฟรี)
- **คำถามตอนทดสอบ:**
  - บอตที่ซื้อขายตามความรู้สึกของข่าวมีขนาดพอดันราคาไหม ข้อ 1 วัดได้ตรงๆ ถ้าไม่เห็น อาจเพราะบอตใช้ตัววัดที่ปรับกับ crypto แล้ว (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Loughran & McDonald ตรวจทุกคำที่อยู่ในอย่างน้อย 5% ของ 10-K ประกาศ crypto มีจำนวนน้อยกว่ามาก รายการคำจากตัวอย่างเล็กจะพลาดคำสำคัญไหม (ที่มา: การ์ด Loughran & McDonald หน้า 44)
  - ถ้าใช้ BERT ที่ fine-tune กับประกาศ crypto แทนรายการคำ จะเสี่ยงต่อปัญหาที่ Loughran & McDonald เตือนไว้ (เลือกคำตามผลตอบแทนแล้วผู้เขียนประกาศเลี่ยงคำ) มากกว่าหรือน้อยกว่า (ที่มา: การ์ด Loughran & McDonald หน้า 44)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2011-loughran-liability-dictionary.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-109

**ตลาดไทย: น้ำเสียงของคำอธิบายและการวิเคราะห์ของฝ่ายจัดการรายไตรมาส ใช้แทน earnings surprise ของหุ้นที่ไม่มีนักวิเคราะห์**

- **ที่มา:** [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), I-064 (ใช้ผลตอบแทนเทียบคู่แทน earnings surprise ของหุ้นไทย)
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q4, Q2, Q3
- **กลไกที่สมมติ:** บริษัทไทยส่งคำอธิบายและการวิเคราะห์ของฝ่ายจัดการ (MD&A) พร้อมงบรายไตรมาส หุ้นเล็กจำนวนมากไม่มีนักวิเคราะห์ จึงไม่มี earnings surprise ให้ใช้ เงินต่างชาติและกองทุนไม่ได้อ่านเอกสารภาษาไทยของหุ้นเหล่านี้ รายย่อยดูแค่ตัวเลขกำไร คำที่ฝ่ายจัดการเลือกใช้อธิบายแนวโน้ม (ชะลอตัว ไม่แน่นอน ฟื้นตัว) บอกสิ่งที่ตัวเลขยังไม่แสดง ข่าวในข้อความจึงเข้าราคาช้า ต้องใช้รายการคำที่สร้างสำหรับภาษาการเงินไทย ไม่ใช่แปลพจนานุกรมทั่วไป เพราะคำอย่าง หนี้สิน ต้นทุน ภาษี ไม่ได้เป็นลบในบริบทนี้ ตรงกับข้อค้นพบของ Loughran & McDonald
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การเปลี่ยนของสัดส่วนคำลบเทียบไตรมาสเดียวกันปีก่อน ทำนายผลตอบแทน 2–40 วันหลังวันส่งงบในทิศตรงข้าม เมื่อคุมการเปลี่ยนของกำไรแล้ว
  2. ผลแรงกว่าในหุ้นที่ไม่มีนักวิเคราะห์และไม่มีเอกสารฉบับภาษาอังกฤษ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: รายการคำที่แปลจากพจนานุกรมทั่วไปโดยไม่ปรับโดเมนทำนายอ่อนกว่ารายการคำการเงินไทยมาก ถ้าน้ำเสียงเป็นแค่เงาของตัวเลขกำไร รายการคำแบบไหนก็ควรทำนายพอกัน
- **ทดสอบเล็กสุด:** เก็บ MD&A ภาษาไทยของบริษัท 100–200 แห่ง 8 ไตรมาส สร้างรายการคำลบภาษาไทยจากการอ่านคำที่พบบ่อยด้วยมือบนไตรมาสแรกๆ ที่ไม่ใช้ทดสอบ นับคำหลังตัดคำ จัดพอร์ตสามกลุ่มตามการเปลี่ยนของน้ำเสียง ถือ 2–40 วันหลังวันส่งงบ
- **ข้อมูลที่ต้องใช้:** MD&A รายไตรมาส: เว็บ SET (ฟรีแบบดูทีละฉบับ การดึงเป็นชุดยังต้องหา) · วันส่งงบ: SET · ราคาหุ้นไทย: ผู้ใช้ต้องดึงเอง · PyThaiNLP (ฟรี) · ความครอบคลุมของนักวิเคราะห์: ยังต้องหาแหล่ง
- **คำถามตอนทดสอบ:**
  - MD&A ของบริษัทไทยเล็กหลายแห่งสั้นและเป็นแบบฟอร์ม จำนวนคำพอให้สัดส่วนคำลบนิ่งไหม (ที่มา: Loughran & McDonald กรองเอกสารที่มีน้อยกว่า 2,000 คำ, การ์ด Loughran & McDonald Table I หน้า 39)
  - การตัดคำภาษาไทยผิดทำให้นับคำผิดแค่ไหน Loughran & McDonald ใส่รูปผันเองแทน stemming เพราะความหมายเปลี่ยน ภาษาไทยมีปัญหาคำประสมแบบเดียวกันไหม (ที่มา: การ์ด Loughran & McDonald เชิงอรรถ 15 หน้า 43)
  - I-064 ใช้ผลตอบแทนเทียบคู่ในวันประกาศงบแทน earnings surprise สองวิธีวัดสิ่งเดียวกันไหม ถ้าใช้ร่วมกันได้อะไรเพิ่ม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2011-loughran-liability-dictionary.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-110

**ผู้บริหารเลี่ยงคำในรายการ: ช่องว่างระหว่างน้ำเสียงจากรายการคำกับน้ำเสียงจาก embedding กว้างขึ้นหลังรายการถูกเผยแพร่**

- **ที่มา:** [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](papers/cards/2019-reimers-sbert.md), [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](papers/cards/2018-devlin-bert.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Loughran & McDonald เลือกรายการคำยาวเพราะกังวลว่าถ้าผู้บริหารรู้ว่าคำไหนมีผลต่อราคา จะเลี่ยงคำนั้น รายการถูกเผยแพร่ฟรีและถูกใช้แพร่หลายตั้งแต่ราวปี 2011 ผู้บริหารและทนายที่รู้ว่าเอกสารถูกเครื่องอ่านมีแรงจูงใจเขียนข่าวร้ายด้วยคำที่ไม่อยู่ในรายการ ตัววัดแบบรายการคำจึงเห็นน้ำเสียงดีขึ้น ขณะที่ embedding ที่อ่านความหมายยังเห็นข่าวร้าย กองทุนที่ใช้รายการคำรู้ช้า บริษัทที่ช่องว่างกว้างคือบริษัทที่เขียนให้ข่าวร้ายผ่านเครื่องอ่าน ราคาปรับเมื่อข่าวร้ายปรากฏในงบ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ช่องว่างเฉลี่ยระหว่างน้ำเสียงจากรายการคำกับน้ำเสียงจาก embedding (ฝึกให้ทายน้ำเสียงจากประโยคที่คนติดป้าย) กว้างขึ้นหลังปี 2011 เทียบกับก่อน
  2. บริษัทที่ช่องว่างกว้างที่สุด (รายการคำบอกบวก embedding บอกลบ) มีผลตอบแทนติดลบในหกเดือนถัดไป
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลในข้อ 2 แรงกว่าในบริษัทที่สถาบันถือมาก (ผู้อ่านด้วยเครื่องมาก แรงจูงใจเลี่ยงคำสูง) ถ้าช่องว่างเป็นแค่ความคลาดเคลื่อนของสองเครื่องมือ ไม่ควรขึ้นกับว่าใครถือหุ้น
- **ทดสอบเล็กสุด:** ใช้ MD&A ของบริษัท 500 แห่งในปี 2006–2009 และ 2016–2019 วัดน้ำเสียงด้วยรายการ Fin-Neg และด้วย SBERT ที่ใส่หัว regression ฝึกกับประโยคที่ติดป้ายด้วยมือ 500–1,000 ประโยค เทียบการกระจายของช่องว่างระหว่างสองช่วงก่อน (ข้อ 1) ยังไม่ต้องดูผลตอบแทน
- **ข้อมูลที่ต้องใช้:** 10-K MD&A: EDGAR (ฟรี) · รายการคำ Loughran & McDonald: เว็บของ McDonald (ฟรี) · sentence-transformers (ฟรี) · การถือของสถาบัน: 13F (ฟรี) · ผลตอบแทน: CRSP หรือแหล่งฟรี
- **คำถามตอนทดสอบ:**
  - ถ้าใช้ LLM ที่ฝึกด้วยข้อมูลหลังปีทดสอบ embedding อาจรู้ผลของบริษัทแล้ว ต้องใช้โมเดลที่วันตัดข้อมูลก่อนช่วงทดสอบ หรือตรวจด้วยวิธีของ Gao (ที่มา: I-006, เช็กลิสต์บัญชีหน้างานข้อ 1)
  - ช่องว่างที่กว้างขึ้นอาจมาจากเอกสารยาวขึ้นและภาษากฎหมายที่เปลี่ยน ไม่ใช่การเลี่ยงคำ ต้องคุมความยาว (ที่มา: การ์ด Lazy Prices หน้า 2)
  - ข้อ 3 ใช้การถือของสถาบันเป็นตัวแทนของการอ่านด้วยเครื่อง log การดาวน์โหลดของ SEC ที่ Lazy Prices ใช้วัดได้ตรงกว่าไหม (ที่มา: การ์ด Lazy Prices หน้า 7)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2011-loughran-liability-dictionary.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-111

**บริษัทที่ชื่ออุตสาหกรรมเป็นคำลบในพจนานุกรมทั่วไป: เหมือง น้ำมันดิบ มะเร็ง ยางรถ ถูกตัวอ่านข่าวที่ใช้พจนานุกรมผิดโดเมนขายผิดทาง แล้วราคากลับ**

- **ที่มา:** [When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks](papers/cards/2011-loughran-liability-dictionary.md), ความรู้ทั่วไปของผู้ช่วย: ผู้ให้บริการคะแนนความรู้สึกข่าวบางรายใช้หรือเคยใช้พจนานุกรมทั่วไป ยังไม่ได้ตรวจ
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Loughran & McDonald ชี้ว่าคำในรายการลบของ Harvard อย่าง mine, cancer, crude, tire, capital เป็นชื่ออุตสาหกรรมมากกว่าข่าวร้าย ผู้เขียนวัดข้อนี้เพื่อเตือนเรื่องการจัดคำผิด แต่ไม่ได้ทดสอบกับราคา ถ้ายังมีระบบที่ให้คะแนนข่าวด้วยพจนานุกรมทั่วไปหรือโมเดลที่ไม่ปรับโดเมน บริษัทเหมือง น้ำมัน ยามะเร็ง ยางรถ จะได้คะแนนลบเป็นระบบในวันที่มีข่าวมาก กองทุนหรือบอตที่ซื้อขายตามคะแนนความรู้สึกข่าวขายหุ้นกลุ่มนี้ในวันข่าวโดยไม่ดูเนื้อหา ราคาจึงถูกกดในวันข่าวที่เนื้อหาเป็นกลาง แล้วกลับในไม่กี่วัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่บริษัทกลุ่มนี้มีข่าวที่พจนานุกรมทั่วไปให้ลบแต่รายการ Fin-Neg ให้กลาง ผลตอบแทนวันนั้นติดลบเมื่อเทียบกับวันไม่มีข่าว
  2. ส่วนที่ติดลบในข้อ 1 กลับใน 2–5 วัน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ความแรงของผลแปรตามสัดส่วนคำชื่ออุตสาหกรรมในข่าว และไม่เห็นรูปแบบนี้ในวันข่าวกลางของอุตสาหกรรมอื่น ถ้าเป็นแค่ความผันผวนที่สูงของหุ้นเหมืองและน้ำมัน ไม่ควรขึ้นกับสัดส่วนคำในข่าว
- **ทดสอบเล็กสุด:** เก็บพาดหัวข่าวพร้อมเวลาของบริษัทเหมือง น้ำมัน และยาสหรัฐฯ 50–100 บริษัทหนึ่งปี ให้คะแนนด้วย H4N และ Fin-Neg คัดวันที่สองตัววัดขัดกัน ทำ event study วันที่ 0 และ 2–5 เทียบกับวันข่าวที่สองตัววัดตรงกัน
- **ข้อมูลที่ต้องใช้:** พาดหัวข่าวพร้อมเวลา: แหล่งข่าวฟรีหรือ RSS ที่เก็บเอง (ย้อนหลังอาจต้องซื้อ) · พจนานุกรม Harvard-IV และ Loughran & McDonald (ฟรี) · ราคา: แหล่งฟรีหรือ CRSP
- **คำถามตอนทดสอบ:**
  - หลังงานนี้ตีพิมพ์ (2011) ผู้ให้บริการคะแนนความรู้สึกเปลี่ยนไปใช้รายการคำการเงินหรือโมเดลที่ปรับโดเมนหรือยัง ถ้าเปลี่ยนแล้ว ผลอาจเห็นเฉพาะช่วงก่อน ควรแบ่งช่วงทดสอบ (ที่มา: การ์ด Loughran & McDonald ต่างจากวิธีทั่วไปตรงไหน)
  - ข่าวหลายข่าวในวันเดียวกันอาจมีข่าวจริงปนอยู่ จะคัดวันข่าวกลางอย่างไรให้ไม่เลือกตามผลตอบแทน
  - รูปแบบเดียวกันเกิดกับหุ้นไทยในข่าวต่างประเทศที่เขียนถึงหุ้นไทยไหม เช่น กลุ่มที่ชื่อธุรกิจเมื่อแปลเป็นภาษาอังกฤษมีคำในรายการลบ
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2011-loughran-liability-dictionary.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-112

**Lazy Prices ของ 56-1 One Report: บริษัทไทยที่เปลี่ยนข้อความมาก โดยเฉพาะที่ไม่มีฉบับภาษาอังกฤษ ผลตอบแทนต่ำในเดือนต่อๆ มา**

- **ที่มา:** [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), [A Vector Space Model for Automatic Indexing](papers/cards/1975-salton-vector-space.md), I-069
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q4, Q2, Q3
- **กลไกที่สมมติ:** Cohen, Malloy & Nguyen พบว่านักลงทุนไม่เทียบข้อความปีนี้กับปีก่อน บริษัทที่เปลี่ยนข้อความมากมีผลตอบแทนต่ำ และราคาปรับเมื่อข่าวปรากฏภายหลัง ในตลาดไทยช่องว่างของความใส่ใจกว้างกว่า นักลงทุนต่างชาติซึ่งมีสัดส่วนการซื้อขายสูงส่วนใหญ่อ่านภาษาไทยไม่ได้ รายย่อยไทยไม่ได้อ่านรายงานประจำปีที่ยาวหลายร้อยหน้า ส่วนที่เปลี่ยน เช่น ปัจจัยความเสี่ยง ลูกค้ารายใหญ่ คดีความ จึงไม่มีใครเห็นจนกว่างบจะแสดงผล บริษัทที่ไม่มีฉบับภาษาอังกฤษคือที่ที่คนรู้ช้ามากที่สุด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บริษัทที่ cosine ระหว่าง 56-1 One Report ปีนี้กับปีก่อนต่ำที่สุด (เปลี่ยนมาก) มีผลตอบแทนต่ำกว่าบริษัทที่เปลี่ยนน้อยใน 3–12 เดือนถัดไป
  2. ไม่มีผลตอบแทนผิดปกติรอบวันเผยแพร่รายงาน
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลแรงกว่าในบริษัทที่ไม่มีฉบับภาษาอังกฤษ หรือที่ฉบับภาษาอังกฤษไม่ได้เปลี่ยนตามฉบับภาษาไทย ถ้าผลมาจากความเสี่ยงของบริษัทที่เปลี่ยนมาก ภาษาของรายงานไม่ควรเกี่ยว
- **ทดสอบเล็กสุด:** เก็บส่วนปัจจัยความเสี่ยงของ 56-1 One Report สองปีติดกันของบริษัทใน SET100 ทำ cosine และ Jaccard ตาม Lazy Prices จัดพอร์ตสามกลุ่ม เริ่มเดือนหลังวันเผยแพร่ ถือ 3–6 เดือน และบันทึกว่าบริษัทมีฉบับภาษาอังกฤษหรือไม่
- **ข้อมูลที่ต้องใช้:** 56-1 One Report ภาษาไทยและอังกฤษ: SET หรือ ก.ล.ต. (แหล่งดึงเป็นชุดยังต้องหา) · ราคาหุ้นไทยรายเดือน: ผู้ใช้ต้องดึงเอง
- **คำถามตอนทดสอบ:**
  - 56-1 One Report เริ่มใช้รูปแบบรวมราวปี 2022 (ตามความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ) ปีที่เปลี่ยนรูปแบบทำให้ทุกบริษัทดูเปลี่ยนมาก ต้องตัดปีนั้น แล้วเหลือกี่ปีให้ทดสอบ
  - SET100 มีราว 100 บริษัท พอร์ตสามกลุ่มมีกลุ่มละ 30 กว่าตัวและมีไม่กี่ปี ผลจะแยกจาก noise ได้แค่ไหน (ที่มา: Lazy Prices ใช้ข้อมูลทั้งตลาดสหรัฐฯ ปี 1995–2014, การ์ด Lazy Prices Section II)
  - รายงานภาษาไทยเป็น PDF การดึงข้อความและตัดตารางแบบที่ Lazy Prices ทำ (ตัดตารางที่ตัวเลขเกิน 15%) ทำกับ PDF ภาษาไทยได้ไหม (ที่มา: การ์ด Lazy Prices หน้า 11)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-cohen-lazy-prices.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-113

**Lazy Prices ของ crypto: การแก้ docs ส่วน tokenomics บน GitHub แบบเงียบๆ ทำนายผลตอบแทนติดลบในหลายสัปดาห์ถัดไป**

- **ที่มา:** [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), ผู้ใช้บอกว่าดู crypto บ่อยที่สุด (2026-12-10)
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** หลายโปรเจกต์เก็บ docs ไว้ใน repository บน GitHub ทุกการแก้มี commit พร้อมเวลา ต่างจาก 10-K ที่ออกปีละครั้ง เมื่อทีมแก้ส่วน tokenomics เช่น เลื่อนหรือเพิ่มการปลดล็อก เพิ่มเหรียญใน treasury หรือเปลี่ยนกลไกเผาเหรียญ ผู้ถือที่ไม่ได้ติดตาม repository ไม่เห็น ทีมมักไม่ประกาศการแก้แบบนี้ในบัญชีทางการ ข่าวเข้าราคาเมื่อผลเกิดจริง คือเหรียญถูกปลดล็อกหรือถูกขาย ซึ่งตามมาหลายสัปดาห์หลังการแก้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่ docs ส่วน tokenomics ถูกแก้มาก (ความคล้ายกับฉบับก่อนต่ำ) มีผลตอบแทนหลังหัก BTC ต่ำกว่าเหรียญที่ไม่ได้แก้ ในสองถึงแปดสัปดาห์ถัดไป
  2. ไม่มีผลตอบแทนผิดปกติในวันที่ commit
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลเกิดเฉพาะการแก้ส่วนที่เกี่ยวกับอุปทาน (tokenomics, vesting, treasury) ไม่เกิดกับการแก้ส่วน roadmap หรือคู่มือการใช้งาน ถ้าผลมาจากโปรเจกต์ที่ยังพัฒนาอยู่ (แก้บ่อย) ทุกส่วนควรให้ผลพอกัน
- **ทดสอบเล็กสุด:** เลือกเหรียญ 50–100 ตัวที่มี repository ของ docs สาธารณะ ดึงประวัติ commit หนึ่งถึงสองปี จัดไฟล์เป็นส่วนอุปทานกับส่วนอื่นด้วยชื่อไฟล์หรือหัวข้อ วัด cosine ของแต่ละส่วนก่อนและหลัง commit แล้วทำ event study สองถึงแปดสัปดาห์แยกตามส่วน
- **ข้อมูลที่ต้องใช้:** ประวัติ commit และเนื้อหาไฟล์: GitHub API (ฟรี จำกัดจำนวนครั้ง) · ราคา: exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - เวลาของ commit ตั้งย้อนหลังได้ ควรใช้เวลาที่ push หรือเวลาที่ GitHub บันทึก ซึ่งดึงได้ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ, เช็กลิสต์บัญชีหน้างานข้อ 1)
  - การแก้ docs จำนวนมากเป็นการแก้คำผิดหรือจัดรูปแบบ Lazy Prices ตัด HTML และตารางก่อนเทียบ ต้องกรองการแก้ที่ไม่ใช่เนื้อหาแบบเดียวกัน (ที่มา: การ์ด Lazy Prices หน้า 11)
  - Lazy Prices เทียบเอกสารประเภทเดียวกันในรอบเดียวกันเพราะฤดูกาล การแก้ docs ไม่มีรอบ จะใช้หน้าต่างเทียบเท่าไร (ที่มา: การ์ด Lazy Prices หน้า 14 และเชิงอรรถ 18)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-cohen-lazy-prices.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-114

**สลับตัวจุดชนวนของ Lazy Prices: ถือหุ้นที่เปลี่ยนข้อความมากเฉพาะช่วง 2–15 วันรอบวันประกาศงบครั้งถัดไป**

- **ที่มา:** [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), เลนส์ของรายย่อย (ของผู้ใช้): กรอบเวลา 2–15 วันและสินทรัพย์นอกเรดาร์
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, เปลี่ยนกรอบเวลา, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q3, Q2, Q4
- **กลไกที่สมมติ:** ผู้เขียนพบว่าผลตอบแทนของบริษัทที่เปลี่ยนข้อความมาก (changers) เกิดเมื่อข้อมูลถูกเปิดเผยภายหลังผ่านข่าว เหตุการณ์ หรือการประกาศงบ ถ้านักลงทุนไม่อ่านข้อความแต่ดูตัวเลขงบ ข่าวร้ายของ changer ควรเข้าราคากระจุกรอบวันประกาศงบถัดไป ไม่ได้กระจายทั้งสามเดือนที่ถือ การถือเฉพาะช่วงนั้นลดเวลาที่เงินถูกใช้ ซึ่งสำคัญกับรายย่อย ข้อนี้ยังแยกสองคำอธิบายออกจากกัน คือความไม่ใส่ใจ (ผลกระจุกที่วันเปิดเผย) กับค่าตอบแทนความเสี่ยง (ผลกระจายสม่ำเสมอ)
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนติดลบของกลุ่ม changers กระจุกในหน้าต่างรอบวันประกาศงบถัดไป (เช่น −5 ถึง +10 วัน) มากกว่าวันอื่นในช่วงถือ
  2. ผลตอบแทนต่อวันในหน้าต่างนั้นสูงกว่าผลตอบแทนต่อวันเฉลี่ยของการถือสามเดือนหลายเท่า
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: changers ที่ไม่มีวันประกาศงบในช่วงถือ ไม่มีผลตอบแทนติดลบเกินในช่วงนั้น ถ้าผลเป็นค่าตอบแทนความเสี่ยง ควรได้ทุกวันที่ถือไม่ว่าจะมีวันประกาศงบหรือไม่
- **ทดสอบเล็กสุด:** ทำตัววัด Sim_Cosine ตาม Lazy Prices สำหรับ 10-Q และ 10-K ของบริษัท 1,000 แห่งในสามปี จับวันประกาศงบถัดไปจาก 8-K (Item 2.02) แล้วแบ่งผลตอบแทนผิดปกติรายวันของกลุ่ม changers ตามระยะห่างจากวันประกาศงบ
- **ข้อมูลที่ต้องใช้:** 10-K, 10-Q, 8-K: EDGAR (ฟรี) · ผลตอบแทนรายวัน: แหล่งฟรีหรือ CRSP
- **คำถามตอนทดสอบ:**
  - หลังงานเผยแพร่เป็น working paper (SSRN ราวปี 2010 และ NBER ปี 2018) ผลยังอยู่ไหม ถ้าอ่อนลง หน้าต่างรอบวันประกาศงบยังเหลืออยู่ไหม (ที่มา: การ์ด Lazy Prices ปีและที่เผยแพร่)
  - ผู้เขียนเข้าเดือนหลังวันยื่นและถือสามเดือน หน้าต่าง 2–15 วันมีหุ้นต่อช่วงน้อยลงมาก การ short หุ้นกลุ่มนี้และค่าธรรมเนียมเป็นอย่างไร (ที่มา: การ์ด Lazy Prices หน้า 16, เช็กลิสต์บัญชีหน้างานข้อ 3)
  - ผู้เขียนใช้ผลตอบแทนรายเดือน ข้อนี้ต้องใช้รายวัน ผลรายเดือนแตกเป็นรายวันแล้วยังเห็นรูปแบบไหม
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-cohen-lazy-prices.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-115

**ใครอ่านแล้ว: log การดาวน์โหลดของ SEC บอกว่าบริษัทที่เปลี่ยนข้อความตัวไหนจะปรับราคาเร็ว ตัวไหนจะปรับช้า**

- **ที่มา:** [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), ความรู้ทั่วไปของผู้ช่วย: SEC เผยแพร่ EDGAR log file ย้อนหลังบางช่วงปี ยังไม่ได้ตรวจช่วงที่มี
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** Lazy Prices ใช้ log การดาวน์โหลดของ SEC เพื่อแสดงว่านักลงทุนไม่ได้อ่าน ไอเดียนี้ใช้ตัวเลขเดียวกันรายบริษัท ถ้า changer ตัวหนึ่งถูกดาวน์โหลดมากผิดปกติในไม่กี่วันหลังยื่น แปลว่ามีคนอ่านแล้ว คนกลุ่มนั้นอาจเป็นกองทุนที่ขายก่อน ราคาจะปรับเร็ว changer ที่ไม่มีใครดาวน์โหลดจะปรับช้าจนกว่างบจะออก สัญญาณเดียวกันจึงมีสองนาฬิกาที่ต่างกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ใน changers ที่ยอดดาวน์โหลดสูงผิดปกติในห้าวันแรก ผลตอบแทนติดลบเกิดในสองสัปดาห์แรกหลังยื่น
  2. ใน changers ที่ยอดดาวน์โหลดต่ำ ผลตอบแทนติดลบเกิดช้ากว่า และรวมสามเดือนแล้วมากกว่า
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ใน non-changers ยอดดาวน์โหลดสูงไม่ทำนายผลตอบแทนติดลบ ถ้ายอดดาวน์โหลดแค่วัดความสนใจที่มากับข่าวร้ายทั่วไป ควรทำนายได้ในทั้งสองกลุ่ม
- **ทดสอบเล็กสุด:** ดึง EDGAR log ของช่วงปีที่มี นับการดาวน์โหลด 10-K ต่อบริษัทในห้าวันแรกหลังยื่น โดยตัด crawler ตามเกณฑ์ที่กำหนดไว้ก่อน จับกับตัววัดการเปลี่ยนของ Lazy Prices แล้วดูเส้นผลตอบแทนสะสมรายวันของสี่กลุ่ม (changer หรือไม่ × ดาวน์โหลดสูงหรือต่ำ)
- **ข้อมูลที่ต้องใช้:** EDGAR log files: SEC (ฟรี ไฟล์ใหญ่มาก ช่วงปีที่มียังไม่ได้ตรวจ) · 10-K: EDGAR (ฟรี) · ผลตอบแทนรายวัน: แหล่งฟรีหรือ CRSP
- **คำถามตอนทดสอบ:**
  - log ของ SEC ปิดท้ายของ IP ไว้ การแยก crawler ออกจากคนทำได้ไม่สมบูรณ์ เกณฑ์ต้องกำหนดก่อนดูผล (ที่มา: การ์ด Lazy Prices หน้า 7 และเชิงอรรถ 7)
  - log มีเฉพาะบางช่วงปีและเผยแพร่หลังเหตุการณ์นาน ใช้ทดสอบกลไกได้แต่ใช้เป็นสัญญาณทันทีไม่ได้ ถ้ากลไกเห็น ตัวแทนแบบเวลาจริงคืออะไร เช่น ปริมาณซื้อขายผิดปกติหลังวันยื่น
  - ผู้เขียนใช้ข้อมูลนี้แล้ว ผลที่ได้ซ้ำกับสิ่งที่ผู้เขียนรายงานแค่ไหน ต้องอ่านส่วนผลของการ์ดในขั้น 5
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-cohen-lazy-prices.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-116

**วันที่ข่าวร้ายของ changer ถูกเปิดเผย: หุ้นที่กองทุนถือร่วมโดนขายตามแล้วกลับ ส่วนคู่แข่งที่ข้อความคล้ายลงแล้วไม่กลับ**

- **ที่มา:** [Lazy Prices](papers/cards/2020-cohen-lazy-prices.md), [Text-Based Network Industries and Endogenous Product Differentiation](papers/cards/2016-hoberg-tnic.md), I-001 (คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น), I-078, เลนส์ความสัมพันธ์สามแหล่งในสกิล idea-lab
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** เมื่อข่าวร้ายของ changer ปรากฏในงบ ราคาร่วง กองทุนที่ถือหุ้นนั้นเสียผลตอบแทน บางกองถูกไถ่ถอนหรือต้องลดความเสี่ยงตามกฎ จึงขายหุ้นอื่นในพอร์ตด้วย หุ้นที่กองทุนถือร่วมจึงลงโดยไม่มีข่าวของตัวเอง แล้วกลับ ส่วนคู่แข่งที่ข้อความใน TNIC ใกล้กับ changer อาจมีปัญหาพื้นฐานเดียวกัน (ความต้องการของตลาดลด ต้นทุนเพิ่ม) ลงแล้วไม่กลับ สองเส้นทางนี้ให้ทิศตรงข้ามในวันต่อๆ มา ตรงกับเลนส์ความสัมพันธ์สามแหล่ง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันประกาศงบที่ changer ราคาลงแรง หุ้นที่ถือร่วมใน 13F สูงแต่ TNIC ไม่เชื่อม ลงในวันนั้นและกลับใน 2–10 วัน
  2. หุ้นที่ TNIC เชื่อมแต่ถือร่วมต่ำ ลงในวันนั้นและลงต่อหรือไม่กลับ
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: ทิศในวันที่ 2–10 ตรงข้ามกันระหว่างสองกลุ่ม และกลุ่มแรกกลับมากขึ้นเมื่อกองทุนที่ถือร่วมมีเงินไหลออกในไตรมาสนั้น ถ้าการลงตามเป็นแค่ความกลัวทั้งตลาด สองกลุ่มควรกลับพอกัน
- **ทดสอบเล็กสุด:** หาวันประกาศงบของ changers ที่ราคาลงเกิน 2 sd ในสองปี หาหุ้นถือร่วมจาก 13F ไตรมาสก่อน (ใช้วันยื่นจริง) และคู่แข่งจาก TNIC แบ่ง 2×2 แล้วดูผลตอบแทนผิดปกติวันที่ 0 และ 2–10
- **ข้อมูลที่ต้องใช้:** 13F: EDGAR (ฟรี) · TNIC: Hoberg-Phillips (ฟรี) · 10-K, 10-Q และวันประกาศงบ: EDGAR (ฟรี) · ผลตอบแทนรายวัน: แหล่งฟรีหรือ CRSP · เงินไหลของกองทุน: ต้องหา (N-PORT หรือแหล่งที่ต้องซื้อ)
- **คำถามตอนทดสอบ:**
  - ไอเดียนี้ใช้ changer เป็นแค่ตัวจุดชนวน กลไกการถือร่วมคือของ I-001 ถ้าใช้วันข่าวร้ายทุกแบบแทน changer ผลเหมือนกันไหม ถ้าเหมือน ข้อความไม่ได้เพิ่มอะไรนอกจากการเลือกวัน
  - 13F มาช้าถึง 45 วัน การถือร่วม ณ วันข่าวอาจต่างจากไตรมาสก่อน (ที่มา: เช็กลิสต์บัญชีหน้างานข้อ 1)
  - การทดสอบ on-chain ของ I-078 ไม่เห็นเพื่อนบ้านจากการถือร่วมแยกจากตัวเทียบชัดขึ้นในวันตลาดลงแรง ในหุ้นสหรัฐฯ ที่ข้อมูลการถือละเอียดกว่า ผลต่างไหม (ที่มา: research/tests/I-078/result.md)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-cohen-lazy-prices.md ในขั้นขยาย 2026-12-10 (สายผู้อ่านข้อความ 10-K)
- **บทเรียนและไอเดียลูก:** –

### I-117

**PageRank บนกราฟผู้ถือเหรียญ: เหรียญที่จำนวน holder พุ่งแต่ PageRank ไม่ขยับ คือ holder ที่ปั่นจาก airdrop farming และจะถูกขายทิ้ง**

- **ที่มา:** [The PageRank Citation Ranking: Bringing Order to the Web](papers/cards/1999-page-pagerank.md), tools/idea_graph_toy.py (กราฟ holder-PPMI ของ 24 เหรียญ)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2, Q4
- **กลไกที่สมมติ:** Page และคณะสร้าง PageRank เพราะการนับ backlink ถูกปั่นได้ด้วยหน้าที่สร้างขึ้นจำนวนมาก จำนวน holder ของเหรียญถูกปั่นได้แบบเดียวกัน คนทำ airdrop farming สร้าง wallet จำนวนมากที่ถือแต่เหรียญที่กำลังแจก ส่วน wallet ที่ถือเหรียญสำคัญหลายตัวมานานเปรียบได้กับหน้าที่มี rank สูง ถ้าคำนวณ PageRank บนกราฟ wallet กับเหรียญ เหรียญที่ holder เพิ่มจาก farm จะได้ PageRank เพิ่มน้อย รายย่อยที่ดูจำนวน holder บนหน้า Etherscan หรือ CoinGecko เห็นการเติบโตแต่ไม่เห็นคุณภาพของ wallet ส่วน farmer มีแรงจูงใจให้ขายทันทีที่ได้เหรียญหรือเมื่อแคมเปญจบ แรงขายนี้กดราคาในไม่กี่วันถึงสองสัปดาห์
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่จำนวน holder เพิ่มมากที่สุดในหนึ่งสัปดาห์แต่ PageRank เพิ่มน้อยที่สุด มีผลตอบแทน 2–15 วันถัดไปต่ำกว่าเหรียญที่ holder และ PageRank เพิ่มไปด้วยกัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ส่วนต่างนี้กระจุกอยู่หลังวัน snapshot หรือวันจบแคมเปญของเหรียญนั้น และไม่เห็นในเหรียญที่ holder เพิ่มจากการ listing บน exchange ใหญ่ ถ้าเป็นแค่ momentum ของความนิยม ผลไม่ควรขึ้นกับปฏิทินแคมเปญ
  3. wallet ใหม่ของเหรียญกลุ่มนี้โอนเหรียญเข้า exchange เร็วกว่า wallet ใหม่ของเหรียญกลุ่มเทียบ
- **ทดสอบเล็กสุด:** เก็บ holder snapshot ของ 24 เหรียญใน idea_graph_toy.py ทุกสัปดาห์ 8–12 สัปดาห์ คำนวณ PageRank บนกราฟ wallet กับเหรียญ โดยใช้ E แบบ uniform ขนาด 0.15 ตามงานเดิม แล้วเรียงเหรียญตามผลต่างระหว่างการเปลี่ยนของ holder กับการเปลี่ยนของ PageRank และดูผลตอบแทน 2–15 วันของสองขั้ว
- **ข้อมูลที่ต้องใช้:** holder snapshot จาก Etherscan หรือไฟล์ holders ใน research/data/onchain (ฟรี แต่ต้องเก็บซ้ำรายสัปดาห์) · ราคารายวันจาก CoinGecko (ฟรี) · วันจบแคมเปญจากประกาศของโปรเจกต์ (ฟรี เก็บด้วยมือ)
- **คำถามตอนทดสอบ:**
  - Etherscan ให้ top holders แค่บางส่วน PageRank จาก top holders จับ wallet ของ farm ได้ไหม หรือ farm อยู่นอกรายชื่อทั้งหมด (ที่มา: ข้อมูลที่ idea_graph_toy.py ใช้)
  - PageRank เดิมใช้กราฟมีทิศ ส่วนกราฟ wallet กับเหรียญไม่มีทิศ จะกำหนดทิศและน้ำหนักอย่างไร และผลเปลี่ยนตามการเลือกนี้มากไหม (ที่มา: ผู้ช่วย จากสูตร R(u) ในการ์ด PageRank)
  - wallet ของ exchange และ pool ของ DEX ทำตัวเป็น hub ที่ดูด rank ควรตัดออกก่อนแบบที่ Page และคณะตัด dangling links ไหม (ที่มา: การ์ด PageRank หัวข้อ 2.7)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1999-page-pagerank.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-118

**Rank sink บนกราฟผู้ถือ: กลุ่มเหรียญที่ wallet ถือวนกันเองโดยไม่ถือเหรียญอื่นคือกลุ่มที่คนในคุม และสัปดาห์ที่วงเริ่มรั่วคือสัปดาห์ที่เริ่มกระจายของ**

- **ที่มา:** [The PageRank Citation Ranking: Bringing Order to the Web](papers/cards/1999-page-pagerank.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อมูลเดิม กลไกใหม่, สลับตัวจุดชนวน
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Page และคณะพบว่าวงของหน้าที่ลิงก์หากันเองโดยไม่มีลิงก์ออกจะสะสมคะแนนไว้ไม่ปล่อย จึงแก้ด้วย rank source E ในงานเดิมนี่คือปัญหาที่ต้องกำจัด แต่บนกราฟผู้ถือ วงแบบนี้คือเหรียญหลายตัวของทีมหรือกลุ่มเดียวกันที่ถือโดย wallet ชุดเดียวซึ่งไม่ถือเหรียญอื่น คนในคุม supply และพยุงราคา ตราบที่วงปิด ราคาไม่รับแรงขายจากข้างนอก เมื่อคนในเริ่มส่งเหรียญออกไปที่ wallet ใหม่หรือ exchange วงเริ่มมีลิงก์ออก ซึ่งแปลว่าเริ่มกระจายของให้รายย่อย คนข้างนอกเห็นช้าเพราะดูแค่ราคาและปริมาณ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่อยู่ในวงปิด ซึ่งวัดจาก PageRank แบบไม่มี E ที่สูงผิดปกติเมื่อเทียบกับแบบมี E มีความผันผวนรายวันต่ำกว่าเหรียญที่ market cap ใกล้กันในช่วงที่วงยังปิด
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: สัปดาห์ที่สัดส่วนการโอนออกนอกวงพุ่งขึ้น ตามด้วยผลตอบแทนติดลบใน 2–15 วัน แม้ราคาและปริมาณของสัปดาห์นั้นยังปกติ คำอธิบายแบบ momentum หรือ reversal จากราคาไม่ทำนายจังหวะนี้
  3. ผลตอบแทนติดลบหลังวงรั่วแรงกว่าเมื่อเหรียญในวงหลายตัวรั่วพร้อมกัน
- **ทดสอบเล็กสุด:** บนกราฟ holder ของเหรียญเล็ก 50–100 ตัว คำนวณ PageRank สองแบบ (ไม่มี E และ E แบบ uniform 0.15) หากลุ่มที่สองค่าต่างกันมาก แล้วนับการโอนออกนอกวงรายสัปดาห์จาก Etherscan และทำ event study ของสัปดาห์ที่การโอนออกพุ่ง
- **ข้อมูลที่ต้องใช้:** transfer และ holder ของ ERC-20 จาก Etherscan (ฟรี มี rate limit) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - วงปิดที่เห็นอาจเป็น vesting contract หรือ treasury ที่ล็อกตามกติกา ไม่ใช่คนในพยุงราคา จะแยกสองแบบนี้อย่างไร (ที่มา: ผู้ช่วย)
  - การโอนไป wallet ใหม่ของคนเดิมดูเหมือนรั่วแต่ไม่ใช่การขาย ต้องตามไปถึง deposit address ของ exchange ก่อนนับไหม (ที่มา: ผู้ช่วย)
  - วงบนกราฟเหรียญเล็กมีไม่กี่โหนด การวัดวงด้วยผลต่างของ PageRank สองแบบยังแยกวงได้ไหม หรือควรหา strongly connected component ตรงๆ (ที่มา: การ์ด PageRank หน้า 4 และ Figure 4)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1999-page-pagerank.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-119

**Personalized PageRank จากผู้ขายที่ถูกบังคับ: เมื่อกองทุนหรือบริษัทที่ล้มต้องเทเหรียญ เหรียญที่อยู่ใกล้พอร์ตนั้นบนกราฟถูกขายตามแล้วกลับ**

- **ที่มา:** [The PageRank Citation Ranking: Bringing Order to the Web](papers/cards/1999-page-pagerank.md), I-078
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Personalized PageRank ตั้ง E ไว้ที่หน้าเดียว ได้อันดับจากมุมมองของจุดนั้น หน้าใกล้จุดตั้งต้นได้คะแนนสูง ตลาด crypto มีผู้ขายที่ถูกบังคับเป็นระยะ เช่น ผู้ชำระบัญชีของบริษัทที่ล้ม กองทุนที่โดน margin call หรือ protocol ที่ถูก hack แล้วขาย treasury ถ้าตั้ง E ไว้ที่ wallet ของผู้ขายรายนั้น คะแนนของแต่ละเหรียญบอกว่าเหรียญอยู่ใกล้พอร์ตที่กำลังถูกเทแค่ไหน ทั้งที่ถือตรงและผ่าน wallet ที่ถือร่วม เช่น market maker คนเดียวกัน ผู้ขายไม่สนราคา ผู้ซื้อที่ปิดช่องว่างคือเทรดเดอร์ที่ถือ 2–15 วัน เมื่อแรงขายหมด เหรียญที่ถูกกดเพราะความใกล้แต่ไม่มีข่าวของตัวเองดีดกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ช่วงที่ผู้ขายเริ่มเท เหรียญที่คะแนน PPR สูงลดลงมากกว่าเหรียญที่ PPR ต่ำแต่ beta ต่อ BTC ใกล้กัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เหรียญที่ผู้ขายไม่ได้ถือเองแต่ได้ PPR สูงผ่าน wallet ที่ถือร่วมก็ลดลงด้วย และกลับตัวเร็วกว่าเหรียญที่ผู้ขายถือตรง คำอธิบายว่าผู้ขายเทแค่เหรียญที่ตัวเองถือไม่ทำนายผลในขั้นที่สอง
  3. ส่วนที่ลดลงเกินกลับคืนภายใน 15 วันหลังผู้ขายหยุดโอนเข้า exchange
- **ทดสอบเล็กสุด:** เลือกเหตุการณ์ผู้ขายถูกบังคับที่ระบุ wallet ได้สองถึงสามเหตุการณ์ คำนวณ PPR บนกราฟ holder ณ วันก่อนเหตุการณ์ แบ่งเหรียญเป็นสามกลุ่มตาม PPR แล้วดูผลตอบแทนสะสมตั้งแต่วันเริ่มเทจนถึง 15 วันหลังหยุดเท
- **ข้อมูลที่ต้องใช้:** wallet ที่ติดป้ายสาธารณะบน Etherscan (ฟรี) · holder snapshot ก่อนเหตุการณ์ที่สร้างจาก transfer log ของ Etherscan (ฟรี แต่ใช้เวลาดึง) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - snapshot ย้อนหลังที่สร้างจาก transfer log ตรงกับที่ตลาดเห็น ณ วันนั้นไหม (ที่มา: บัญชีหน้างานข้อ 1 ของ idea-lab)
  - จำนวนเหตุการณ์ที่ระบุ wallet ได้มีน้อย ผลจากสองสามเหตุการณ์แยกจากการขยับของทั้งตลาดในวันเดียวกันได้ไหม (ที่มา: ผู้ช่วย)
  - I-078 ใช้การถือร่วมโดยตรงอยู่แล้ว PPR เพิ่มอะไรเกินการนับเพื่อนบ้านขั้นเดียว (ที่มา: I-078)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1999-page-pagerank.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-120

**PageRank ของกราฟเงินหมุน: เหรียญที่เงินจากการ swap ไหลเข้าไปพักมากขึ้นติดกันหลายสัปดาห์คือปลายทางของ rotation ที่ยังเดินต่อ**

- **ที่มา:** [The PageRank Citation Ranking: Bringing Order to the Web](papers/cards/1999-page-pagerank.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา, กลับทิศ
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** random surfer ของ PageRank เดินตามลิงก์ไปเรื่อยๆ และคะแนนคือสัดส่วนเวลาที่อยู่ที่แต่ละหน้า ถ้าเปลี่ยนลิงก์เป็นการ swap บน DEX โดยขาย A ซื้อ B คือลิงก์ A ไป B ถ่วงด้วยมูลค่า คะแนนคือสัดส่วนของเงินที่หมุนในระบบแล้วไปพักที่เหรียญนั้น เทรดเดอร์ที่ไล่ธีมย้ายเงินจากธีมเก่าไปธีมใหม่เป็นทอดๆ คนที่เข้าก่อนคือ wallet ที่ดู on-chain ส่วนรายย่อยบน CEX เห็นจากราคาหลังจากนั้นหลายวัน การเปลี่ยนของคะแนนรายสัปดาห์จึงควรนำผลตอบแทน ในทางกลับกัน เหรียญที่คะแนนลดลงทั้งที่ราคายังขึ้นคือปลายทางเดิมที่เงินกำลังไหลออก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. การเพิ่มขึ้นของ PageRank ในกราฟ swap รายสัปดาห์ทำนายผลตอบแทน 2–15 วันถัดไปเป็นบวก หลังคุมผลตอบแทนของเหรียญเองและปริมาณซื้อขาย
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ผลแรงกว่าเมื่อเงินเข้ามาจากเหรียญที่ PageRank สูงมากกว่าเมื่อมาจากเหรียญเล็กหลายตัวที่ปริมาณรวมเท่ากัน การนับ net inflow ดิบไม่แยกสองกรณีนี้
  3. เหรียญที่ PageRank ลดลงสองสัปดาห์ติดขณะที่ราคายังขึ้น มีผลตอบแทนถัดไปต่ำกว่ากลุ่มเทียบ
- **ทดสอบเล็กสุด:** ดึง swap ของ DEX ใหญ่บน Ethereum หนึ่งแห่งย้อนหลัง 6 เดือน สร้างกราฟมีทิศรายสัปดาห์ระหว่างเหรียญที่ไม่ใช่ stablecoin คำนวณ PageRank แล้วเรียงเหรียญตามการเปลี่ยนของคะแนน และดูผลตอบแทนสองสัปดาห์ถัดไปของห้ากลุ่ม
- **ข้อมูลที่ต้องใช้:** event log ของ DEX ผ่าน Etherscan หรือ public RPC (ฟรี แต่ดึงช้า) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - swap ส่วนใหญ่ผ่าน stablecoin หรือ WETH ซึ่งเป็น hub ควรยุบ hub แล้วเชื่อมขาเข้ากับขาออกของ wallet เดียวกันแทนไหม (ที่มา: ผู้ช่วย)
  - swap ของ MEV bot และ arbitrage วนกลับในบล็อกเดียว ต้องกรองก่อนไหม และกรองแล้วเหลือข้อมูลพอไหม (ที่มา: ผู้ช่วย)
  - environment นี้ดึง log จำนวนมากจาก public RPC ได้ไหม หรือผู้ใช้ต้องดึงให้ (ที่มา: ขั้น 3 ของ idea-lab)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 1999-page-pagerank.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-121

**Label propagation ที่ clamp เหรียญที่ exchange ใหญ่เพิ่งรับเข้า: ส่งป้ายไปตามกราฟผู้ถือเพื่อทายตัวถัดไปที่จะถูกรับ**

- **ที่มา:** [Learning from Labeled and Unlabeled Data with Label Propagation](papers/cards/2002-zhu-label-propagation.md), I-099, tools/idea_graph_toy.py
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q1, Q2, Q4
- **กลไกที่สมมติ:** ใน label propagation จุดที่รู้ป้ายถูก clamp กลับเป็นค่าจริงทุกรอบ จึงเป็นแหล่งปล่อยป้ายที่ไม่หมด และป้ายไหลผ่านจุดที่ไม่มีป้ายตามบริเวณที่หนาแน่น ในตลาด เหรียญที่ exchange ใหญ่เพิ่งรับเข้าซื้อขายคือจุดที่รู้ป้าย การรับเข้ามักผ่านคนกลุ่มเดียวกัน คือ VC และ market maker ที่ถือหลายเหรียญและมีช่องทางกับ exchange คนกลุ่มนี้ทิ้งรอยไว้บนกราฟผู้ถือ เหรียญที่ได้ป้ายใกล้การ listing สูงแต่ยังไม่ถูกรับเข้าคือเหรียญที่คนในรู้ก่อน รายย่อยรู้ตอนประกาศ และวันประกาศมีแรงซื้อจากผู้ใช้ที่เพิ่งเข้าถึงเหรียญ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่คะแนน LP อยู่สูงสุดหนึ่งในห้ามีโอกาสถูก exchange ใหญ่ประกาศรับเข้าในสามเดือนถัดไปมากกว่ากลุ่มคะแนนต่ำ หลังคุม market cap และปริมาณซื้อขาย
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เหรียญที่ได้คะแนนสูงผ่านเส้นทางสองขั้นขึ้นไป ซึ่งไม่มี wallet ร่วมกับเหรียญที่ถูกรับเข้าโดยตรง ก็มีโอกาสสูงขึ้นด้วย kNN บนเพื่อนบ้านขั้นเดียวไม่ทำนายผลนี้ เหมือนตัวอย่าง 3 Bands ของ Zhu
  3. ราคาของเหรียญคะแนนสูงเริ่มขยับขึ้น 2–15 วันก่อนวันประกาศ มากกว่าเหรียญคะแนนต่ำที่ถูกรับเข้าเหมือนกัน
- **ทดสอบเล็กสุด:** ใช้รายการ listing ของ exchange ใหญ่หนึ่งแห่งย้อนหลังหนึ่งปีเป็นป้าย clamp บนกราฟ holder-PPMI ของ idea_graph_toy.py ตามวัน แล้วดูว่าคะแนนของเหรียญที่ยังไม่ listing แยกเหรียญที่ถูกรับเข้าในสามเดือนต่อมาได้แค่ไหน เทียบกับการเรียงตาม market cap
- **ข้อมูลที่ต้องใช้:** ประกาศ listing จากหน้า announcement ของ exchange (ฟรี) · holder snapshot จาก Etherscan (ฟรี) · ราคาและ market cap จาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - กราฟที่ใช้ต้องเป็นของก่อนวันประกาศ ถ้าใช้ snapshot ปัจจุบัน wallet ที่ซื้อหลัง listing จะรั่วเข้ามาในป้าย จะสร้าง snapshot ย้อนหลังได้ไหม (ที่มา: บัญชีหน้างานข้อ 1 ของ idea-lab)
  - Zhu ตั้ง σ ด้วย minimum spanning tree บนข้อมูลตัวเลขเขียนมือ บนกราฟ holder-PPMI ควรใช้น้ำหนัก PPMI ตรงๆ หรือแปลงผ่าน exp(−d²/σ²) ก่อน (ที่มา: การ์ด Zhu หัวข้อ 2.1 และ 2.4)
  - I-099 วัดผลของ listing ต่อเพื่อนบ้านหลังประกาศ ไอเดียนี้ทายก่อนประกาศ สองไอเดียใช้ข้อมูล listing ชุดเดียวกันได้ไหม (ที่มา: I-099)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2002-zhu-label-propagation.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-122

**ส่งป้ายแรงขายบังคับผ่านเหรียญที่ไม่มีป้าย: เหรียญที่ห่างสองขั้นจากเหรียญที่โดน unlock หรือ liquidation ก็ถูกกดแล้วกลับ**

- **ที่มา:** [Learning from Labeled and Unlabeled Data with Label Propagation](papers/cards/2002-zhu-label-propagation.md), I-078
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** ในวันที่เหรียญบางตัวมีเหตุบังคับขาย เช่น วันปลดล็อก token ก้อนใหญ่ หรือวันที่ perp ของเหรียญนั้นมี liquidation สูง เหรียญเหล่านั้นคือจุดที่รู้ป้ายและถูก clamp เป็นแหล่งปล่อยแรงขาย ผู้ถือที่โดนบังคับขายเหรียญหนึ่งมักขายเหรียญอื่นในพอร์ตเพื่อหาหลักประกันหรือลดความเสี่ยง wallet ที่ถือเหรียญเหล่านั้นต่อก็ทำแบบเดียวกันเป็นทอด label propagation ให้คะแนนแรงขายที่ไหลผ่านเหรียญกลางทาง ไม่ใช่แค่เพื่อนบ้านตรง ผู้ซื้อที่ปิดช่องว่างคือคนที่เห็นว่าเหรียญที่ถูกกดไม่มีข่าวของตัวเอง ซึ่งรายย่อยที่ถือ 2–15 วันทำได้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่มีเหตุบังคับขาย เหรียญที่ไม่มีเหตุของตัวเองแต่ได้คะแนน LP สูงมีผลตอบแทนวันนั้นต่ำกว่าเหรียญคะแนนต่ำ หลังคุม beta ต่อ BTC
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ผลนี้เห็นในเหรียญที่ห่างสองขั้นซึ่งไม่มี wallet ร่วมกับเหรียญต้นเหตุด้วย การถือร่วมตรงแบบ I-078 ไม่ทำนายผลในเหรียญกลุ่มนี้
  3. ส่วนที่ถูกกดในเหรียญขั้นที่สองกลับคืนใน 2–15 วัน มากกว่าส่วนที่ถูกกดในเหรียญต้นเหตุซึ่งมี supply ใหม่เข้าจริง
- **ทดสอบเล็กสุด:** รวบรวมวันปลดล็อกใหญ่ 20–30 เหตุการณ์ clamp เหรียญต้นเหตุเป็นป้าย 1 รันสามขั้นของ Zhu บนกราฟ holder แล้วเทียบผลตอบแทนวันเหตุการณ์และ 2–15 วันหลังของเหรียญขั้นเดียว สองขั้น และไม่เชื่อม
- **ข้อมูลที่ต้องใช้:** ปฏิทินปลดล็อกจากเอกสารโปรเจกต์หรือเว็บติดตาม unlock (บางแหล่งฟรี บางแหล่งต้องจ่าย) · liquidation รายเหรียญจาก public API ของ exchange (ฟรีบางส่วน) · holder snapshot จาก Etherscan (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - กราฟแบบ fully connected ของ Zhu ทำให้ทุกเหรียญได้คะแนนบ้าง ควรตัดเส้นที่อ่อนเหลือแค่ kNN ก่อนไหม และผลเปลี่ยนตามการตัดมากไหม (ที่มา: การ์ด Zhu หัวข้อ 2.1)
  - วันปลดล็อกรู้ล่วงหน้า คนขายก่อนวันจริงได้ ควรวัดผลตั้งแต่วันไหน (ที่มา: ผู้ช่วย)
  - ผลขั้นที่สองอาจมาจากเหรียญเล็กทั้งหมดลงพร้อมกันในวันตลาดแย่ จะใช้กลุ่มสุ่มที่ market cap ใกล้กันเป็นตัวเทียบอย่างไร (ที่มา: การ์ด asif1424 เรื่องกราฟสุ่มเป็นกลุ่มควบคุม)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2002-zhu-label-propagation.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-123

**ป้ายจากผู้ถือกับป้ายจาก CoinGecko ไม่ตรงกัน: เหรียญตามธีมที่ผู้ถือมองด้วยความล่าช้าหลายวัน แต่ถูกตะกร้า category ลากในวันเดียวแล้วกลับ**

- **ที่มา:** [Learning from Labeled and Unlabeled Data with Label Propagation](papers/cards/2002-zhu-label-propagation.md), I-105, I-086
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** clamp ป้าย category ของเหรียญที่ชัดเจน เช่น เหรียญหลักของแต่ละธีม แล้วส่งป้ายบนกราฟผู้ถือ จะได้ธีมตามสายตาผู้ถือของเหรียญที่เหลือ บางเหรียญถูก CoinGecko ติดป้ายธีมหนึ่ง แต่ผู้ถือจริงเป็นคนของอีกธีม เหรียญนี้จึงมีคนสองกลุ่มซื้อขาย คนที่ซื้อตะกร้าตามป้าย category เช่น บอทและรายย่อยที่ดูหน้า category ลากราคาในวันเดียวกับ category แต่ไม่ถือต่อ ส่วนผู้ถือจริงย้ายเงินตามธีมของตัวเองช้ากว่าหลายวัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. วันที่ category ตามป้าย CoinGecko ขึ้นแรง เหรียญที่ป้ายจาก LP ไม่ตรงกับ category ขึ้นตามในวันนั้นแล้วกลับใน 2–5 วัน มากกว่าเหรียญที่ป้ายตรงกัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เมื่อธีมตามป้าย LP ขึ้นแรง เหรียญกลุ่มนี้ตามด้วยความล่าช้าหลายวัน ไม่ใช่ในวันเดียวกัน ถ้าความสัมพันธ์มาจากปัจจัยเสี่ยงร่วมล้วนๆ ควรขยับพร้อมกัน
  3. เหรียญที่ entropy ของป้าย LP สูง ซึ่งแปลว่าผู้ถือมาจากหลายธีม มีความผันผวนสูงกว่ากลุ่มเทียบในวันที่ธีมสลับกันนำ
- **ทดสอบเล็กสุด:** ใช้ 24 เหรียญใน idea_graph_toy.py clamp ป้ายของเหรียญหลักธีมละหนึ่งถึงสองตัว รัน LP แล้วเทียบกับ category ของ CoinGecko นับเหรียญที่ไม่ตรง แล้วทำ event study ของวันที่ category ขึ้นแรงและวันที่ธีมตามป้าย LP ขึ้นแรง
- **ข้อมูลที่ต้องใช้:** category จาก CoinGecko (ฟรี) · holder snapshot ที่ repo มีอยู่ (ฟรี) · ราคารายวันจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - 24 เหรียญมีเหรียญที่ป้ายไม่ตรงกี่ตัว พอสำหรับ event study ไหม หรือต้องขยายกราฟก่อน (ที่มา: ผู้ช่วย)
  - Zhu เสนอ Class Mass Normalization เพราะป้ายเอียงไปทางคลาสใหญ่ ธีมที่มีเหรียญหลักมากจะดูดป้ายไปหมดไหม (ที่มา: การ์ด Zhu หัวข้อ 2.5)
  - I-105 ใช้คำนามในเอกสาร และ I-086 ใช้สองโมเดลข้อความ ไอเดียนี้ใช้ผู้ถือ เหรียญที่ทั้งสามแหล่งไม่ตรงกับ category ให้ผลต่างจากเหรียญที่ไม่ตรงแค่แหล่งเดียวไหม (ที่มา: I-105 และ I-086)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2002-zhu-label-propagation.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-124

**เพื่อนบ้านที่มีเพื่อนน้อยส่งสัญญาณแรงกว่า: ใช้การถ่วง 1/√(d_i d_j) ของ GCN แยกสัญญาณจากเหรียญเฉพาะกลุ่มออกจากเหรียญ hub บนกราฟผู้ถือ**

- **ที่มา:** [Semi-Supervised Classification with Graph Convolutional Networks (GCN)](papers/cards/2017-kipf-gcn.md), tools/idea_graph_toy.py
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** GCN ลดน้ำหนักเพื่อนบ้านที่ degree สูง บนกราฟผู้ถือ เหรียญ degree สูงคือเหรียญที่ทุกคนถือ การขยับของมันคือการขยับของทั้งตลาดที่ทุกคนเห็นพร้อมกัน ส่วนเหรียญ degree ต่ำที่ถือร่วมกันคือคนกลุ่มเฉพาะ เช่น ชุมชนของ ecosystem เดียว เมื่อคนกลุ่มนี้มีข่าวหรือเงินเข้าออก เหรียญหนึ่งขยับก่อน และเหรียญที่เหลือในกลุ่มตามหลังเพราะคนนอกกลุ่มไม่ได้ดู ค่าเฉลี่ยเพื่อนบ้านแบบถ่วงของ GCN จึงควรนำผลตอบแทนได้ดีกว่าค่าเฉลี่ยธรรมดา เฉพาะตรงที่สองค่าให้คำตอบต่างกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนเพื่อนบ้านสัปดาห์ก่อนที่ถ่วงแบบ GCN ทำนายผลตอบแทน 2–15 วันถัดไปของเหรียญ หลังคุมผลตอบแทนของเหรียญเองและของ BTC
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: พลังทำนายมาจากเพื่อนบ้าน degree ต่ำเกือบทั้งหมด ถ้าแยกเพื่อนบ้านตาม degree กลุ่ม hub ไม่ช่วยทำนาย ถ้าผลเป็นแค่ beta ที่ปรับช้า กลุ่ม hub ควรทำนายได้มากกว่า
  3. ในวันที่ค่าเฉลี่ยแบบ GCN กับค่าเฉลี่ยธรรมดาต่างเครื่องหมาย ทิศของผลตอบแทนถัดไปตามค่าแบบ GCN บ่อยกว่าครึ่ง
- **ทดสอบเล็กสุด:** บนกราฟ holder-PPMI ของ idea_graph_toy.py คำนวณค่าเฉลี่ยเพื่อนบ้านสองแบบ คือแบบธรรมดาและแบบ D̃^(−1/2) Ã D̃^(−1/2) จากผลตอบแทนรายสัปดาห์ แล้ว regression ผลตอบแทนสัปดาห์ถัดไปบนทั้งสองตัวพร้อมกัน โดยยังไม่ต้องฝึก W
- **ข้อมูลที่ต้องใช้:** holder snapshot ที่ repo มีอยู่ (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - 24 เหรียญมีเหรียญ degree ต่ำไม่กี่ตัว ผลจะขึ้นกับเหรียญสองสามตัวไหม และควรขยายเป็นกี่เหรียญ (ที่มา: ผู้ช่วย)
  - Kipf และ Welling ชี้ว่าเส้นในกราฟไม่จำเป็นต้องหมายถึงความคล้าย เส้น PPMI ของผู้ถือหมายถึงอะไรเมื่อผู้ถือเป็น exchange หรือ contract (ที่มา: การ์ด GCN หัวข้อ 1)
  - การ์ด asif1424 พบว่า MLP ที่เฉลี่ยเพื่อนบ้านด้วยมือไม่ชนะ feature ของตัวเองบนกราฟราคา กราฟผู้ถือให้ผลต่างไหม (ที่มา: การ์ด asif1424)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-kipf-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-125

**ข่าวเดินทีละขั้น: เพื่อนของเพื่อนตามช้ากว่าเพื่อนตรง วัดความเร็วการกระจายข้อมูลด้วยจำนวนขั้นแบบชั้นของ GCN**

- **ที่มา:** [Semi-Supervised Classification with Graph Convolutional Networks (GCN)](papers/cards/2017-kipf-gcn.md), I-068
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อมูลเดิม กลไกใหม่, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** GCN สองชั้นทำให้โหนดเห็นเพื่อนของเพื่อน ในตลาด ข้อมูลไม่ได้ไปถึงทุกคนพร้อมกัน คนที่ถือเหรียญ A กับ B เห็นข่าวของ A แล้วปรับ B ในวันแรกๆ คนที่ถือ B กับ C ปรับ C หลังเห็น B ขยับอีกที ถ้ากลไกเป็นแบบนี้ ความล่าช้าควรเพิ่มตามจำนวนขั้นบนกราฟ เหมือนแต่ละชั้นของ GCN คือหนึ่งช่วงเวลา บน SET ใช้กราฟกลุ่มบริษัทที่ถือหุ้นไขว้กันได้แบบเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนของเพื่อนบ้านขั้นเดียวทำนายวันที่ 1–3 ถัดไป ส่วนเพื่อนบ้านขั้นที่สองทำนายวันที่ 3–10 ได้มากกว่าวันที่ 1–3
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: จุดสูงสุดของ cross-correlation เลื่อนไปทาง lag ที่ยาวขึ้นตามจำนวนขั้น ถ้าความสัมพันธ์มาจากปัจจัยร่วมที่ทุกคนเห็นพร้อมกัน ทุกขั้นควรมีจุดสูงสุดที่ lag 0
  3. ความล่าช้าต่อขั้นยาวกว่าในเหรียญที่ไม่มี perp บน exchange ใหญ่ ซึ่งมีคนทำ arbitrage น้อยกว่า
- **ทดสอบเล็กสุด:** บนกราฟ holder ของ 24 เหรียญหรือขยายเป็น 100 เหรียญ จัดคู่ตามระยะบนกราฟ 1 2 และ 3 ขั้น แล้วพล็อต cross-correlation ของผลตอบแทนผิดปกติรายวันที่ lag 0–15 แยกตามระยะ
- **ข้อมูลที่ต้องใช้:** holder snapshot (ฟรี) · ราคารายวันจาก CoinGecko (ฟรี) · สำหรับ SET ใช้ผู้ถือหุ้นใหญ่จาก 56-1 One Report (ฟรี) และราคาจาก Yahoo Finance (ฟรี)
- **คำถามตอนทดสอบ:**
  - เหรียญส่วนใหญ่ขยับตาม BTC ในวันเดียวกัน ควรหัก beta ต่อ BTC ก่อนคำนวณ cross-correlation ไหม และใช้ beta ช่วงไหน (ที่มา: ผู้ช่วย)
  - tools/idea_graph_toy.py แสดงว่าส่งข้อมูลหลายรอบแล้วทุกจุดกลายเป็นค่าเดียวกัน ระยะสามขั้นบนกราฟเล็กยังแยกจากค่าเฉลี่ยทั้งตลาดได้ไหม (ที่มา: tools/idea_graph_toy.py และการ์ด GCN หน้า 3)
  - I-068 วัดนาฬิกาความสนใจตามระยะในกราฟซัพพลายเชน กราฟผู้ถือมีความเร็วต่อขั้นต่างกันไหม (ที่มา: I-068)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-kipf-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-126

**GCN ที่ยังไม่ฝึกเป็นตัวจัดกลุ่ม: คู่เหรียญในกลุ่มเดียวกันจาก embedding น้ำหนักสุ่มที่ราคาแยกกัน บรรจบใน 2–15 วัน**

- **ที่มา:** [Semi-Supervised Classification with Graph Convolutional Networks (GCN)](papers/cards/2017-kipf-gcn.md), [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, สลับตลาด
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Kipf และ Welling แสดงว่า GCN สามชั้นที่น้ำหนักยังสุ่มก็แยกกลุ่มใน karate club network ได้ แปลว่าโครงสร้างกราฟอย่างเดียวพอจัดกลุ่มโดยไม่ต้องมีป้ายหรือการฝึก ซึ่งตัดปัญหาที่การ์ด asif1424 ชี้ว่าผลอาจมาจากความจุของโมเดล เหรียญกลุ่มเดียวกันบนกราฟผู้ถือมีผู้ถือชุดเดียวกัน เมื่อสองเหรียญในกลุ่มแยกกันเพราะมีคนขายเหรียญเดียวเพื่อหาเงินสดหรือย้ายพอร์ต ไม่ใช่เพราะข่าว ผู้ถือที่เหลือซึ่งถือทั้งสองตัวเห็นช่องว่างและปิดช่องว่าง ตาม lens ความสัมพันธ์ผ่านคนถือ ส่วนที่เบี่ยงเพราะ flow ควรกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ในกลุ่มเดียวกันจาก GCN น้ำหนักสุ่มที่ spread เบี่ยงเกินสองส่วนเบี่ยงเบนมาตรฐาน บรรจบใน 2–15 วันบ่อยกว่าคู่ที่จับจาก correlation ของราคาในช่วงเดียวกัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ผลการบรรจบใกล้เดิมเมื่อสุ่มน้ำหนักใหม่หลายชุด แต่หายไปเมื่อเปลี่ยนเป็นกราฟสุ่มที่ degree ใกล้กัน แปลว่าผลมาจากโครงสร้างกราฟ ไม่ใช่จากโมเดล
  3. คู่ที่แยกเพราะเหรียญหนึ่งมีข่าวของตัวเอง เช่น ประกาศ listing ไม่บรรจบ
- **ทดสอบเล็กสุด:** สร้าง embedding ของ 24 เหรียญด้วย Â·tanh(Â X W) น้ำหนักสุ่ม 20 ชุด โดยให้ X เป็นเมทริกซ์ identity จัดกลุ่มด้วย k-means แล้วนับการบรรจบของคู่ในกลุ่มเดียวกันเทียบกับคู่จากกราฟสุ่ม
- **ข้อมูลที่ต้องใช้:** holder snapshot ที่ repo มีอยู่ (ฟรี) · ราคาจาก CoinGecko (ฟรี) · ค่าธรรมเนียมและ funding rate จาก public API ของ exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - กลุ่มจาก GCN น้ำหนักสุ่มต่างจาก spectral clustering ตรงๆ บนกราฟเดียวกันไหม ถ้าไม่ต่าง GCN เพิ่มอะไร (ที่มา: ผู้ช่วย จากภาคผนวก A ของการ์ด GCN)
  - การ short ขาหนึ่งของคู่เหรียญเล็กทำได้ผ่าน perp เท่านั้น funding rate กินกำไรของการถือ 2–15 วันแค่ไหน (ที่มา: Q3)
  - กลุ่มบนกราฟผู้ถือเปลี่ยนเร็วแค่ไหน ต้องสร้างใหม่ทุกสัปดาห์หรือทุกเดือน (ที่มา: การ์ด Matsunaga เรื่อง rolling window)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-kipf-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-127

**GraphSAGE กับเหรียญที่เพิ่งเปิดซื้อขาย: ใช้เหรียญอื่นในพอร์ตของผู้ถือชุดแรกทายว่าใครจะเทขายใน 15 วันแรก**

- **ที่มา:** [Inductive Representation Learning on Large Graphs (GraphSAGE)](papers/cards/2017-hamilton-graphsage.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q1, Q2, Q4
- **กลไกที่สมมติ:** GraphSAGE สร้าง embedding ของโหนดใหม่จาก feature ของเพื่อนบ้านโดยไม่ต้องฝึกใหม่ เหรียญที่เพิ่งเปิดซื้อขายไม่มีประวัติราคา แต่มีผู้ถือชุดแรก ได้แก่ ผู้รับ airdrop นักลงทุนรอบ presale และ market maker และผู้ถือเหล่านี้มีพอร์ตเหรียญอื่น ถ้าผู้ถือชุดแรกเป็น wallet ที่เคยรับ airdrop แล้วขายทันทีในเหรียญอื่น แรงขายในสัปดาห์แรกจะสูง ถ้าเป็น wallet ที่ถือยาว แรงขายต่ำ รายย่อยที่ซื้อวันแรกเห็นแค่ราคาและกระแส คนที่ปิดช่องว่างคือคนที่รอให้แรงขายของ farmer หมดก่อนเข้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญใหม่ที่ผู้ถือชุดแรกมีประวัติขายเหรียญ airdrop อื่นเร็ว มีผลตอบแทนวันที่ 1–15 ต่ำกว่าเหรียญใหม่ที่ผู้ถือชุดแรกถือนาน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ความต่างนี้ยังอยู่หลังคุมขนาด airdrop เทียบ supply และ FDV ตอนเปิด ถ้าเป็นแค่ผลของ supply ใหม่ องค์ประกอบของผู้ถือไม่ควรมีผลเพิ่ม
  3. correlation ของเหรียญใหม่กับตะกร้าเหรียญที่ผู้ถือชุดแรกถือสูงตั้งแต่สัปดาห์แรก ก่อนมีประวัติราคาพอให้ใครคำนวณ correlation
- **ทดสอบเล็กสุด:** เลือกเหรียญ ERC-20 ที่เปิดซื้อขายใน 12 เดือนที่ผ่านมา 20–40 ตัว ดึงผู้รับเหรียญชุดแรกจาก transfer log วัดสัดส่วน wallet ที่เคยขายเหรียญ airdrop อื่นภายในเจ็ดวัน ซึ่งเป็น mean aggregator อย่างง่ายของ feature เพื่อนบ้าน แล้วเทียบผลตอบแทน 15 วันแรกของสองครึ่ง
- **ข้อมูลที่ต้องใช้:** transfer log จาก Etherscan (ฟรี มี rate limit) · ราคาเริ่มต้นจาก CoinGecko หรือ public API ของ exchange (ฟรี) · ขนาด airdrop จากเอกสารโปรเจกต์ (ฟรี เก็บด้วยมือ)
- **คำถามตอนทดสอบ:**
  - การระบุว่า wallet ไหนเป็น farmer ต้องใช้ประวัติก่อนวันเปิดเท่านั้น จะกันข้อมูลหลังวันเปิดไม่ให้รั่วเข้ามาอย่างไร (ที่มา: บัญชีหน้างานข้อ 1 ของ idea-lab)
  - ราคาวันแรกผันผวนมากและแต่ละ exchange เปิดไม่พร้อมกัน ควรเริ่มนับผลตอบแทนจากราคาไหน (ที่มา: ผู้ช่วย)
  - Hamilton และคณะใช้ degree เป็น feature เมื่อไม่มี feature อื่น จำนวนผู้ถือชุดแรกอย่างเดียวให้ผลใกล้กับองค์ประกอบผู้ถือไหม (ที่มา: การ์ด GraphSAGE หน้า 2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-hamilton-graphsage.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-128

**ตัวเองกับเพื่อนบ้านแยกกัน: สัดส่วนน้ำหนักเพื่อนบ้านแบบ GraphSAGE ที่พุ่งขึ้นบอกว่าตลาดเทรดเหรียญเป็นตะกร้า และธีมใกล้หมดแรง**

- **ที่มา:** [Inductive Representation Learning on Large Graphs (GraphSAGE)](papers/cards/2017-hamilton-graphsage.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** GraphSAGE เก็บส่วนของตัวเองกับสรุปของเพื่อนบ้านแยกกันแล้วให้โมเดลเรียนว่าจะใช้แต่ละส่วนแค่ไหน ผู้เขียนรายงานว่า concat ช่วยมาก แต่ไม่ได้ติดตามว่าน้ำหนักสองส่วนเปลี่ยนตามเวลาอย่างไร ในตลาด ช่วงที่เงินไล่ธีม คนซื้อขายเหรียญเป็นตะกร้า ข้อมูลของเพื่อนบ้านจึงอธิบายผลตอบแทนได้มากกว่าข้อมูลของตัวเอง ช่วงที่ตลาดเงียบ ข่าวของแต่ละเหรียญสำคัญกว่า ถ้าน้ำหนักของเพื่อนบ้านพุ่ง แปลว่าคนไล่ธีมเข้ามาเต็มแล้ว ผู้ซื้อรายใหม่เหลือน้อย
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ใน regression แบบ rolling ของผลตอบแทนเหรียญบนตัวแปรของตัวเองและค่าเฉลี่ยเพื่อนบ้านแยกกัน สัดส่วนสัมประสิทธิ์ของเพื่อนบ้านสูงขึ้นในช่วงที่ปริมาณซื้อขายทั้งธีมสูง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: สัปดาห์ที่สัดส่วนน้ำหนักเพื่อนบ้านของธีมสูงสุดในรอบหลายเดือน ตามด้วยผลตอบแทนตะกร้าธีมติดลบใน 2–15 วัน ขณะที่ momentum ของราคาธีมในสัปดาห์นั้นยังเป็นบวก
  3. ในช่วงที่น้ำหนักของตัวเองสูง เหรียญที่มีข่าวของตัวเองไปต่อมากกว่าในช่วงที่น้ำหนักเพื่อนบ้านสูง
- **ทดสอบเล็กสุด:** ใช้กราฟ holder ของ idea_graph_toy.py ทำ regression 30 วันแบบ rolling ของผลตอบแทนรายวันบนสองตัวแปร คือผลตอบแทนตัวเอง lag 1 และค่าเฉลี่ยเพื่อนบ้าน ซึ่งเป็น GraphSAGE แบบเส้นตรงที่ไม่มี neural network แล้วดูว่าจุดสูงสุดของสัดส่วนตรงกับจุดสูงสุดของธีมไหม
- **ข้อมูลที่ต้องใช้:** holder snapshot (ฟรี) · ราคาและปริมาณจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - เพื่อนบ้านในกราฟผู้ถือกับสมาชิกธีมใน CoinGecko ไม่ใช่ชุดเดียวกัน ควรนิยามธีมในการทดสอบด้วยอะไร (ที่มา: ผู้ช่วย)
  - การ์ด asif1424 พบว่าการเฉลี่ยเพื่อนบ้านไม่เพิ่มพลังทำนายผลตอบแทนบนหุ้นใหญ่ ไอเดียนี้ใช้น้ำหนักเป็นตัววัดสภาพตลาด ไม่ใช่ตัวทำนายตรง ผลของการ์ดนั้นเกี่ยวกับไอเดียนี้แค่ไหน (ที่มา: การ์ด asif1424)
  - จำนวนจุดสูงสุดของธีมในข้อมูลไม่กี่ปีมีน้อย จะรู้ได้อย่างไรว่าไม่ได้เกิดโดยบังเอิญ (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-hamilton-graphsage.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-129

**กราฟนักพัฒนาร่วมบน GitHub: โปรเจกต์ใหม่ของทีมเดิมได้ embedding จากงานเก่าของทีมตั้งแต่วันแรก และเหรียญเก่าของทีมถูกขายเพื่อย้ายเงิน**

- **ที่มา:** [Inductive Representation Learning on Large Graphs (GraphSAGE)](papers/cards/2017-hamilton-graphsage.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, รวมสองงาน, สลับตลาด
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** ชุดข้อมูล Reddit ใน GraphSAGE เชื่อมสองโพสต์เมื่อมีคนเดียวกันคอมเมนต์ทั้งสอง และฝึกบน 20 วันแรกแล้วทดสอบวันที่เหลือ ใน crypto เชื่อมสองโปรเจกต์เมื่อมีนักพัฒนาคนเดียวกัน commit ทั้งสอง repo ทีมที่เคยทำโปรเจกต์หนึ่งมักพาผู้ลงทุนและชุมชนเดิมมาด้วย เมื่อทีมเปิดโปรเจกต์ใหม่ ผู้ถือเหรียญเก่าของทีมซื้อเหรียญใหม่และอาจขายเหรียญเก่าเพื่อย้ายเงิน รายย่อยที่ถือเหรียญเก่าบน CEX ไม่ได้ติดตาม GitHub จึงรู้ช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญใหม่ที่ embedding จากนักพัฒนาร่วมใกล้เหรียญที่ราคาไปได้ดี มีผลตอบแทน 15 วันแรกต่างจากเหรียญใหม่ที่ไม่มีนักพัฒนาร่วมกับใคร
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ช่วงที่โปรเจกต์ใหม่ของทีมเปิดซื้อขาย เหรียญเก่าของทีมเดียวกันมีผลตอบแทนผิดปกติติดลบแล้วกลับ คำอธิบายว่าทีมเก่งทำให้ทั้งสองเหรียญขึ้นทำนายทิศตรงข้ามสำหรับเหรียญเก่า
  3. correlation ของผลตอบแทนระหว่างเหรียญที่มีนักพัฒนาร่วมสูงกว่าคู่ที่อยู่ category เดียวกันแต่ไม่มีนักพัฒนาร่วม
- **ทดสอบเล็กสุด:** เลือก 50–100 เหรียญที่ CoinGecko ให้ลิงก์ GitHub ดึงรายชื่อ contributor ของ repo หลัก สร้างกราฟนักพัฒนาร่วม แล้วทำ event study ของเหรียญเก่าในวันที่เหรียญใหม่ของนักพัฒนาร่วมเปิดซื้อขาย
- **ข้อมูลที่ต้องใช้:** ลิงก์ GitHub จาก CoinGecko (ฟรี) · contributor จาก GitHub API (ฟรี มี rate limit) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - บัญชี bot และนักพัฒนาที่ commit ให้หลาย repo แบบดูแล library สร้างเส้นที่ไม่ได้แปลว่าเป็นทีมเดียวกัน จะกรองอย่างไร (ที่มา: ผู้ช่วย)
  - การ์ด asif1424 บันทึกว่า GitHub API ปฏิเสธการเข้าถึงจาก environment นี้ ผู้ใช้ต้องดึงข้อมูลให้ไหม (ที่มา: การ์ด asif1424 หัวข้อปีและที่เผยแพร่)
  - เหรียญใหม่มี feature อะไรตอนเปิดที่ไม่รั่วจากอนาคต นอกจากกราฟนักพัฒนา (ที่มา: การ์ด GraphSAGE เรื่อง feature ของโหนด)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-hamilton-graphsage.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-130

**attention ที่ย้ายเพื่อนบ้าน: วันที่ GAT เริ่มให้น้ำหนักกับเพื่อนบ้านกลุ่มใหม่คือวันที่ตลาดเริ่มเทรดเหรียญนั้นในธีมใหม่ ก่อน category จะถูกแก้**

- **ที่มา:** [Graph Attention Networks (GAT)](papers/cards/2018-velickovic-gat.md), I-085
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, สลับตัวจุดชนวน
- **คำถาม:** Q1, Q2, Q4
- **กลไกที่สมมติ:** GAT คำนวณน้ำหนัก α_ij ของเพื่อนบ้านใหม่ทุกครั้งจาก feature ของคู่ งานเดิมใช้ α เป็นส่วนในของโมเดล ไม่ได้ดูว่ามันเปลี่ยนอย่างไร ถ้า feature คือผลตอบแทนและปริมาณช่วงล่าสุด น้ำหนักที่ย้ายจากเพื่อนบ้านกลุ่มเดิมไปกลุ่มใหม่แปลว่าคนเริ่มซื้อขายเหรียญนี้คู่กับอีกธีม เช่น เหรียญ DeFi ที่ถูกเล่าใหม่เป็นเหรียญ AI คนกลุ่มแรกที่ย้ายคือเทรดเดอร์ที่ไล่ธีม คนที่ตามมาทีหลังคือรายย่อยที่รอให้ category บน CoinGecko หรือ exchange เปลี่ยน และตะกร้าที่ต้องถือตาม category
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่น้ำหนัก attention ไปยังธีมใหม่เพิ่มขึ้นมากในหนึ่งถึงสองสัปดาห์ มีผลตอบแทน 2–15 วันถัดไปตามทิศของธีมใหม่มากกว่าธีมเดิม
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: การย้ายน้ำหนักเกิดก่อนการเพิ่มเหรียญเข้า category ใหม่บน CoinGecko และวันที่ถูกเพิ่มมีแรงซื้อรอบที่สอง ถ้าการย้ายเป็นแค่ noise ไม่ควรสัมพันธ์กับการเพิ่ม category ในอนาคต
  3. การย้ายน้ำหนักในเหรียญที่ไม่มีข่าวเปลี่ยนผลิตภัณฑ์กลับคืนเร็วกว่าการย้ายที่มีข่าว
- **ทดสอบเล็กสุด:** ยังไม่ต้องฝึก GAT เต็ม ใช้ attention แบบง่ายคือ softmax ของ correlation 10 วันระหว่างเหรียญกับเพื่อนบ้านแต่ละตัวบนกราฟ holder รวมน้ำหนักต่อธีม แล้วเทียบการเปลี่ยนกับประวัติการเพิ่ม category ของ CoinGecko ที่เก็บได้
- **ข้อมูลที่ต้องใช้:** category ของ CoinGecko (ฟรี แต่ประวัติการเพิ่มต้องเก็บ snapshot เองหรือหาจาก archive) · ราคาและปริมาณจาก CoinGecko (ฟรี) · holder snapshot (ฟรี)
- **คำถามตอนทดสอบ:**
  - ประวัติการเพิ่ม category ย้อนหลังหาได้จากไหน ถ้าหาไม่ได้ต้องเริ่มเก็บจากวันนี้ไหม (ที่มา: ขั้น 3 ของ idea-lab หัวข้องานหาข้อมูล)
  - Veličković และคณะใช้ Const-GAT ที่ให้น้ำหนักเท่ากันเป็นตัวเทียบ การย้ายน้ำหนักที่วัดได้มากกว่าการย้ายที่เกิดจากความแปรปรวนของ correlation 10 วันไหม (ที่มา: การ์ด GAT หน้า 7)
  - I-085 ดูการถูกเพิ่มเข้า category จากเอกสารที่เขียนใหม่ ไอเดียนี้ดูจากราคาก่อนหน้า สองสัญญาณเกิดก่อนหลังกันอย่างไร (ที่มา: I-085)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-velickovic-gat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-131

**เทรดเฉพาะวันที่ GAT กับ Const-GAT เห็นไม่ตรงกัน: เพื่อนบ้านที่กำลังมี flow บอกทิศได้ดีกว่าค่าเฉลี่ยของเพื่อนทุกตัว**

- **ที่มา:** [Graph Attention Networks (GAT)](papers/cards/2018-velickovic-gat.md)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** Const-GAT ให้น้ำหนักเพื่อนบ้านเท่ากัน ส่วน GAT ให้น้ำหนักตามสภาพของคู่ในตอนนั้น สองแบบให้คำตอบเหมือนกันเมื่อเพื่อนบ้านทุกตัวขยับคล้ายกัน และต่างกันเมื่อเพื่อนบ้านบางตัวกำลังมีเหตุเฉพาะ เช่น ถูกเทขายจาก liquidation หรือถูกซื้อจาก listing ใหม่ ในวันแบบนี้ ผู้ถือร่วมถูกบังคับหรือถูกดึงให้ย้ายเงิน ผลต่อเหรียญเป้าหมายมาจากเพื่อนบ้านตัวนั้นตัวเดียว ค่าเฉลี่ยแบบเท่ากันเจือจางสัญญาณนี้ทิ้ง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ค่าเพื่อนบ้านถ่วง attention กับค่าเพื่อนบ้านถ่วงเท่ากันต่างเครื่องหมาย ผลตอบแทน 2–15 วันถัดไปตามทิศของค่าแบบ attention บ่อยกว่าครึ่ง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: วันที่สองค่าไม่ตรงกันกระจุกอยู่รอบวันที่เพื่อนบ้านมีเหตุบังคับซื้อขาย ถ้าความต่างเป็นแค่ความคลาดเคลื่อนของการประมาณ ไม่ควรกระจุกรอบเหตุเหล่านี้
  3. ในวันที่สองค่าตรงกัน สัญญาณเพื่อนบ้านไม่ช่วยทำนายเกินผลตอบแทนของเหรียญเอง
- **ทดสอบเล็กสุด:** บนกราฟ holder ของ 24 เหรียญ ใช้ attention แบบง่ายคือ softmax ของขนาดผลตอบแทนผิดปกติของเพื่อนบ้านวันนั้น เทียบกับค่าเฉลี่ยเท่ากัน นับวันที่ต่างเครื่องหมาย แล้วดูผลตอบแทนถัดไปและวันเหตุการณ์ของเพื่อนบ้าน
- **ข้อมูลที่ต้องใช้:** holder snapshot (ฟรี) · ราคาจาก CoinGecko (ฟรี) · liquidation และประกาศ listing จาก public API และหน้าประกาศของ exchange (ฟรีบางส่วน)
- **คำถามตอนทดสอบ:**
  - attention แบบง่ายที่ใช้ขนาดผลตอบแทนผิดปกติต่างจาก attention ที่เรียนรู้ตรงไหน ถ้าผลออกด้วยแบบง่าย ต้องฝึก GAT ไหม (ที่มา: ผู้ช่วย)
  - การ์ด HATS รายงานว่าความสัมพันธ์บางชนิดทำให้ผลแย่ลง เมื่อแยกตามชนิดเส้น วันที่สองค่าไม่ตรงกันจะเหลือพอไหม (ที่มา: การ์ด HATS Section 5.2)
  - วันที่สองค่าต่างเครื่องหมายมีกี่วันต่อปี พอให้ทดสอบไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-velickovic-gat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-132

**กราฟมีทิศของบริษัทโฮลดิ้งไทย: ราคาบริษัทลูกที่จดทะเบียนขยับก่อน บริษัทแม่ปรับตามช้าเพราะรายย่อยไม่ได้คิดมูลค่าแบบมองทะลุ**

- **ที่มา:** [Graph Attention Networks (GAT)](papers/cards/2018-velickovic-gat.md)
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** GAT รองรับกราฟมีทิศ แค่ไม่คำนวณ α_ij เมื่อไม่มีเส้นจาก j ไป i ใน SET มีบริษัทแม่ที่ถือหุ้นบริษัทลูกที่จดทะเบียนอยู่หลายคู่ มูลค่าส่วนหนึ่งของแม่คือมูลค่าตลาดของหุ้นลูกที่ถือ เมื่อราคาหุ้นลูกขยับแรง มูลค่าแบบมองทะลุของแม่เปลี่ยนทันที แต่ผู้ซื้อขายหุ้นแม่ส่วนใหญ่เป็นรายย่อยที่ดูกราฟของหุ้นแม่เอง จึงปรับช้า คนที่ปิดช่องว่างคือนักลงทุนที่คำนวณ NAV ซึ่งมีน้อยในหุ้นขนาดกลางและเล็กของไทย เส้นจึงควรมีทิศจากลูกไปแม่ ไม่ใช่สมมาตร
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนผิดปกติของหุ้นลูกวันนี้ คูณสัดส่วนมูลค่าหุ้นลูกที่แม่ถือต่อ market cap ของแม่ ทำนายผลตอบแทนของหุ้นแม่ใน 2–10 วันถัดไป
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ทิศกลับที่แม่นำลูกอ่อนกว่ามาก และผลแรงขึ้นตามสัดส่วนมูลค่าที่ถือ ถ้าเป็นแค่ปัจจัยร่วมของกลุ่มธุรกิจ สองทิศควรใกล้กันและไม่ขึ้นกับสัดส่วนการถือ
  3. ผลอ่อนลงในหุ้นแม่ที่สัดส่วน NVDR หรือนักลงทุนต่างชาติสูง
- **ทดสอบเล็กสุด:** รวบรวมคู่แม่ลูกที่จดทะเบียนทั้งคู่ใน SET 20–40 คู่จากรายชื่อผู้ถือหุ้นใหญ่ คำนวณ cross-correlation ของผลตอบแทนผิดปกติรายวันทั้งสองทิศที่ lag 1–10 แยกตามสัดส่วนมูลค่าที่ถือ
- **ข้อมูลที่ต้องใช้:** ผู้ถือหุ้นใหญ่จาก 56-1 One Report หรือหน้าข้อมูลบริษัทของ SET (ฟรี) · ราคาจาก Yahoo Finance หรือ SET (ฟรี) · NVDR รายหุ้นจาก SET (ฟรี)
- **คำถามตอนทดสอบ:**
  - ส่วนลดของบริษัทโฮลดิ้งไม่คงที่ จะแยกการปรับช้าออกจากการเปลี่ยนของส่วนลดอย่างไร (ที่มา: ผู้ช่วย)
  - หุ้นแม่บางตัวสภาพคล่องต่ำ spread และค่าธรรมเนียมของโบรกเกอร์ไทยกินกำไรต่อไม้ 2–10 วันแค่ไหน (ที่มา: Q3 และบัญชีหน้างานข้อ 3)
  - ถ้าเทรดได้แค่ฝั่งซื้อเพราะข้อจำกัดการ short ใน SET ผลฝั่งเดียวยังเหลือไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-velickovic-gat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-133

**ข้อความที่ขึ้นกับชนิดเส้นแบบ MPNN: wallet ร่วมที่เป็นคนจริงส่งสัญญาณนำ ส่วน wallet ร่วมที่เป็น contract หรือ exchange ไม่ส่ง**

- **ที่มา:** [Neural Message Passing for Quantum Chemistry (MPNN)](papers/cards/2017-gilmer-mpnn.md), tools/idea_graph_toy.py
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** MPNN ให้ข้อความจากเพื่อนบ้านขึ้นกับ vector ของเส้น เช่น ชนิดพันธะและระยะห่าง แทนน้ำหนักตัวเลขเดียว กราฟผู้ถือที่นับ wallet ร่วมรวมกันผสมคนสามแบบ คือ wallet ของคนจริง (EOA) ที่ตัดสินใจเอง contract เช่น pool ของ DEX หรือ vault ที่ถือตามกติกา และ hot wallet ของ exchange ที่ถือแทนลูกค้า มีแค่แบบแรกที่ย้ายเงินระหว่างสองเหรียญตามข่าว ถ้าแยกเส้นเป็น vector ของสัดส่วน EOA ขนาดการถือ และอายุของการถือร่วม ข้อความจากเพื่อนบ้านที่ผูกด้วย EOA ควรนำราคา ส่วนเส้นจาก contract ควรสะท้อนกติกาของ pool มากกว่าการตัดสินใจของคน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. lead-lag ของคู่ที่เชื่อมด้วย EOA เป็นส่วนใหญ่แรงกว่าคู่ที่จำนวน wallet ร่วมเท่ากันแต่เป็น contract หรือ exchange เป็นส่วนใหญ่
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: การนับ wallet ร่วมรวมทุกแบบให้ผลอ่อนกว่าการนับเฉพาะ EOA ถ้าเส้นทุกแบบมีข้อมูลเท่ากัน การรวมควรให้ผลแรงขึ้นเพราะตัวอย่างมากขึ้น
  3. คู่ที่เชื่อมด้วย LP pool เดียวกันขยับพร้อมกันในวันเดียว ไม่ใช่แบบนำและตาม
- **ทดสอบเล็กสุด:** ใช้ป้ายประเภท address จาก Etherscan แยกน้ำหนัก PPMI ในกราฟของ idea_graph_toy.py เป็นสามกราฟตามชนิด wallet ร่วม แล้วเทียบ lead-lag รายวันของคู่ในแต่ละกราฟ
- **ข้อมูลที่ต้องใช้:** holder snapshot และป้าย address จาก Etherscan (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - smart contract wallet เช่น multisig เป็นคนจริงแต่ดูเหมือน contract จะจัดกลุ่มอย่างไร (ที่มา: ผู้ช่วย)
  - Gilmer และคณะใช้ edge network ที่แปลงเส้นเป็นเมทริกซ์ d×d ซึ่งมีพารามิเตอร์มาก บนกราฟ 24 เหรียญ การแยกสามกราฟด้วยมือให้คำตอบเดียวกันไหม (ที่มา: การ์ด MPNN หน้า 5)
  - คู่ที่เชื่อมด้วย EOA อาจเป็นเหรียญเล็กที่สภาพคล่องต่ำ lead-lag มาจากราคาที่ซื้อขายไม่ต่อเนื่องได้ไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-gilmer-mpnn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-134

**master node เป็นพื้นที่ร่วมของตลาด: แยกส่วนที่เหรียญขยับเพราะเงินเข้าออกทั้งตลาดผ่าน ETF และ stablecoin ออกจากส่วนที่มาจากเพื่อนบ้าน แล้วเทรดเฉพาะส่วนหลัง**

- **ที่มา:** [Neural Message Passing for Quantum Chemistry (MPNN)](papers/cards/2017-gilmer-mpnn.md), [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q2, Q3, Q4
- **กลไกที่สมมติ:** MPNN เพิ่ม master node ที่เชื่อมทุกโหนดเป็นพื้นที่ร่วมที่ทุกโหนดอ่านและเขียน ในตลาด crypto master node คือเงินที่เข้าออกทั้งตลาด เช่น การสร้างและไถ่ถอนหน่วยของ spot ETF ของ BTC และ ETH และการ mint หรือ burn stablecoin ผู้สร้างหรือไถ่ถอนหน่วย ETF ถูกบังคับซื้อขายตามเงินของผู้ลงทุนโดยไม่สนราคา แรงนี้ไหลไปที่เหรียญใหญ่ก่อนแล้วกระจายไปเหรียญเล็กผ่านผู้ถือ ส่วนที่เหรียญเล็กขยับเพราะ master node คือ flow ที่กลับได้ ส่วนที่ขยับเพราะเพื่อนบ้านตรงคือความสัมพันธ์เฉพาะ การ์ด asif1424 สรุปว่ากราฟไม่ได้เพิ่มข้อมูลเกิน feature ของตัวเอง การแยกส่วนนี้ถามว่ากราฟมีอะไรเหลือหลังเอาเงินทั้งตลาดออก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ flow ของ spot ETF สูงผิดปกติ เหรียญเล็กที่ beta ต่อ master node สูงขยับเกินแล้วกลับใน 2–15 วัน มากกว่าวันที่ flow ปกติ
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: หลังหักส่วนของ master node ค่าเฉลี่ยเพื่อนบ้านบนกราฟผู้ถือทำนายผลตอบแทนถัดไปได้มากกว่าตอนยังไม่หัก ถ้ากราฟไม่มีข้อมูลเพิ่มตามข้อสรุปของการ์ด asif1424 การหักไม่ควรเพิ่มพลังของส่วนกราฟ
  3. การ mint stablecoin ก้อนใหญ่นำผลตอบแทนของเหรียญเล็กที่มีผู้ถือร่วมกับ wallet ที่รับ mint มากกว่าเหรียญเล็กอื่น
- **ทดสอบเล็กสุด:** ใช้ flow รายวันของ spot ETF เป็นตัวแปร master node แล้ว regression ผลตอบแทนเหรียญเล็กบน flow และค่าเฉลี่ยเพื่อนบ้าน แยกวัน flow สูงกับต่ำ และดูผลตอบแทน 2–15 วันหลังวัน flow สูง
- **ข้อมูลที่ต้องใช้:** flow ของ spot ETF จากเอกสารของผู้ออก ETF หรือเว็บสรุปรายวัน (ฟรี) · supply ของ stablecoin จาก DefiLlama (ฟรี) · ราคาจาก CoinGecko (ฟรี) · holder snapshot (ฟรี)
- **คำถามตอนทดสอบ:**
  - flow ของ ETF ประกาศหลังตลาดสหรัฐฯ ปิด ข้อมูลนี้รู้ ณ เวลาไหนเมื่อเทียบกับราคาที่ใช้เข้าเทรด (ที่มา: บัญชีหน้างานข้อ 1 และ 2)
  - flow ของ ETF อาจตามราคามากกว่านำราคา จะแยกทิศอย่างไร (ที่มา: Q2)
  - master node ใน MPNN เป็นตัวที่เรียนรู้ ถ้าปล่อยให้เรียนรู้เองจะได้ตัวที่ใกล้ flow ของ ETF ไหม (ที่มา: การ์ด MPNN หัวข้อ 5.2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-gilmer-mpnn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-135

**บทเรียนเรื่อง feature ที่อาจมาจากกระบวนการเดียวกับเป้าใน MPNN: ตรวจว่าผลของกราฟผู้ถือมาจาก snapshot ที่เก็บหลังราคาขยับแค่ไหน และใช้เส้นที่เกิดหลังราคาขยับเป็นสัญญาณกลับตัว**

- **ที่มา:** [Neural Message Passing for Quantum Chemistry (MPNN)](papers/cards/2017-gilmer-mpnn.md), tools/idea_graph_toy.py
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อขัดแย้งเป็นการทดสอบ, ข้อมูลเดิม กลไกใหม่
- **คำถาม:** Q3, Q4
- **กลไกที่สมมติ:** MPNN ทายสมบัติจากกราฟโมเลกุลได้เร็วกว่า DFT แต่ input เช่น ตำแหน่งอะตอมและระยะห่างของพันธะ อาจมาจากการคำนวณชุดเดียวกับที่สร้างเป้า ถ้าเป็นเช่นนั้น input มีคำตอบบางส่วนติดมา ในการเงินปัญหาแบบเดียวกันเกิดเมื่อสร้างกราฟผู้ถือจาก snapshot ปัจจุบันแล้วใช้ทดสอบย้อนหลัง wallet ที่ซื้อหลังราคาขึ้นทำให้เหรียญที่ขึ้นด้วยกันดูเชื่อมกัน ผู้ถือกลุ่มนี้คือคนที่ไล่ราคา ไม่ใช่คนที่ทำให้ราคาขยับ ไอเดียจึงมีสองส่วน คือวัดขนาดการรั่ว และใช้เส้นที่เกิดหลังราคาขยับเป็นตัวบอกว่าใครไล่ราคา เพราะคนไล่ราคาพร้อมขายเมื่อราคาหยุด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. พลังทำนายของกราฟผู้ถือจาก snapshot ปัจจุบันสูงกว่ากราฟที่สร้าง ณ วันก่อนช่วงทดสอบ และส่วนต่างนี้คือขนาดของการรั่ว
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เส้นที่เกิดหลังสองเหรียญขึ้นพร้อมกันทำนายการกลับตัวของคู่นั้นใน 2–15 วัน ส่วนเส้นที่มีอยู่ก่อนราคาขยับไม่ทำนายการกลับตัว
  3. ผลของ idea_graph_toy.py ที่ดูว่าเพื่อนบ้านอยู่กลุ่มเดียวกันเปลี่ยนไปเมื่อสร้างกราฟจาก snapshot ย้อนหลังหกเดือน
- **ทดสอบเล็กสุด:** สร้างกราฟผู้ถือของ 24 เหรียญสองชุด ชุดหนึ่งจาก snapshot ปัจจุบัน อีกชุดจาก transfer log ที่ตัดก่อนหกเดือน คำนวณสัญญาณเพื่อนบ้านเดียวกันในหกเดือนนั้นจากทั้งสองกราฟ เทียบ IC แล้วแยกเส้นที่เกิดใหม่ในหกเดือนออกมาทดสอบการกลับตัว
- **ข้อมูลที่ต้องใช้:** transfer log และ holder snapshot จาก Etherscan (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การ์ด MPNN ไม่ได้บอกว่าถ้าใช้ตำแหน่งอะตอมที่ไม่ได้มาจาก DFT ผลจะเหลือเท่าไร บทเรียนนี้ใช้กับการเงินได้ตรงแค่ไหน (ที่มา: ผู้ช่วย จากการ์ด MPNN หัวข้อ 3)
  - การสร้าง snapshot ย้อนหลังจาก transfer log ต้องรวมยอดทุก wallet และใช้ API มาก ทำได้ใน environment นี้ไหม (ที่มา: ขั้น 3 ของ idea-lab)
  - การ์ด asif1424 ตรวจการรั่วด้วยการเปลี่ยนราคาในอนาคตแล้วดูว่า feature และกราฟในอดีตไม่เปลี่ยน วิธีเดียวกันใช้กับกราฟผู้ถือได้ไหม (ที่มา: การ์ด asif1424 หัวข้อ sanity checks)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2017-gilmer-mpnn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-136

**Input-output ของ crypto: L2 จ่ายค่าข้อมูลให้ Ethereum และ protocol จ่ายค่าบริการให้ oracle ผลตอบแทนของลูกค้านำซัพพลายเออร์ข้าม ecosystem ที่นักลงทุนแยกกันดู**

- **ที่มา:** [Market Segmentation and Cross-predictability of Returns](papers/cards/2010-menzly-cross-predictability.md)
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Menzly และ Ozbas ถ่วงผลตอบแทนเดือนก่อนของอุตสาหกรรมซัพพลายเออร์และลูกค้าด้วยตาราง input-output ของ BEA กลไกคือนักลงทุนแต่ละกลุ่มเชี่ยวชาญเฉพาะตลาด ข่าวจึงกระจายข้ามตลาดช้า crypto มีการไหลของค่าธรรมเนียมระหว่าง protocol ที่วัดได้ เช่น L2 จ่ายค่า blob ให้ Ethereum และ protocol จ่ายค่าบริการให้ oracle ผู้ลงทุนในแต่ละ ecosystem มักดูเฉพาะ ecosystem ของตัวเอง คนที่ถือเหรียญซัพพลายเออร์ไม่ได้ติดตามกิจกรรมของลูกค้าทุกราย ข่าวดีของลูกค้าจึงไปถึงราคาซัพพลายเออร์ช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนสัปดาห์ก่อนของตะกร้าลูกค้าที่ถ่วงด้วยสัดส่วนค่าธรรมเนียมที่จ่าย ทำนายผลตอบแทน 2–15 วันของเหรียญซัพพลายเออร์ หลังคุมผลตอบแทนของตัวเองและของ BTC
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ผลอ่อนลงเมื่อเหรียญซัพพลายเออร์มีผู้ถือที่ถือเหรียญลูกค้าด้วยมาก ซึ่งเป็นการทดสอบแบบ Menzly และ Ozbas ที่แบ่งตามจำนวนนักลงทุนที่รู้ข้อมูล ถ้าเป็นปัจจัยร่วมของทั้งตลาด การถือร่วมไม่ควรทำให้ผลอ่อนลง
  3. น้ำหนักจากค่าธรรมเนียมจริงทำนายได้มากกว่าน้ำหนักเท่ากันของลูกค้าทุกราย
- **ทดสอบเล็กสุด:** เลือกซัพพลายเออร์สองถึงสามราย เช่น Ethereum กับ L2 ที่มีเหรียญ หรือ oracle หลักกับ protocol ที่ใช้ ดึงค่าธรรมเนียมรายสัปดาห์จาก DefiLlama สร้างน้ำหนัก แล้วทำ regression แบบ Fama-MacBeth อย่างง่ายรายสัปดาห์
- **ข้อมูลที่ต้องใช้:** ค่าธรรมเนียมและรายได้ของ protocol จาก DefiLlama (ฟรี) · ราคาจาก CoinGecko (ฟรี) · holder snapshot สำหรับวัดการถือร่วมจาก Etherscan (ฟรี)
- **คำถามตอนทดสอบ:**
  - คู่ซัพพลายเออร์กับลูกค้าที่มีเหรียญทั้งสองฝั่งมีน้อย ผลจากไม่กี่คู่แยกจาก beta ต่อ ETH ได้ไหม (ที่มา: ผู้ช่วย)
  - Menzly และ Ozbas ใช้ข้อมูลรายเดือน เมื่อย่อเป็นรายสัปดาห์ในตลาดที่เร็วกว่า ช่วงล่าช้ายังเหลือไหม หรือหมดในวันเดียว (ที่มา: การ์ด Menzly และ I-028)
  - ค่า blob ของ L2 เปลี่ยนตามการอัปเกรดของ Ethereum น้ำหนักควรสร้างใหม่ทุกครั้งที่กติกาเปลี่ยนไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-menzly-cross-predictability.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-137

**ตาราง input-output ของไทยกับหุ้น SET: ผลตอบแทนของหมวดลูกค้าและซัพพลายเออร์นำหุ้นไทยขนาดเล็กที่ไม่มีนักวิเคราะห์ดู**

- **ที่มา:** [Market Segmentation and Cross-predictability of Returns](papers/cards/2010-menzly-cross-predictability.md), I-009
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** กลไกของ Menzly และ Ozbas คือข่าวไหลช้าเพราะนักลงทุนแยกกันเชี่ยวชาญ และผลลดลงเมื่อมีนักวิเคราะห์หรือสถาบันมากขึ้น ตลาดไทยมีหุ้นขนาดกลางและเล็กจำนวนมากที่ไม่มีนักวิเคราะห์ ผู้ซื้อขายหลักคือรายย่อยที่ดูทีละตัว ถ้าใช้ตาราง input-output ของไทยสร้าง r_supplier และ r_customer ของแต่ละหมวด หุ้นที่ไม่มีคนดูจะตามข่าวของหมวดต้นน้ำหรือปลายน้ำช้าที่สุด คนที่ปิดช่องว่างคือกองทุนในประเทศ ซึ่งซื้อขายหุ้นกลุ่มนี้น้อยจึงปิดช้า ไอเดียนี้ย่อกรอบเวลาจากรายเดือนเป็นสองสัปดาห์
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. r_composite ของหมวดที่เกี่ยวข้องในสองสัปดาห์ก่อนทำนายผลตอบแทนสองสัปดาห์ถัดไปของหุ้น SET หลังคุม reversal และ momentum และผลตอบแทนหมวดตัวเอง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: สัมประสิทธิ์ลดลงตามจำนวนนักวิเคราะห์และสัดส่วนนักลงทุนต่างชาติผ่าน NVDR ถ้าเป็นความเสี่ยงร่วมของห่วงโซ่อุปทาน ไม่ควรขึ้นกับจำนวนคนดู
  3. ผลในหุ้น mai และหุ้นนอก SET100 แรงกว่าใน SET50
- **ทดสอบเล็กสุด:** ใช้ตาราง input-output ของไทยฉบับล่าสุดที่เผยแพร่ จับคู่หมวดของ SET กับหมวดในตาราง สร้าง r_supplier และ r_customer รายสัปดาห์จากพอร์ตหุ้นในหมวด แล้วแบ่งหุ้นเป็นสามกลุ่มตามจำนวนนักวิเคราะห์
- **ข้อมูลที่ต้องใช้:** ตาราง input-output ของไทยจากหน่วยงานบัญชีประชาชาติ (ฟรี ถ้าเผยแพร่) · ราคาหุ้น SET จาก Yahoo Finance (ฟรี) · NVDR รายหุ้นจาก SET (ฟรี) · จำนวนนักวิเคราะห์จากบทวิเคราะห์ของโบรกเกอร์ (เก็บด้วยมือ)
- **คำถามตอนทดสอบ:**
  - ตาราง input-output ของไทยออกห่างกันหลายปี และหมวดไม่ตรงกับหมวดของ SET การจับคู่ด้วยมือทำให้เกิดการเลือกตามผลไหม (ที่มา: ผู้ช่วย)
  - การ์ด Menzly ยังไม่ได้ตรวจว่าใช้ survey ที่เผยแพร่แล้ว ณ เดือนนั้นหรือไม่ การทดสอบนี้จะใช้ตารางตามวันเผยแพร่จริงได้ไหม (ที่มา: การ์ด Menzly หัวข้อการประทับเวลาของกราฟ)
  - I-009 ใช้ลูกค้าในสหรัฐฯ นำซัพพลายเออร์ใน SET ไอเดียนี้ใช้ห่วงโซ่ในไทย สองสัญญาณซ้อนกันแค่ไหน (ที่มา: I-009)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-menzly-cross-predictability.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-138

**Cross-industry momentum ผ่าน industry ETF ของสหรัฐฯ แบบถือรายสัปดาห์ และกลับทิศเมื่อการขยับของ ETF ลูกค้ามาจากการสร้างหรือไถ่ถอนหน่วย**

- **ที่มา:** [Market Segmentation and Cross-predictability of Returns](papers/cards/2010-menzly-cross-predictability.md)
- **ตัวช่วยคิดที่ใช้:** สลับเครื่องมือ, เปลี่ยนกรอบเวลา, กลับทิศ
- **คำถาม:** Q1, Q2, Q3
- **กลไกที่สมมติ:** Menzly และ Ozbas เทรดพอร์ตอุตสาหกรรมรายเดือน รายย่อยถือพอร์ตอุตสาหกรรมได้ง่ายที่สุดผ่าน sector ETF และ industry ETF ของสหรัฐฯ ที่ค่าธรรมเนียมต่ำ ถ้าข่าวไหลข้ามอุตสาหกรรมช้าเพราะคนแยกกันดู ETF ของอุตสาหกรรมแคบที่มีผู้ถือเฉพาะกลุ่มควรตาม ETF ของอุตสาหกรรมลูกค้าช้ากว่า ETF กว้าง แต่ถ้าวันที่ ETF ของลูกค้าขยับเป็นวันที่ผู้ร่วมค้าสร้างหรือไถ่ถอนหน่วยก้อนใหญ่ตามเงินของผู้ลงทุน การขยับนั้นมาจาก flow ไม่ใช่ข่าว ซัพพลายเออร์ไม่ควรตาม และตัว ETF ลูกค้าเองควรกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนสัปดาห์ก่อนของ ETF อุตสาหกรรมลูกค้าและซัพพลายเออร์ที่ถ่วงด้วย BEA ทำนายผลตอบแทนสัปดาห์ถัดไปของ ETF อุตสาหกรรมแคบ
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เมื่อการขยับของ ETF ลูกค้ามาพร้อมการเปลี่ยนจำนวนหน่วยที่ผิดปกติ สัญญาณข้ามอุตสาหกรรมหายไปหรือกลับทิศ ถ้าเป็นแค่ momentum ของราคา ผลไม่ควรขึ้นกับว่าการขยับมาจาก flow หรือไม่
  3. ผลใน ETF ที่ AUM เล็กแรงกว่าใน ETF ที่ AUM ใหญ่
- **ทดสอบเล็กสุด:** เลือก ETF อุตสาหกรรม 20–30 ตัวที่จับคู่กับหมวด BEA ได้ สร้างน้ำหนักจาก Use Table ทำ regression รายสัปดาห์ แล้วแยกสัปดาห์ตามการเปลี่ยนของ shares outstanding ของ ETF ลูกค้า
- **ข้อมูลที่ต้องใช้:** ตาราง input-output ของ BEA (ฟรี) · ราคา ETF จาก Yahoo Finance (ฟรี) · shares outstanding รายวันจากเว็บผู้ออก ETF (ฟรี แต่บางรายไม่มีย้อนหลัง)
- **คำถามตอนทดสอบ:**
  - ETF อุตสาหกรรมหลายตัวเพิ่งออกหลังปี 2006 ช่วงข้อมูลพอไหม (ที่มา: ผู้ช่วย)
  - ETF หลายตัวถือหุ้นใหญ่ตัวเดียวกัน ความสัมพันธ์ที่เห็นมาจาก input-output หรือจากหุ้นที่ซ้อนกันในสอง ETF (ที่มา: ผู้ช่วย)
  - ค่าธรรมเนียมของโบรกเกอร์ต่างประเทศที่ผู้ใช้ใช้และภาษีเงินปันผลของ ETF สหรัฐฯ กินผลรายสัปดาห์แค่ไหน (ที่มา: Q3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-menzly-cross-predictability.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-139

**วันที่ exchange ใหญ่เปิด perp ของเหรียญคือวันที่นักลงทุนที่รู้ข้อมูลเข้า: การทำนายข้ามเหรียญควรหายไปหลังวันนั้น**

- **ที่มา:** [Market Segmentation and Cross-predictability of Returns](papers/cards/2010-menzly-cross-predictability.md)
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ข้อมูลเดิม กลไกใหม่, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** หลักฐานที่ Menzly และ Ozbas ใช้ยืนยันกลไกคือ การทำนายข้ามกันลดลงเมื่อมีนักลงทุนที่รู้ข้อมูลมาก ในหุ้นวัดด้วยจำนวนนักวิเคราะห์ ใน crypto มีเหตุการณ์ที่เปลี่ยนจำนวนคนแบบนี้ในวันเดียว คือการเปิด perpetual futures ของเหรียญบน exchange ใหญ่ หลังวันนั้น basis trader และ market maker ที่ดูหลายเหรียญพร้อมกันเข้ามา และ short ได้สะดวก ข่าวจากเหรียญที่เกี่ยวข้องควรเข้าราคาเร็วขึ้น เพราะคนที่ปิดช่องว่างมีเครื่องมือแล้ว
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัมประสิทธิ์ของผลตอบแทนเพื่อนบ้านบนกราฟผู้ถือหรือ category ที่ทำนายผลตอบแทน 2–15 วันของเหรียญ ลดลงหลังวันที่เหรียญมี perp บน exchange ใหญ่
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: การลดลงเกิดเฉพาะเหรียญที่ได้ perp ส่วนเหรียญคู่เทียบที่ market cap และ category ใกล้กันแต่ยังไม่มี perp ในช่วงเดียวกันไม่ลด ถ้าเป็นเพราะตลาดทั้งหมดมีประสิทธิภาพขึ้นตามเวลา สองกลุ่มควรลดพร้อมกัน
  3. ก่อนวันเปิด perp ความล่าช้ายาวกว่าในเหรียญที่ผู้ถือส่วนใหญ่ไม่ถือเหรียญเพื่อนบ้าน
- **ทดสอบเล็กสุด:** รวบรวมวันเปิด perp ของ exchange ใหญ่หนึ่งแห่ง 30–60 เหรียญ คำนวณ cross-correlation ระหว่างเหรียญกับค่าเฉลี่ยเพื่อนบ้านใน 90 วันก่อนและหลัง เทียบกับคู่เทียบที่ยังไม่มี perp
- **ข้อมูลที่ต้องใช้:** วันเปิด perp จากประกาศของ exchange (ฟรี) · ราคาจาก CoinGecko (ฟรี) · category และ holder snapshot (ฟรี)
- **คำถามตอนทดสอบ:**
  - exchange มักเปิด perp หลังเหรียญขึ้นแรงหรือได้รับความสนใจมาก การเปลี่ยนก่อนหลังอาจมาจากช่วงที่เลือก จะเลือกคู่เทียบอย่างไร (ที่มา: ผู้ช่วย)
  - เพื่อนบ้านควรนิยามด้วยกราฟผู้ถือหรือ category และผลต่างกันไหม (ที่มา: การ์ด HATS เรื่องชนิดความสัมพันธ์)
  - Menzly และ Ozbas ใช้สัดส่วนการถือของสถาบันเป็นอีกตัววัด crypto มีตัววัดใกล้เคียงไหม เช่น สัดส่วนที่อยู่ใน wallet ของกองทุนที่ติดป้าย (ที่มา: การ์ด Menzly Table IA.II)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2010-menzly-cross-predictability.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-140

**กราฟพอร์ต VC ของ crypto: เหรียญที่มี lead investor เดียวกันถูกขายพร้อมกันเมื่อกองทุนต้องการเงิน และวันปลดล็อกของเหรียญหนึ่งลากพี่น้องในพอร์ตแล้วกลับ**

- **ที่มา:** [Incorporating Corporation Relationship via Graph Convolutional Neural Networks for Stock Price Prediction](papers/cards/2018-chen-corporation-gcn.md), I-078
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตลาด
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Chen และคณะสร้างกราฟบริษัทจาก investment facts ในตลาดจีน ใน crypto ข้อมูลที่ใกล้ที่สุดคือรอบระดมทุนที่บอกว่า VC ไหนลงทุนในโปรเจกต์ไหน VC ถือเหรียญหลายตัวที่ปลดล็อกตามตาราง เมื่อกองทุนต้องคืนเงินผู้ลงทุน ใกล้วันครบอายุกองทุน หรือขาดทุนจากตัวอื่น กองทุนขายเหรียญที่ปลดล็อกแล้วหลายตัวพร้อมกันโดยไม่สนราคา เหรียญในพอร์ตเดียวกันจึงถูกกดพร้อมกันโดยไม่มีข่าวของตัวเอง รายย่อยเห็นแค่ราคาลง ส่วนคนที่ปิดช่องว่างคือคนที่รู้ว่าแรงขายมาจากกองทุนเดียวและจะหมด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. correlation ของผลตอบแทนผิดปกติระหว่างเหรียญที่มี lead investor เดียวกันสูงกว่าคู่ที่ category และ market cap ใกล้กันแต่ไม่มี VC ร่วม โดยเฉพาะในวันที่ราคาลง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ในวันปลดล็อกใหญ่ของเหรียญหนึ่ง เหรียญอื่นในพอร์ตของ VC เดียวกันมีผลตอบแทนผิดปกติติดลบแล้วกลับใน 2–15 วัน ส่วนเหรียญ category เดียวกันที่ไม่มี VC ร่วมไม่เห็นรูปแบบนี้
  3. การกดราคาพร้อมกันแรงขึ้นเมื่อ wallet ที่ติดป้ายของ VC โอนหลายเหรียญเข้า exchange ในสัปดาห์เดียวกัน
- **ทดสอบเล็กสุด:** ดึงรอบระดมทุนที่มีชื่อ lead investor จาก DefiLlama สร้างกราฟเหรียญที่มี VC ร่วม เลือก VC ที่มีเหรียญซื้อขายแล้วตั้งแต่ห้าตัว เทียบ correlation ในวันลงกับคู่เทียบ และทำ event study รอบวันปลดล็อก
- **ข้อมูลที่ต้องใช้:** รอบระดมทุนจาก DefiLlama (ฟรี) · ปฏิทินปลดล็อกจากเอกสารโปรเจกต์ (ฟรี เก็บด้วยมือ) · wallet ติดป้ายจาก Etherscan (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การ์ด Chen ยังไม่ได้ตรวจว่ากราฟการลงทุนเป็นการถือตรงหรือการลงทุนในบริษัทย่อย ใน crypto การลงทุนในบริษัทผู้พัฒนาไม่ได้แปลว่าได้เหรียญเสมอ จะแยกอย่างไร (ที่มา: การ์ด Chen หัวข้อทำที่ไหน)
  - VC ใหญ่ลงทุนหลายร้อยโปรเจกต์ เส้นจาก VC ใหญ่ควรถูกลดน้ำหนักตาม degree แบบ GCN ไหม (ที่มา: การ์ด GCN)
  - DefiLlama ครอบคลุมรอบระดมทุนแค่ไหน ข้อมูลที่ขาดทำให้คู่ที่เชื่อมกันจริงถูกนับเป็นคู่เทียบได้ไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-chen-corporation-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-141

**เฉลี่ยเพื่อนบ้าน top-K ด้วยมือก่อนใช้ GCN: กราฟการลงทุนระหว่างบริษัทใน SET จาก 56-1 และหุ้นที่เพื่อนบ้านทางการลงทุนอยู่คนละหมวด**

- **ที่มา:** [Incorporating Corporation Relationship via Graph Convolutional Neural Networks for Stock Price Prediction](papers/cards/2018-chen-corporation-gcn.md), I-069
- **ตัวช่วยคิดที่ใช้:** สลับตลาด, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Chen และคณะลองสองแบบ แบบแรกเลือกบริษัทที่ใกล้ที่สุด top-K จาก embedding ของกราฟการลงทุนแล้วเฉลี่ย แบบที่สองให้ GCN กระจายข้อมูลทั้งกราฟ ตลาดไทยมีกลุ่มธุรกิจที่บริษัทจดทะเบียนลงทุนข้ามกันมาก บางคู่อยู่คนละหมวดของ SET เช่น บริษัทพลังงานถือหุ้นบริษัทอสังหา นักลงทุนที่ดูตามหมวดไม่เห็นเส้นนี้ เมื่อบริษัทที่ถูกลงทุนมีข่าว ผู้ถือหุ้นของบริษัทผู้ลงทุนปรับช้า ส่วนคู่ในหมวดเดียวกันถูกปรับเร็วกว่าเพราะคนดูหมวดเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ค่าเฉลี่ยผลตอบแทนสัปดาห์ก่อนของเพื่อนบ้าน top-K ในกราฟการลงทุนทำนายผลตอบแทน 2–15 วันถัดไปของหุ้น SET
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: พลังทำนายมาจากเพื่อนบ้านที่อยู่คนละหมวดของ SET เป็นหลัก ถ้าความสัมพันธ์เป็นแค่ปัจจัยของหมวด เพื่อนบ้านหมวดเดียวกันควรทำนายได้มากกว่า
  3. GCN บนกราฟเดียวกันไม่เพิ่มพลังทำนายเกินค่าเฉลี่ย top-K อย่างมีนัยสำคัญ
- **ทดสอบเล็กสุด:** รวบรวมเงินลงทุนในบริษัทร่วมและบริษัทย่อยที่จดทะเบียนจาก 56-1 One Report ของบริษัทใน SET100 สร้างกราฟ แยกเส้นหมวดเดียวกันกับคนละหมวด แล้ว regression ผลตอบแทนสองสัปดาห์บนค่าเฉลี่ยเพื่อนบ้านสองชุด
- **ข้อมูลที่ต้องใช้:** 56-1 One Report (ฟรี เก็บด้วยมือหรือให้ LLM อ่าน) · ราคาหุ้น SET จาก Yahoo Finance (ฟรี)
- **คำถามตอนทดสอบ:**
  - 56-1 ออกปีละครั้ง เส้นที่เกิดระหว่างปีจากการซื้อหุ้นเพิ่มจะถูกนับเมื่อไร (ที่มา: บัญชีหน้างานข้อ 1)
  - I-069 ส่งข้อความตามเส้นรายการระหว่างกันในกลุ่ม ไอเดียนี้ส่งผลตอบแทนตามเส้นการถือหุ้น เส้นสองชุดซ้อนกันมากไหม (ที่มา: I-069)
  - การ short หุ้นไทยทำได้จำกัด ฝั่ง long อย่างเดียวพอให้เห็นคำทำนายไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-chen-corporation-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-142

**เส้นการลงทุนจาก VC ในเครือ exchange: เหรียญที่ VC ของ exchange ลงทุนถูก exchange นั้นรับเข้าซื้อขายบ่อยกว่า และราคาเริ่มขยับตั้งแต่วันประกาศลงทุน**

- **ที่มา:** [Incorporating Corporation Relationship via Graph Convolutional Neural Networks for Stock Price Prediction](papers/cards/2018-chen-corporation-gcn.md), I-099
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สลับตัวจุดชนวน, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** การ์ด Chen ยังไม่ได้ตรวจว่ากราฟการลงทุนเป็นการลงทุนแบบไหน การแยกชนิดของผู้ลงทุนจึงเป็นไอเดีย ใน crypto มี VC ที่อยู่ในเครือ exchange ใหญ่ เส้นการลงทุนจาก VC แบบนี้ไม่ได้แปลว่าสองเหรียญคล้ายกัน แต่แปลว่ามีทางลัดสู่การ listing การ listing บน exchange ใหญ่ทำให้เกิดแรงซื้อจากผู้ใช้ที่เพิ่งเข้าถึงเหรียญ คนที่รู้ก่อนคือคนที่ติดตามประกาศลงทุน รายย่อยส่วนใหญ่รู้ตอนประกาศ listing
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่ได้รับการลงทุนจาก VC ในเครือ exchange ถูก exchange นั้นรับเข้าซื้อขายภายในหนึ่งปีในสัดส่วนสูงกว่าเหรียญที่ได้รับการลงทุนจาก VC ใหญ่ที่ไม่มี exchange
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ผลตอบแทนผิดปกติ 2–15 วันหลังประกาศลงทุนสูงกว่าสำหรับ VC ในเครือ exchange เมื่อเทียบกับ VC ขนาดเดียวกันที่ไม่มี exchange ถ้าการลงทุนเป็นแค่สัญญาณคุณภาพ ขนาดและชื่อเสียงของ VC ควรอธิบายได้ทั้งหมด
  3. เหรียญที่ VC ในเครือ exchange ลงทุนแต่ยังไม่ถูก listing หลังหนึ่งปี มีผลตอบแทนต่ำกว่าเมื่อเทียบกับตอนประกาศลงทุน
- **ทดสอบเล็กสุด:** ดึงรอบระดมทุนจาก DefiLlama แยกผู้ลงทุนเป็น VC ในเครือ exchange กับ VC อื่น จับคู่กับวัน listing จากหน้าประกาศของ exchange แล้วนับสัดส่วนการ listing ภายในหนึ่งปี และผลตอบแทนหลังประกาศลงทุนของเหรียญที่ซื้อขายอยู่แล้ว
- **ข้อมูลที่ต้องใช้:** รอบระดมทุนจาก DefiLlama (ฟรี) · ประกาศ listing ของ exchange (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - หลายเหรียญยังไม่มีราคาตอนประกาศลงทุน ผลตอบแทนหลังประกาศวัดได้เฉพาะเหรียญที่ซื้อขายแล้ว ตัวอย่างพอไหม (ที่มา: ผู้ช่วย)
  - exchange อาจลงทุนในเหรียญที่ตั้งใจ listing อยู่แล้ว ลำดับนี้ทำให้ผลหลังประกาศลงทุนต่างจากผลหลัง listing อย่างไร (ที่มา: ผู้ช่วย)
  - I-099 วัดผลวันที่ exchange เกาหลีรับเหรียญเข้า ไอเดียนี้อยู่ก่อนหน้านั้น สองไอเดียต่อกันเป็นลำดับเวลาได้ไหม (ที่มา: I-099)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2018-chen-corporation-gcn.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-143

**ความสัมพันธ์ forked from ของ DeFi: ข่าวของ protocol ต้นฉบับไปถึงราคาของ fork ช้า และช่องโหว่ในโค้ดต้นฉบับลาก fork ลงแม้ไม่มีผู้ถือร่วม**

- **ที่มา:** [Temporal Relational Ranking for Stock Prediction](papers/cards/2019-feng-temporal-relational-ranking.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Feng และคณะพบว่าความสัมพันธ์ใน Wikidata ที่สำคัญที่สุดคือผลิตสินค้าชนิดเดียวกัน DeFi มีความสัมพันธ์ที่ตรงกว่านั้น คือ protocol ที่ fork โค้ดจากต้นฉบับ ซึ่ง DefiLlama บันทึก forkedFrom ไว้ fork ใช้โค้ดและโมเดลธุรกิจเดียวกัน ข่าวของต้นฉบับ เช่น การเปิด fee switch หรือการพบช่องโหว่ ใช้กับ fork ได้ทันที แต่ผู้ถือเหรียญ fork มักเป็นชุมชนบน chain อื่นที่ไม่ได้ติดตาม governance ของต้นฉบับ ช่องว่างจึงปิดช้า คนที่ปิดคือคนที่อ่านโค้ดหรือติดตามทั้งสองฝั่ง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังข่าว governance ที่เพิ่มรายได้ให้ผู้ถือเหรียญต้นฉบับ fork ที่มีเหรียญมีผลตอบแทนผิดปกติเป็นบวกใน 1–10 วัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: หลังข่าวช่องโหว่ในโค้ดของต้นฉบับ fork ที่ไม่มีผู้ถือร่วมกับต้นฉบับก็ลดลง ผลนี้ไม่ควรเห็นถ้าความสัมพันธ์มาจากการถือร่วมหรือ category อย่างเดียว
  3. fork ที่ TVL เล็กและอยู่บน chain อื่นตามช้ากว่า fork บน chain เดียวกัน
- **ทดสอบเล็กสุด:** ดึงรายชื่อ protocol ที่มี forkedFrom จาก DefiLlama เลือกต้นฉบับที่มี fork ซึ่งมีเหรียญตั้งแต่สามตัว รวบรวมข่าว governance และข่าวช่องโหว่ของต้นฉบับ 10–20 เหตุการณ์ แล้วทำ event study ของ fork
- **ข้อมูลที่ต้องใช้:** forkedFrom และ TVL จาก DefiLlama (ฟรี) · ข่าว governance จากฟอรัมของ protocol (ฟรี เก็บด้วยมือ) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - fork ส่วนใหญ่ไม่มีเหรียญหรือมีสภาพคล่องต่ำ จำนวนเหตุการณ์ที่วัดได้พอไหม (ที่มา: ผู้ช่วย)
  - Feng และคณะกรองความสัมพันธ์ที่ให้ข้อมูลน้อยด้วยมือ การเลือกข่าวด้วยมือในไอเดียนี้จะกันการเลือกตามผลอย่างไร เช่น เขียนเกณฑ์เลือกข่าวไว้ก่อนดูราคา (ที่มา: การ์ด Feng เชิงอรรถ 10)
  - บางครั้ง fork แก้ช่องโหว่ไปแล้วหรือใช้โค้ดคนละรุ่น จะรู้ได้อย่างไรว่า fork ได้รับผลจริง (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-feng-temporal-relational-ranking.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-144

**เส้นที่นับเฉพาะตอนสองฝั่งอยู่ในสภาพเดียวกัน: แปลง relation strength แบบ explicit ของ Feng เป็นกติกาง่ายที่ใช้สัญญาณเพื่อนบ้านเฉพาะช่วงที่สองตัวเพิ่งขยับคล้ายกัน**

- **ที่มา:** [Temporal Relational Ranking for Stock Prediction](papers/cards/2019-feng-temporal-relational-ranking.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** TGC ของ Feng ให้น้ำหนักเส้นเป็นผลคูณภายในของ embedding ของสองหุ้นวันนั้นคูณน้ำหนักของชนิดความสัมพันธ์ ในภาษาคนคือความสัมพันธ์ทางธุรกิจส่งข่าวเฉพาะเมื่อสองหุ้นกำลังถูกเทรดด้วยเรื่องเดียวกัน ถ้าสองบริษัทในห่วงโซ่เดียวกันเพิ่งขยับคล้ายกัน แปลว่าคนในตลาดกำลังมองเรื่องที่สองบริษัทแชร์กัน เมื่อขาหนึ่งขยับต่อ ขาที่ช้าควรตาม ถ้าช่วงนี้สองหุ้นขยับไม่เหมือนกัน แต่ละตัวถูกเทรดด้วยเรื่องของตัวเอง ข่าวของอีกตัวไม่เกี่ยว งานเดิมรายงานแต่ผลรวม ไม่ได้แยกว่าน้ำหนักเส้นเปลี่ยนเมื่อไรและช่วงนั้นทำนายได้แค่ไหน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัญญาณเพื่อนบ้านที่ถ่วงด้วย correlation 20 วันล่าสุดที่เป็นบวกทำนายผลตอบแทน 2–15 วันได้มากกว่าสัญญาณที่ถ่วงเท่ากัน
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: บนกราฟสุ่มที่ degree ใกล้กัน การถ่วงด้วย correlation ล่าสุดไม่ช่วย ถ้าผลมาจากการถ่วงด้วย correlation เองโดยไม่เกี่ยวกับความสัมพันธ์จริง กราฟสุ่มควรได้ประโยชน์เท่ากัน
  3. ช่วงที่สองหุ้นที่มีความสัมพันธ์จริงขยับไม่เหมือนกัน สัญญาณจากอีกตัวไม่ทำนายอะไร
- **ทดสอบเล็กสุด:** ใช้กราฟ Wikidata หรือ sector-industry ที่ Feng เปิดให้ดาวน์โหลด หรือกราฟผู้ถือของ 24 เหรียญ คำนวณสัญญาณเพื่อนบ้านสามแบบ คือถ่วงเท่ากัน ถ่วง correlation ล่าสุด และถ่วง correlation บนกราฟสุ่ม แล้วเทียบ IC รายสัปดาห์
- **ข้อมูลที่ต้องใช้:** ชุดข้อมูลของ Feng บน GitHub (ฟรี ถึงปี 2017) · ราคาหุ้นสหรัฐฯ จาก Yahoo Finance (ฟรี) · holder snapshot และราคาจาก CoinGecko สำหรับฉบับ crypto (ฟรี)
- **คำถามตอนทดสอบ:**
  - การถ่วงด้วย correlation ล่าสุดทำให้สัญญาณใกล้กราฟ correlation ที่การ์ด asif1424 พบว่าไม่มีข้อมูลเพิ่ม ส่วนที่เหลือหลังหักกราฟ correlation ล้วนยังทำนายได้ไหม (ที่มา: การ์ด asif1424)
  - Feng และคณะเลือก hyperparameter ด้วย IRR บนชุด validation หน้าต่าง 20 วันควรเลือกบนช่วงที่ไม่ใช้ทดสอบ (ที่มา: การ์ด Feng Section 5.1.3)
  - ชุดข้อมูลของ Feng จบปี 2017 การสร้างกราฟใหม่สำหรับช่วงหลังทำได้ด้วยข้อมูลฟรีไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-feng-temporal-relational-ranking.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-145

**ทวน RSR ด้วยบัญชีหน้างาน: ซื้อที่ราคาเปิดวันถัดไป ใช้ Wikidata ตามวันแก้ไข และนับผลแบบทบต้น แล้วดูว่าผล 98% ต่อปีเหลือเท่าไรในแต่ละขั้น**

- **ที่มา:** [Temporal Relational Ranking for Stock Prediction](papers/cards/2019-feng-temporal-relational-ranking.md), [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน
- **คำถาม:** Q3, Q4
- **กลไกที่สมมติ:** Feng และคณะซื้อหุ้นอันดับ 1 ที่ราคาปิดวันเดียวกับที่ใช้คำนวณสัญญาณ ขายที่ราคาปิดวันถัดไป รวมผลแบบบวกไม่ทบต้น และเลือก hyperparameter ด้วย IRR ส่วนกราฟ Wikidata ไม่มีดัชนีเวลา หุ้นที่ได้อันดับ 1 จากโมเดลที่อ่านราคาปิดมักเป็นหุ้นที่วันนั้นขยับแรง ส่วนหนึ่งของการขยับคือ bid-ask bounce และแรงซื้อขายช่วงปิดตลาดของคนที่ถูกบังคับ เช่น กองทุนดัชนี กำไรจากการกลับของส่วนนี้ตกเป็นของคนที่ให้สภาพคล่องตอนปิด ไม่ใช่คนที่ส่งคำสั่งหลังเห็นสัญญาณ การ์ด asif1424 ตัดการรั่วแล้วไม่เห็นผลบนกราฟราคา สองงานชี้คนละทาง การแยกทีละขั้นว่าผลหายตรงไหนบอกว่าส่วนไหนเป็นข้อมูลของกราฟ และส่วนไหนมาจากวิธีวัด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เมื่อเปลี่ยนราคาเข้าเป็นราคาเปิดวันถัดไป IRR ลดลงมากกว่าครึ่ง เพราะหุ้นอันดับ 1 มักเป็นหุ้นที่กลับตัวรายวันสูง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: เมื่อใช้เฉพาะความสัมพันธ์ที่มีใน Wikidata ก่อนปี 2017 ส่วนที่ RSR ชนะ Rank_LSTM ลดลง ถ้าความสัมพันธ์เป็นข้อมูลจริงที่ไม่รั่ว ผลไม่ควรขึ้นกับวันที่ความสัมพันธ์ถูกบันทึก
  3. เมื่อขยายเป็น top-10 และหักต้นทุน 10 bps ต่อด้าน ส่วนต่างระหว่างมีกราฟกับไม่มีกราฟเหลือใกล้ศูนย์ ตามที่การ์ด asif1424 พบ
- **ทดสอบเล็กสุด:** ใช้โค้ดและชุดข้อมูลของ Feng บน GitHub รันซ้ำตามต้นฉบับหนึ่งครั้ง แล้วเปลี่ยนทีละข้อ คือราคาเข้า การนับทบต้น จำนวน top-k ต้นทุน และกราฟ Wikidata ตามประวัติการแก้ไข บันทึก IRR หลังแต่ละขั้นในตารางเดียว
- **ข้อมูลที่ต้องใช้:** โค้ดและข้อมูลของ Feng บน GitHub (ฟรี) · ประวัติการแก้ไขของ Wikidata ผ่าน API (ฟรี) · ราคาเปิดจาก Yahoo Finance (ฟรี)
- **คำถามตอนทดสอบ:**
  - ชุดข้อมูลของ Feng มีแค่ราคาปิดหรือไม่ ถ้าไม่มีราคาเปิดต้องดึงเพิ่มและจับคู่ ticker ให้ตรง (ที่มา: การ์ด Feng หัวข้อข้อมูลราคา)
  - ประวัติการแก้ไขของ Wikidata ดึงจำนวนมากจาก environment นี้ได้ไหม (ที่มา: ขั้น 3 ของ idea-lab)
  - ผลจากชุดข้อมูลเดียวตอบได้แค่ชุดข้อมูลนั้น ไม่ได้ตอบเรื่องกราฟจากข้อมูลนอกราคาทั้งหมด ข้อสรุปควรเขียนให้แคบแค่ไหน (ที่มา: ขั้น 5 ของ idea-lab)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-feng-temporal-relational-ranking.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-146

**ทดสอบทีละชนิดเส้นแบบ HATS ในตลาด crypto: เส้นแต่ละชนิดให้ทิศต่างกัน และกราฟรวมทำให้ทิศหักล้างกันเป็นศูนย์**

- **ที่มา:** [HATS: A Hierarchical Graph Attention Network for Stock Movement Prediction](papers/cards/2019-kim-hats.md), I-073, I-003
- **ตัวช่วยคิดที่ใช้:** ข้อขัดแย้งเป็นการทดสอบ, กลไกเดิม ข้อมูลใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** Kim และคณะพบว่าความสัมพันธ์บางชนิดทำให้การทำนายแย่ลงมาก จึงทดสอบทีละชนิด ตาม lens ความสัมพันธ์สามแหล่ง เส้นแต่ละชนิดมาจากคนต่างกลุ่ม เส้นผู้ถือร่วมมาจากคนที่ซื้อขายเป็นตะกร้า ซึ่ง flow ดันเกินแล้วกลับ เส้นค่าธรรมเนียมหรือ fork มาจากธุรกิจที่ผูกกัน ข่าวเดินช้าแล้วตาม เส้นข้อความคล้ายมาจากปัจจัยเสี่ยงร่วม ซึ่งแยกเพราะ noise แล้วบรรจบ ถ้ารวมทุกชนิดเป็นกราฟเดียว ทิศที่ตรงข้ามกันหักล้างกัน ผลรวมจึงอาจเป็นศูนย์แม้แต่ละชนิดมีข้อมูล
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บนกราฟผู้ถือร่วม ผลตอบแทนเพื่อนบ้านสัปดาห์ก่อนทำนายผลตอบแทนถัดไปเป็นลบ ส่วนบนกราฟ fork หรือค่าธรรมเนียมทำนายเป็นบวก
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: กราฟที่รวมทุกชนิดให้สัมประสิทธิ์ใกล้ศูนย์ ขณะที่กราฟแยกชนิดให้สัมประสิทธิ์ต่างเครื่องหมายที่มีนัยสำคัญ ถ้ากราฟไม่มีข้อมูลเลยแบบที่การ์ด asif1424 สรุป กราฟแยกชนิดก็ควรใกล้ศูนย์ด้วย
  3. ทั้งสองทิศเห็นชัดกว่ากราฟสุ่มที่ degree ใกล้กัน
- **ทดสอบเล็กสุด:** บน 50–100 เหรียญ สร้างกราฟห้าชนิดจากแหล่งฟรี คือผู้ถือร่วม VC ร่วม fork chain เดียวกัน และข้อความคล้าย บวกกราฟสุ่มและกราฟรวม แล้ว regression ผลตอบแทนสัปดาห์ถัดไปบนค่าเฉลี่ยเพื่อนบ้านทีละกราฟ
- **ข้อมูลที่ต้องใช้:** holder snapshot จาก Etherscan (ฟรี) · รอบระดมทุนและ forkedFrom จาก DefiLlama (ฟรี) · chain และคำอธิบายเหรียญจาก CoinGecko (ฟรี) · ราคารายวันจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Kim และคณะใช้ attention ให้โมเดลเลือกชนิดเส้นเอง ถ้าการแยกด้วยมือห้าชนิดให้คำตอบชัดแล้ว ยังต้องใช้ attention ไหม (ที่มา: การ์ด HATS Section 3.2)
  - เส้นบางชนิดซ้อนกันมาก เช่น เหรียญที่ fork กันมักอยู่ chain เดียวกัน จะแยกผลของแต่ละชนิดอย่างไร (ที่มา: ผู้ช่วย)
  - I-073 ถามว่ากราฟแบบไหนควรอยู่ใน factor loading ผลของการทดสอบนี้ใช้ตอบ I-073 ฉบับ crypto ได้ไหม (ที่มา: I-073)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-kim-hats.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-147

**ฟังเส้นชนิดไหนขึ้นกับสภาพตลาด: วันที่ liquidation สูงให้เชื่อเส้นผู้ถือร่วมแบบกลับตัว วันปกติให้เชื่อเส้นธุรกิจแบบตาม**

- **ที่มา:** [HATS: A Hierarchical Graph Attention Network for Stock Movement Prediction](papers/cards/2019-kim-hats.md)
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q2, Q4
- **กลไกที่สมมติ:** ชั้น relation attention ของ HATS ให้น้ำหนักชนิดความสัมพันธ์ตามสภาพตลาดของวันนั้น งานรายงานความแม่นรวม ไม่ได้แสดงว่าชนิดไหนได้น้ำหนักสูงในสภาพไหน ในตลาด crypto วันที่มีการบังคับปิดสถานะจำนวนมาก คนที่ใช้เงินกู้ต้องขายทุกอย่างในพอร์ตพร้อมกัน ความสัมพันธ์ที่ขับราคาวันนั้นคือการถือร่วม และส่วนที่ถูกกดจะกลับ ในวันปกติ ข่าวเฉพาะของแต่ละโปรเจกต์ขับราคา ความสัมพันธ์ทางธุรกิจส่งข่าวช้าแล้วเพื่อนบ้านตาม กติกาง่ายที่สลับชนิดเส้นตามตัววัดแรงบังคับจึงควรได้ผลใกล้กับ attention ที่เรียนรู้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ liquidation รวมของตลาดอยู่สูงสุดหนึ่งในสิบ สัญญาณกลับตัวจากเพื่อนบ้านผู้ถือร่วมทำนายผลตอบแทน 2–15 วันได้มากกว่าในวันปกติ
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ในวันเดียวกันนั้น สัญญาณตามจากเส้นธุรกิจอ่อนลง สองชนิดเส้นสลับกันตามตัววัดแรงบังคับ ถ้าเป็นแค่ความผันผวนสูงที่ทำให้ทุกสัญญาณแรงขึ้น ทั้งสองควรแรงขึ้นพร้อมกัน
  3. กติกาสลับด้วยมือได้ IC ใกล้กับการใช้ทั้งสองชนิดพร้อมตัวแปรปฏิสัมพันธ์กับ liquidation
- **ทดสอบเล็กสุด:** ใช้กราฟผู้ถือร่วมและกราฟ fork จากไอเดียทดสอบทีละชนิดเส้น แบ่งวันตาม liquidation รวมรายวันเป็นสามกลุ่ม แล้วเทียบสัมประสิทธิ์ของสัญญาณเพื่อนบ้านแต่ละชนิดในแต่ละกลุ่ม
- **ข้อมูลที่ต้องใช้:** liquidation รวมรายวันจาก public API ของ exchange หรือเว็บสรุป (ฟรีบางส่วน) · open interest และ funding rate จาก public API ของ exchange (ฟรี) · กราฟจาก Etherscan และ DefiLlama (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - ข้อมูล liquidation ย้อนหลังรายวันหาได้ฟรีกี่ปี และครอบคลุม exchange ไหน (ที่มา: ขั้น 3 ของ idea-lab)
  - วัน liquidation สูงมักเป็นวันที่ราคาลงแรง การกลับตัวที่เห็นอาจเป็นการกลับตัวทั่วไปของทั้งตลาด จะหักออกอย่างไร (ที่มา: Q2)
  - ชนิดความสัมพันธ์ที่ทำให้ผลแย่ลงในงานของ Kim และคณะเป็นชนิดเดียวกันในทุกสภาพตลาดไหม (ที่มา: การ์ด HATS Section 5.2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-kim-hats.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-148

**meta-path ผ่านคน: หุ้นไทยที่มีกรรมการร่วมกับบริษัทที่มีข่าวทุจริตถูกขายตามในวันเดียว แล้วกลับเฉพาะตัวที่ไม่มีธุรกรรมระหว่างกัน**

- **ที่มา:** [HATS: A Hierarchical Graph Attention Network for Stock Movement Prediction](papers/cards/2019-kim-hats.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** HATS ใช้ meta-path สองขั้นใน Wikidata เช่น บริษัท A ก่อตั้งโดยคนหนึ่ง และคนนั้นเป็นกรรมการบริษัท B ตลาดไทยมีกรรมการที่นั่งหลายบริษัท เมื่อบริษัทหนึ่งมีข่าวทุจริตหรือผิดนัดชำระหนี้ รายย่อยกลัวว่าบริษัทที่มีกรรมการร่วมจะมีปัญหาแบบเดียวกัน และผู้ที่ใช้มาร์จินหรือจำนำหุ้นถูกบังคับขาย หุ้นที่มีกรรมการร่วมจึงถูกขายในวันเดียว หุ้นที่มีธุรกรรมจริงกับบริษัทต้นเหตุ เช่น เงินกู้ระหว่างกัน การค้ำประกัน หรือรายการระหว่างกัน มีความเสียหายจริงและไม่กลับ ส่วนหุ้นที่มีแค่กรรมการร่วมถูกลากด้วยความกลัวแล้วกลับใน 2–15 วัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ข่าวร้ายของบริษัทต้นเหตุออก หุ้นที่มีกรรมการร่วมมีผลตอบแทนผิดปกติติดลบมากกว่าหุ้นในหมวดเดียวกันที่ไม่มีกรรมการร่วม
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ส่วนที่ติดลบกลับคืนใน 2–15 วันเฉพาะหุ้นที่ไม่มีรายการระหว่างกันกับบริษัทต้นเหตุ ส่วนหุ้นที่มีรายการระหว่างกันไม่กลับหรือลงต่อ ถ้าเป็นแค่ความกลัวทั้งตลาด สองกลุ่มควรกลับเท่ากัน
  3. การลงในวันแรกแรงกว่าในหุ้นที่สัดส่วนรายย่อยสูง
- **ทดสอบเล็กสุด:** เลือกเหตุการณ์ข่าวทุจริตหรือผิดนัดชำระของบริษัทจดทะเบียนไทย 5–15 เหตุการณ์ หาบริษัทที่มีกรรมการร่วมจากข้อมูลกรรมการใน 56-1 แยกตามการมีรายการระหว่างกัน แล้วทำ event study ห้าวันและสิบห้าวัน
- **ข้อมูลที่ต้องใช้:** รายชื่อกรรมการและรายการระหว่างกันจาก 56-1 One Report (ฟรี) · ข่าวจากประกาศของ SET และ ก.ล.ต. (ฟรี) · ราคาหุ้น SET จาก Yahoo Finance (ฟรี)
- **คำถามตอนทดสอบ:**
  - จำนวนเหตุการณ์มีน้อยและแต่ละเหตุการณ์ต่างกัน ผลจะขึ้นกับเหตุการณ์ใหญ่ไม่กี่ครั้งไหม (ที่มา: ผู้ช่วย)
  - กรรมการอิสระบางคนนั่งหลายบริษัทโดยไม่มีบทบาทบริหาร ควรแยกเส้นจากกรรมการอิสระกับกรรมการบริหารไหม (ที่มา: ผู้ช่วย)
  - บางหุ้นถูกพักการซื้อขายหลังข่าว ราคาที่ซื้อได้จริงวันถัดไปต่างจากราคาปิดแค่ไหน (ที่มา: บัญชีหน้างานข้อ 2)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-kim-hats.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-149

**common-supplier ของ crypto: protocol ที่พึ่ง oracle หรือ bridge หรือ stablecoin ตัวเดียวกัน เมื่อผู้ให้บริการมีปัญหา ตัวที่คนรู้จักถูกขายก่อน ตัวที่เล็กกว่าตามช้า**

- **ที่มา:** [Exploring Graph Neural Networks for Stock Market Predictions with Rolling Window Analysis](papers/cards/2019-matsunaga-gnn-rolling-window.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** ในกราฟของ Matsunaga ความสัมพันธ์ระดับสองแบบ common-supplier มีมากที่สุดถึง 8,262 เส้น เพราะบริษัทจำนวนมากใช้ซัพพลายเออร์ร่วมกัน DeFi มีซัพพลายเออร์ร่วมที่วัดได้ชัด คือ oracle และ bridge และ stablecoin ที่ใช้เป็นหลักประกัน เมื่อผู้ให้บริการตัวหนึ่งมีปัญหา เช่น ราคาจาก oracle ผิด bridge ถูก hack หรือ stablecoin หลุด peg ผู้ถือเหรียญของ protocol ที่พึ่งพามีความเสี่ยงจริง ตลาดขาย protocol ที่ทุกคนรู้ว่าพึ่งพาก่อน ส่วน protocol เล็กที่ความพึ่งพาอยู่แค่ในเอกสารเทคนิค ผู้ถือรู้ช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังเหตุการณ์ของผู้ให้บริการร่วม protocol ที่พึ่งพาแต่ไม่ถูกพูดถึงในข่าววันแรกมีผลตอบแทนผิดปกติติดลบในวันที่ 1–5
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: protocol ที่ใช้ผู้ให้บริการรายอื่นแต่อยู่ category และ chain เดียวกันไม่ลดตาม ถ้าเป็นแค่ความกลัวต่อทั้ง category สองกลุ่มควรลดเท่ากัน
  3. ขนาดการลดลงสัมพันธ์กับสัดส่วน TVL ที่พึ่งผู้ให้บริการนั้น
- **ทดสอบเล็กสุด:** ดึงข้อมูล oracle ที่แต่ละ protocol ใช้จาก DefiLlama เลือกเหตุการณ์ของ oracle หรือ bridge หรือ stablecoin 5–10 ครั้ง แบ่ง protocol ที่มีเหรียญเป็นกลุ่มที่พึ่งพากับไม่พึ่งพาใน category เดียวกัน แล้วทำ event study วันที่ 0–5
- **ข้อมูลที่ต้องใช้:** oracle และ TVL ของ protocol จาก DefiLlama (ฟรี) · supply และ peg ของ stablecoin จาก DefiLlama (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - oracle หรือ bridge ที่ protocol ใช้ ณ วันเหตุการณ์อาจต่างจากที่ DefiLlama บันทึกวันนี้ จะตรวจย้อนหลังอย่างไร (ที่มา: บัญชีหน้างานข้อ 1)
  - เหตุการณ์ใหญ่ของผู้ให้บริการมักมาพร้อมการลงของทั้งตลาด กลุ่มเทียบใน category เดียวกันพอหักผลนี้ไหม (ที่มา: ผู้ช่วย)
  - Matsunaga และคณะพบว่า customer-of ช่วยมากที่สุด ไม่ใช่ common-supplier ทิศของเส้นในไอเดียนี้ควรเป็นจากซัพพลายเออร์ไปลูกค้าหรือกลับกัน (ที่มา: การ์ด Matsunaga)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-matsunaga-gnn-rolling-window.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-150

**อายุของเส้นในกราฟผู้ถือ: เส้นที่เพิ่งเกิดเป็น flow ที่กลับตัว เส้นที่อยู่มาหลาย snapshot เป็นความสัมพันธ์ที่ตามกัน**

- **ที่มา:** [Exploring Graph Neural Networks for Stock Market Predictions with Rolling Window Analysis](papers/cards/2019-matsunaga-gnn-rolling-window.md), I-005
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อมูลเดิม กลไกใหม่, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Matsunaga และคณะใช้หน้าต่างฝึกคงที่และเลื่อนไปเรื่อยๆ เพราะข้อมูลใหม่มีพลังทำนายมากกว่า แต่กราฟของงานไม่มีวันที่ ในกราฟผู้ถือ crypto wallet เปลี่ยนพอร์ตเร็ว เส้นที่เพิ่งเกิดมักมาจากคนที่เพิ่งไล่ซื้อธีมเดียวกัน ซึ่งพร้อมขายพร้อมกันเมื่อธีมหมดแรง เส้นที่อยู่มาหลายเดือนมาจากคนที่ถือเพราะเชื่อในความสัมพันธ์ของสองโปรเจกต์ เช่น ecosystem เดียวกัน ตาม lens ความสัมพันธ์สามแหล่ง เส้นชนิดแรกควรให้การกลับตัว เส้นชนิดหลังให้การตามกัน การรวมสองชนิดเป็นกราฟเดียวจึงหักล้างกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. บนเส้นที่เกิดในสี่สัปดาห์ล่าสุด ผลตอบแทนเพื่อนบ้านสัปดาห์ก่อนทำนายผลตอบแทน 2–15 วันถัดไปเป็นลบ
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: บนเส้นที่อยู่มาตั้งแต่หกเดือนขึ้นไป สัญญาณเดียวกันเป็นบวก ถ้าอายุของเส้นไม่สำคัญ สองกลุ่มควรให้เครื่องหมายเดียวกัน
  3. สัดส่วนเส้นใหม่ในธีมพุ่งขึ้นก่อนจุดสูงสุดของธีม
- **ทดสอบเล็กสุด:** เก็บ holder snapshot รายสัปดาห์ของ 24 เหรียญหรือสร้างย้อนหลังจาก transfer log แบ่งเส้น PPMI ตามจำนวน snapshot ที่เส้นนั้นอยู่ แล้วทำ regression แยกสองกลุ่ม
- **ข้อมูลที่ต้องใช้:** holder snapshot รายสัปดาห์จาก Etherscan (ฟรี ต้องเก็บต่อเนื่อง) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การสร้าง snapshot ย้อนหลังหกเดือนจาก transfer log ทำได้ในเวลาที่รับได้ไหม หรือต้องเริ่มเก็บจากวันนี้แล้วรอ (ที่มา: ขั้น 3 ของ idea-lab)
  - I-005 ใช้หุ้นที่เพิ่งย้ายกลุ่มเพื่อนบ้านใน 13F ไอเดียนี้ใช้อายุของเส้นแทนการย้ายของโหนด สองตัววัดให้หุ้นชุดเดียวกันไหม (ที่มา: I-005)
  - Matsunaga และคณะใช้หน้าต่างฝึก 2,000 timestep ข้อมูล crypto ที่สั้นกว่ามากพอให้ฝึกโมเดลแยกตามอายุเส้นไหม หรือควรใช้แค่ regression (ที่มา: การ์ด Matsunaga Section 3.3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-matsunaga-gnn-rolling-window.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-151

**บริษัทที่ถูกตัดออกเพราะเพิ่งเข้าตลาดคือจุดที่กราฟมีข้อมูลมากที่สุด: หุ้นแม่ใน SET ถูกขายช่วงจองซื้อ IPO ของบริษัทลูกแล้วกลับ**

- **ที่มา:** [Exploring Graph Neural Networks for Stock Market Predictions with Rolling Window Analysis](papers/cards/2019-matsunaga-gnn-rolling-window.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, สลับตลาด, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Matsunaga และคณะตัดบริษัทที่เพิ่งจดทะเบียนออกเพื่อให้มีข้อมูลยาวพอ แต่ช่วงที่บริษัทเพิ่งเข้าตลาดคือช่วงที่ราคาไม่มีประวัติ และความสัมพันธ์กับบริษัทอื่นเป็นข้อมูลเดียวที่มี ใน SET กลุ่มธุรกิจมักนำบริษัทลูกเข้าตลาด ผู้ถือหุ้นแม่ได้สิทธิ์จองซื้อหุ้น IPO ของลูก บางคนขายหุ้นแม่เพื่อหาเงินจองซื้อ หรือย้ายเงินจากแม่ไปลูกเพราะลูกเป็นเรื่องใหม่ แรงขายนี้มาจากการจัดสรรเงิน ไม่ใช่ข่าวพื้นฐานของแม่ หลังลูกเริ่มซื้อขาย คนที่ได้ IPO ขายลูกทำกำไร และเงินบางส่วนกลับเข้าแม่
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หุ้นแม่มีผลตอบแทนผิดปกติติดลบในช่วงจองซื้อ IPO ของบริษัทลูก
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ส่วนที่ติดลบกลับใน 2–15 วันหลังบริษัทลูกเริ่มซื้อขาย และกลับแรงกว่าเมื่อหุ้นลูกขึ้นแรงในวันแรก ถ้าการลงของแม่มาจากการที่ตลาดประเมินมูลค่าแม่ใหม่ ไม่ควรกลับและไม่ควรขึ้นกับราคาวันแรกของลูก
  3. ผลแรงกว่าเมื่อ IPO จัดสรรให้ผู้ถือหุ้นแม่เป็นสัดส่วนสูง
- **ทดสอบเล็กสุด:** รวบรวม IPO ใน SET และ mai ย้อนหลัง 10 ปีที่บริษัทแม่จดทะเบียนอยู่แล้วและจัดสรรให้ผู้ถือหุ้นแม่ ทำ event study ของหุ้นแม่ตั้งแต่วันยื่น filing ช่วงจองซื้อ และ 15 วันหลังลูกเข้าตลาด
- **ข้อมูลที่ต้องใช้:** หนังสือชี้ชวนและการจัดสรรให้ผู้ถือหุ้นเดิมจากเว็บ ก.ล.ต. (ฟรี) · ราคาหุ้น SET จาก Yahoo Finance (ฟรี)
- **คำถามตอนทดสอบ:**
  - IPO แบบจัดสรรให้ผู้ถือหุ้นแม่ในสิบปีมีกี่ครั้ง พอให้ event study ไหม (ที่มา: ผู้ช่วย)
  - วันขึ้นเครื่องหมาย XS ทำให้ราคาแม่ปรับตามกติกา ต้องปรับราคาอ้างอิงก่อนคำนวณไหม (ที่มา: ผู้ช่วย)
  - การ์ด Matsunaga เลือกบริษัทที่มีข้อมูลยาว ซึ่งเป็น survivorship แบบหนึ่ง event study นี้ต้องรวมหุ้นแม่ที่ถูกเพิกถอนภายหลังด้วยไหม (ที่มา: การ์ด Matsunaga Section 4.1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-matsunaga-gnn-rolling-window.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-152

**กลุ่มควบคุมแบบ StockGraphs สำหรับกราฟผู้ถือ: กราฟผู้ถือต้องชนะกราฟสุ่มที่ degree ใกล้กันและกราฟ category และชนะเฉพาะวันที่มีคนถูกบังคับขาย**

- **ที่มา:** [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md), tools/idea_graph_toy.py, I-078
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตัวจุดชนวน, ข้อขัดแย้งเป็นการทดสอบ
- **คำถาม:** Q3, Q4, Q1
- **กลไกที่สมมติ:** การ์ด asif1424 ตั้งกราฟสุ่มที่ degree ใกล้กันและกราฟ sector เป็นกลุ่มควบคุม แล้วไม่พบว่ากราฟ correlation ช่วยเกิน feature ของหุ้นเอง กราฟผู้ถือของ idea_graph_toy.py มาจากคน ไม่ใช่จากราคา กลไกที่สมมติใน I-078 คือผู้ถือร่วมถูกบังคับขายพร้อมกันในวันที่มีการบังคับปิดสถานะ ถ้ากลไกนี้จริง ข้อมูลของกราฟผู้ถืออยู่ในวันที่มีคนถูกบังคับ ไม่ได้กระจายทุกวัน การทดสอบแบบเฉลี่ยทุกวันจึงอาจกลบผล การใช้ protocol ของการ์ด asif1424 แต่แยกวันทำให้เห็นว่าข้อมูลของกราฟอยู่ตรงไหน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ liquidation สูง ค่าเฉลี่ยเพื่อนบ้านบนกราฟผู้ถือทำนายผลตอบแทน 2–15 วันได้มากกว่าบนกราฟสุ่ม degree เดียวกันและกราฟ category ของ CoinGecko
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ในวันปกติ กราฟผู้ถือไม่ชนะกราฟสุ่ม ซึ่งตรงกับผลของการ์ด asif1424 ถ้าข้อได้เปรียบมาจากความจุของโมเดลหรือความคล้ายทั่วไป ข้อได้เปรียบควรเห็นทุกวัน
  3. ในวัน liquidation สูง เครื่องหมายของสัญญาณเป็นการกลับตัว
- **ทดสอบเล็กสุด:** บน 24 เหรียญของ idea_graph_toy.py สร้างกราฟสุ่มที่ degree ตรงกัน 100 ชุด คำนวณสัญญาณเพื่อนบ้านแบบเฉลี่ยด้วยมือบนกราฟจริง กราฟสุ่ม และกราฟ category แล้วเทียบ IC แยกวัน liquidation สูงกับวันปกติ ใช้ Newey–West และนับจำนวนการเปรียบเทียบแบบที่การ์ดทำ
- **ข้อมูลที่ต้องใช้:** holder snapshot ที่ repo มีอยู่ (ฟรี) · category และราคาจาก CoinGecko (ฟรี) · liquidation รวมรายวันจาก public API ของ exchange (ฟรีบางส่วน)
- **คำถามตอนทดสอบ:**
  - 24 เหรียญกับข้อมูลไม่กี่ปีให้วัน liquidation สูงกี่วัน พอให้ Newey–West มีพลังไหม (ที่มา: ผู้ช่วย)
  - การ์ด asif1424 ใช้สมาชิก S&P 500 ปัจจุบันซึ่งเกิด survivorship 24 เหรียญใน idea_graph_toy.py เลือกจากรายชื่อวันนี้เหมือนกันไหม และจะรวมเหรียญที่ตายไปแล้วอย่างไร (ที่มา: การ์ด asif1424 หัวข้อทำที่ไหน)
  - เกณฑ์แบ่งวันตาม liquidation ต้องเขียนไว้ใน result.md ก่อนรันเพื่อกันการเลือกหลังเห็นผล เกณฑ์ไหนที่ไม่ขึ้นกับผลตอบแทนที่จะวัด (ที่มา: ขั้น 4 ของ idea-lab)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-asif1424-stockgraphs-null.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-153

**เส้นที่กราฟราคามองไม่เห็น: ใช้เฉพาะเส้นในกราฟผู้ถือหรือกราฟข้อความที่ไม่อยู่ใน top-10 correlation เพราะส่วนที่ซ้อนกับราคาอาจไม่มีข้อมูลเพิ่ม**

- **ที่มา:** [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md), tools/idea_graph_toy.py
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ข้อมูลเดิม กลไกใหม่, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** การ์ด asif1424 ทดสอบแค่กราฟที่สร้างจาก correlation ของราคา ซึ่งเป็นข้อมูลที่ราคาสะท้อนแล้วตามนิยาม ถ้าสองเหรียญขยับด้วยกันอยู่แล้ว คนในตลาดเห็นและซื้อขายตามความสัมพันธ์นั้นแล้ว เส้นที่มาจากคนถือร่วมหรือธุรกิจที่ผูกกันแต่ราคายังไม่ขยับด้วยกันคือความสัมพันธ์ที่ตลาดยังไม่ได้ใช้ เมื่อเหตุการณ์ที่ทำให้ความสัมพันธ์นี้มีผลเกิดขึ้น เช่น ผู้ถือร่วมถูกบังคับขาย ราคาของสองเหรียญจะเริ่มขยับด้วยกัน และคนที่ใช้แต่กราฟราคาเห็นช้า
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัญญาณเพื่อนบ้านจากเส้นที่อยู่ในกราฟผู้ถือแต่ไม่อยู่ในกราฟ correlation ทำนายผลตอบแทน 2–15 วันได้ ขณะที่เส้นที่อยู่ในทั้งสองกราฟไม่ช่วยเกิน feature ของเหรียญเอง
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: correlation ของคู่ที่เชื่อมเฉพาะในกราฟผู้ถือเพิ่มขึ้นในเดือนถัดไปมากกว่าคู่สุ่ม แปลว่าตลาดค้นพบความสัมพันธ์ทีหลัง ถ้าเส้นเหล่านี้เป็นแค่ noise ไม่ควรมีแนวโน้มนี้
  3. สัดส่วนเส้นที่ไม่ซ้อนกับ correlation ลดลงเรื่อยๆ ในเหรียญที่มีคนสนใจมาก
- **ทดสอบเล็กสุด:** บนกราฟ holder-PPMI และกราฟข้อความของ idea_graph_toy.py แยกเส้นเป็นกลุ่มที่อยู่ในกราฟ correlation 252 วัน กลุ่มที่ไม่อยู่ และกราฟสุ่ม คำนวณสัญญาณเพื่อนบ้านของแต่ละกลุ่มรายเดือน แล้วดู IC และการเปลี่ยนของ correlation ในเดือนถัดไป
- **ข้อมูลที่ต้องใช้:** holder snapshot และคำอธิบายเหรียญที่ repo มีอยู่ (ฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - กราฟ correlation 252 วันต้องใช้ราคาย้อนหลังหนึ่งปี เหรียญที่อายุน้อยกว่านั้นจะจัดอย่างไร (ที่มา: การ์ด asif1424 หัวข้อกราฟ)
  - การเพิ่มขึ้นของ correlation ในเดือนถัดไปอาจเป็นการกลับสู่ค่าเฉลี่ยของคู่ที่ correlation ต่ำ ต้องเทียบกับคู่ที่ correlation เริ่มต้นใกล้กันไหม (ที่มา: ผู้ช่วย)
  - กราฟข้อความกับกราฟผู้ถือให้เส้นที่ไม่ซ้อนกับราคาต่างกันไหม และควรทดสอบแยกกันตามแบบ HATS ไหม (ที่มา: การ์ด HATS เรื่องทดสอบทีละชนิด)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-asif1424-stockgraphs-null.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-154

**กราฟผู้ถือทายความผันผวน ไม่ใช่ทิศ: ใช้ความผันผวนของเพื่อนบ้านเป็นตัวกรองไม้ของกลยุทธ์อื่นในช่วงที่ผู้ถือร่วมกำลังถูกบังคับขาย**

- **ที่มา:** [StockGraphs — Do stock networks help? A leakage-free evaluation of graph neural networks for cross-sectional return and volatility prediction](papers/cards/2026-asif1424-stockgraphs-null.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** การ์ด asif1424 ทดสอบสองโจทย์ คือผลตอบแทนและ realized volatility 20 วันถัดไป ข้อสรุปหลักพูดถึงผลตอบแทน ในตลาด crypto ผู้ถือร่วมที่ใช้เงินกู้เมื่อโดน margin call ในเหรียญหนึ่งต้องขายหรือปิดสถานะในเหรียญอื่น ทิศของราคาหลังจากนั้นขึ้นกับว่าใครรับซื้อจึงทายยาก แต่ความผันผวนที่เพิ่มในเพื่อนบ้านคาดได้ ผู้ใช้ไม่ต้องเทรดความผันผวนตรง แค่ใช้เป็นตัวกรองว่าไม่ควรเปิดไม้ของกลยุทธ์อื่น เช่น pairs หรือ mean reversion ในเหรียญที่เพื่อนบ้านกำลังผันผวน ซึ่งตรงกับส่วนการกรองไม้ใน Q4 และย่อกรอบเวลาจาก 20 วันเหลือ 1–5 วัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ความผันผวน 5 วันล่าสุดของเพื่อนบ้านบนกราฟผู้ถือทำนาย realized volatility 1–5 วันถัดไปของเหรียญ หลังคุมความผันผวนของเหรียญเองและของ BTC
  2. คำทำนายที่คำอธิบายอื่นไม่ทำนาย: ส่วนที่เพิ่มจากเพื่อนบ้านแรงกว่าบนกราฟผู้ถือเมื่อเทียบกับกราฟ category และกราฟสุ่ม และแรงที่สุดเมื่อ funding rate ของเพื่อนบ้านสูงผิดปกติ ถ้าเป็นแค่ความผันผวนของทั้งตลาด ชนิดของกราฟไม่ควรสำคัญ
  3. ไม้ mean reversion ที่ถูกกรองออกด้วยเกณฑ์นี้มีผลขาดทุนเฉลี่ยมากกว่าไม้ที่ผ่านเกณฑ์
- **ทดสอบเล็กสุด:** บน 24 เหรียญ ทำ regression ของ log realized volatility 5 วันถัดไปบนความผันผวนของเหรียญเองและค่าเฉลี่ยเพื่อนบ้านในสามกราฟ คือผู้ถือ category และสุ่ม แล้วจำลองการกรองไม้ของกฎ mean reversion ง่ายหนึ่งกฎ
- **ข้อมูลที่ต้องใช้:** holder snapshot (ฟรี) · ราคารายวันหรือรายชั่วโมงจาก public API ของ exchange (ฟรี) · funding rate จาก public API ของ exchange (ฟรี)
- **คำถามตอนทดสอบ:**
  - ความผันผวนต่อเนื่องสูงมาก ส่วนที่เพื่อนบ้านเพิ่มอาจเป็นแค่การประมาณความผันผวนของตัวเองที่ดีขึ้นจากข้อมูลมากขึ้น จะแยกอย่างไร (ที่มา: ผู้ช่วย)
  - การ์ด asif1424 รายงานผลโจทย์ความผันผวนว่าอย่างไร ควรอ่านในขั้นตรวจ (ที่มา: การ์ด asif1424 หัวข้อโจทย์ V)
  - การกรองไม้ลดจำนวนไม้ ผลที่ดีขึ้นมาจากตัวกรองหรือจากไม้ที่น้อยลง ต้องเทียบกับการตัดไม้แบบสุ่มจำนวนเท่ากันไหม (ที่มา: ผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-asif1424-stockgraphs-null.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย)
- **บทเรียนและไอเดียลูก:** –

### I-155

**γ ขาเข้ารายเหรียญ: เมื่อการโอนของเหรียญหนึ่งไหลเข้าหา address ไม่กี่ใบ คือแรงขายที่ต่อคิวเข้า exchange**

- **ที่มา:** [ERC20 Transactions over Ethereum Blockchain: Network Analysis and Predictions](papers/cards/2020-somin-erc20-network.md)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Somin et al. รวมทุก token เป็นกราฟเดียวและวัดแค่รูปร่างของเครือข่าย ไอเดียนี้แยกกราฟตามเหรียญ แล้วอ่าน γ ขาเข้าเป็นภาพของคนที่กำลังจะขาย เมื่อ wallet จำนวนมากโอนเหรียญเดียวกันเข้า address ไม่กี่ใบ ซึ่งส่วนใหญ่คือ wallet ของ exchange หางของ in-degree จะหนาขึ้นและ γ ขาเข้าจะลดลง คนที่โอนเข้าคือผู้ถือที่เพิ่งได้เหรียญจาก unlock หรือ airdrop หรือคนที่ถูกเรียกหลักประกัน พวกเขาโอนก่อนขายหนึ่งถึงหลายวัน การขายจึงทยอยเกิดหลังการโอน คนที่ดูแต่ราคาเห็นแรงขายช้ากว่าคนที่ดูกราฟ แรงนี้หมดเมื่อคิวโอนเข้าหมด ราคาจึงอาจกลับบางส่วนหลังจากนั้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัปดาห์ที่ γ ขาเข้าของเหรียญลดลงแรงเทียบกับค่าเฉลี่ย 8 สัปดาห์ก่อนหน้า ตามด้วยผลตอบแทนส่วนเกินติดลบเทียบกับตลาดในช่วง 2–10 วันถัดไป
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลในข้อแรกอยู่เฉพาะเมื่อ address ศูนย์กลางที่รับโอนมีป้าย exchange บน Etherscan ถ้า address ศูนย์กลางเป็น DEX pool หรือ staking contract ผลไม่ควรเห็น คำอธิบายแบบ "กิจกรรมเยอะคือความสนใจ" ทำนายว่าป้ายของ address ไม่มีผล
  3. เมื่อ γ ขาเข้ากลับสู่ระดับเดิม ราคาที่ลงไปกลับขึ้นบางส่วนภายในหนึ่งถึงสองสัปดาห์
- **ทดสอบเล็กสุด:** เลือก 20 เหรียญ ERC-20 ที่ผู้ใช้มีรายชื่อผู้ถืออยู่แล้ว ดึงการโอนย้อนหลัง 6 เดือน สร้างกราฟการโอนรายสัปดาห์ต่อเหรียญ แล้ว fit γ ขาเข้าแบบเดียวกับ Somin et al. คือแบ่ง degree เป็น 20 ช่องแบบ log แล้วใช้ OLS จากนั้นทำ event study ผลตอบแทนส่วนเกิน 1–10 วันหลังสัปดาห์ที่ γ ลดแรงที่สุด 10% แยกตามป้ายของ address ศูนย์กลาง ยังไม่สร้างกลยุทธ์
- **ข้อมูลที่ต้องใช้:** การโอน ERC-20 รายเหรียญจาก Etherscan API (ฟรี มีเพดานจำนวนครั้ง) หรือ Blockscout (ฟรี ไม่ต้องใช้ key) · ป้าย address จากหน้าเว็บ Etherscan (ฟรี ดูทีละหน้า) · ราคารายวันจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Somin et al. ใช้ข้อมูลถึงมิถุนายน 2018 และรวมทุก token ในกราฟเดียว เมื่อแยกต่อเหรียญ จำนวน wallet ต่อสัปดาห์ของเหรียญเล็กพอให้ fit power law ได้ไหม (ที่มา: การ์ด Somin Section 3.1 และ Section 4)
  - exchange ให้ลูกค้าฝากเข้า deposit address แยกรายคนแล้วค่อยรวบเข้า hot wallet การโอนเข้าจึงไปหา address ใหม่จำนวนมากก่อนรวม γ ที่วัดได้สะท้อนการฝากเข้า exchange จริงไหม หรือต้องตามไปอีกหนึ่งชั้น (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจกับข้อมูล)
  - ตัวเลข exchange netflow ที่สาย on-chain analytics ติดตามอยู่แล้วให้ผลเดียวกันไหม ถ้าเท่ากัน γ เพิ่มอะไรนอกเหนือจาก netflow (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-somin-erc20-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-156

**นาฬิกาของ airdrop farmer: γ ขาออกดิ่งวันแจก แล้วดีดกลับเมื่อ farmer ขายเสร็จ ใช้เวลาดีดกลับบอกจุดหมดแรงขาย**

- **ที่มา:** [ERC20 Transactions over Ethereum Blockchain: Network Analysis and Predictions](papers/cards/2020-somin-erc20-network.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2
- **กลไกที่สมมติ:** Somin et al. พบว่า γ ของทั้งเครือข่ายแกว่งแล้วกลับเข้าสมดุลแบบสปริงหน่วงในกรอบเป็นปี ไอเดียนี้ย่อกรอบเวลาลงเหลือรายวัน และดูเฉพาะช่วงหลังเหตุการณ์ที่มีคนถูกบังคับขาย วันที่โปรเจกต์แจก airdrop มี contract ไม่กี่ตัวส่งเหรียญให้ wallet จำนวนมาก γ ขาออกของกราฟเหรียญนั้นจึงดิ่ง farmer ที่ถือหลาย wallet ไม่ได้อยากถือเหรียญ จึงรวมเหรียญเข้า wallet หลักแล้วส่งเข้า exchange ภายในไม่กี่วัน รูปร่างกราฟจึงกลับเข้าสมดุลเมื่อ farmer ขายเสร็จ คนที่ซื้อตามราคาไม่รู้ว่าแรงขายเหลืออีกเท่าไร แต่กราฟบอกได้ว่าการรวมเหรียญจบหรือยัง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ราคาของเหรียญที่เพิ่งแจก airdrop ทำจุดต่ำใกล้วันที่ γ ขาออกและขาเข้ากลับสู่ระดับก่อนแจก มากกว่าใกล้วันที่นับจากวันแจกแบบตายตัว
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: airdrop ที่ผู้รับส่วนใหญ่เป็น wallet อายุน้อยที่ได้ค่าแก๊สจากแหล่งเดียวกัน (กลุ่ม farmer) มีเวลาดีดกลับของ γ สั้นกว่าและราคาลงแรงกว่าในสัปดาห์แรก เมื่อมูลค่า airdrop เท่ากัน คำอธิบายแบบ "ขายข่าว" ไม่ได้แยกตามชนิดของผู้รับ
  3. หลังจุดที่ γ กลับเข้าสมดุล ผลตอบแทน 5–15 วันถัดไปไม่ติดลบต่อเมื่อเทียบกับตลาด
- **ทดสอบเล็กสุด:** เลือก airdrop บน Ethereum หรือ Arbitrum 8–10 ครั้งในสองปีหลัง ดึงการโอนของเหรียญ 30 วันหลังวันแจก คำนวณ γ ขาออกและขาเข้ารายวันด้วยหน้าต่าง 3 วัน หาวันที่ γ กลับเข้าช่วงของ 3 วันก่อนแจก แล้ววางราคาเทียบกับวันนั้นและนับว่าจุดต่ำของราคาอยู่ห่างกี่วัน
- **ข้อมูลที่ต้องใช้:** การโอนจาก Etherscan หรือ Arbiscan API (ฟรี มีเพดาน) หรือ dashboard airdrop สาธารณะบน Dune (ฟรีสำหรับดู) · วันแจกและ contract ของ airdrop จากประกาศของโปรเจกต์ · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - ในงานของ Somin et al. แบบจำลองสปริงใช้กับทั้งเครือข่ายในกรอบเป็นปี ในกรอบไม่กี่วันของเหรียญเดียว γ แกว่งแบบเดียวกันไหม หรือแค่กลับเข้าที่โดยไม่แกว่ง (ที่มา: การ์ด Somin สมการ 3)
  - airdrop หลายตัวเปิดซื้อขายบน exchange พร้อมวันแจก และ farmer บางส่วน claim ผ่าน exchange โดยตรง แรงขายส่วนนี้จะไม่ปรากฏในกราฟบน chain ใช่ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - มี airdrop ที่ข้อมูลพอกี่ครั้ง และการเลือกเฉพาะ airdrop ที่เป็นข่าวมีผลต่อคำตอบไหม (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-somin-erc20-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-157

**γ ของทั้งเครือข่ายเป็นมาตรวัดว่ารายย่อยโอนกันเองหรือโอนผ่าน hub: ใช้บอกช่วงที่เหรียญเล็กชนะ BTC**

- **ที่มา:** [ERC20 Transactions over Ethereum Blockchain: Network Analysis and Predictions](papers/cards/2020-somin-erc20-network.md), [Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks](papers/cards/2025-mukhia-eoa-contract-scaling.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, สลับตลาด
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Somin et al. พยากรณ์ γ ได้ล่วงหน้าแต่ไม่ได้ต่อกับราคา ไอเดียนี้อ่าน γ เป็นภาพของคนในเครือข่าย ช่วงที่การโอนส่วนใหญ่ผ่าน hub คือ exchange และ contract ใหญ่ หางของ degree หนาและ γ ต่ำ ช่วงที่รายย่อยเข้ามาซื้อขายบน DEX และโอนให้กันเองมาก การกระจายของ degree แคบลงและ γ สูงขึ้น เงินของรายย่อยที่เข้ามาตรงบน chain ไหลไปหาเหรียญเล็กที่ไม่มีบน exchange ใหญ่ก่อน คนที่ดูแค่ราคา BTC เห็นช่วงนี้ช้ากว่า เมื่อรายย่อยหมดแรงซื้อ γ จะเริ่มกลับลง ไอเดียนี้ย้ายจาก Ethereum ปี 2016–2018 ไปยัง chain ที่รายย่อยใช้ตอนนี้ เช่น Base หรือ Solana
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัปดาห์ที่ γ ของทั้ง chain ขึ้นเร็วกว่าแนวโน้มที่แบบจำลองสปริงพยากรณ์ ตามด้วยตะกร้าเหรียญเล็กบน chain นั้นที่ชนะ BTC ในสองสัปดาห์ถัดไป
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลในข้อแรกยังอยู่หลังคุมจำนวนรายการและจำนวน active address แล้ว ถ้าเป็นแค่ "กิจกรรมมากขึ้น" ตัวนับจะอธิบายได้หมดและรูปร่างของเครือข่ายไม่เพิ่มอะไร
  3. ช่วงที่ γ เบี่ยงจากค่าที่แบบจำลองสปริงพยากรณ์มาก ตามด้วยการกลับของส่วนต่างระหว่างตะกร้าเหรียญเล็กกับ BTC
- **ทดสอบเล็กสุด:** ใช้ Dune query ดึงจำนวนผู้ส่งและผู้รับต่อ address บน Base รายสัปดาห์ 2 ปี คำนวณ γ ขาเข้าและขาออก แล้วหา correlation ระหว่างการเปลี่ยนของ γ สัปดาห์นี้กับส่วนต่างผลตอบแทนของตะกร้าเหรียญเล็กบน Base เทียบ BTC ในสัปดาห์หน้า เทียบกับ correlation ที่ได้จากจำนวน active address อย่างเดียว
- **ข้อมูลที่ต้องใช้:** การโอนทั้ง chain รายสัปดาห์จาก Dune (บัญชีฟรีรัน query ได้ภายในโควตา) · ราคาเหรียญเล็กบน chain จาก CoinGecko on-chain DEX API (ฟรี มีเพดาน) · ราคา BTC จาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - งานของ Somin et al. ใช้ช่วงที่ ERC-20 เพิ่งเกิด γ ช่วงนั้นอาจแกว่งเพราะเครือข่ายกำลังโต บน chain ที่โตแล้ว γ ยังเคลื่อนมากพอให้เห็นอะไรไหม (ที่มา: การ์ด Somin ทำที่ไหน)
  - bot ของ MEV และ airdrop farmer สร้างการโอนจำนวนมากบน L2 ต้องกรอง address ชนิดไหนออกก่อนคำนวณ γ และผลเปลี่ยนไหมเมื่อกรอง (ที่มา: Mukhia et al. 2025 แยก EOA กับ contract ก่อนวัด)
  - สัปดาห์ละหนึ่งจุดในสองปีได้ราว 100 จุด พอให้แยกจาก noise ไหม (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2020-somin-erc20-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-158

**เหรียญไหลออกจาก vesting และ claim contract สู่ EOA: นับถอยหลังแรงขายจาก unlock ที่ปฏิทินไม่ได้บอก**

- **ที่มา:** [Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks](papers/cards/2025-mukhia-eoa-contract-scaling.md), I-091 (ตารางปลดล็อกที่อยู่แค่ใน docs)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Mukhia et al. แยกการโอนเป็นสี่ชนิดเพื่อดูสถิติ และไม่ได้ต่อกับราคา ไอเดียนี้ใช้ชนิด SC–EOA อ่านว่าใครเพิ่งได้เหรียญที่ขายได้ เมื่อ vesting contract หรือ claim contract ปล่อยเหรียญให้ทีม นักลงทุนต้นทาง หรือผู้รับ airdrop เหรียญจะไหลจาก contract ไปหา EOA คนเหล่านี้มีเหตุให้ขายที่ไม่เกี่ยวกับราคา เช่น กองทุนต้องคืนเงินให้ LP และทีมต้องจ่ายค่าใช้จ่าย จาก EOA เหรียญจะไหลต่อไป exchange ในหนึ่งถึงหลายวัน ปฏิทิน unlock สาธารณะครอบคลุมแค่บางเหรียญและบอกแค่วันที่ แต่ข้อมูลบน chain บอกว่าเหรียญถึงมือคนจริงเมื่อไรและเริ่มไหลต่อหรือยัง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. วันที่การโอน SC–EOA จาก contract ที่ไม่ใช่ DEX ของเหรียญหนึ่งพุ่งเกินค่าปกติ ตามด้วยการโอนจาก EOA ไป deposit address ของ exchange ที่สูงขึ้นใน 1–5 วัน และผลตอบแทนส่วนเกินติดลบใน 2–10 วัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: SC–EOA ที่มาจาก DEX router ซึ่งคือการซื้อ ไม่ตามด้วยผลตอบแทนติดลบ ถ้าเป็นแค่ "กิจกรรมเพิ่ม" ทั้งสองแบบควรให้ผลเหมือนกัน
  3. เหรียญที่ EOA ผู้รับถือไว้นานโดยไม่ส่งต่อ ไม่มีผลตอบแทนติดลบตามมา
- **ทดสอบเล็กสุด:** เลือก 15 เหรียญที่มีเหตุการณ์ unlock หรือ claim ในปีที่ผ่านมา ดึงการโอน 30 วันรอบเหตุการณ์ ระบุว่าผู้ส่งเป็น contract หรือ EOA ด้วย Etherscan แยก contract ที่เป็น DEX ออกด้วยป้ายชื่อ แล้ววาดสามเส้นรายวัน คือ SC–EOA จาก contract ที่ไม่ใช่ DEX การโอนจาก EOA ไป exchange และราคา นับว่ากี่เหตุการณ์ที่เส้นที่สองตามเส้นแรก
- **ข้อมูลที่ต้องใช้:** การโอนรายเหรียญและสถานะ contract ของ address จาก Etherscan API (ฟรี มีเพดาน) · ป้าย exchange และ DEX จากหน้า Etherscan (ฟรี) · ปฏิทิน unlock บางส่วนจาก DefiLlama (ต้องตรวจว่าเข้าผ่าน API ฟรีได้ไหม) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Mukhia et al. ใช้ข้อมูลปี 2017–2018 ก่อนมี vesting contract แบบปัจจุบัน ในข้อมูลตอนนี้ SC–EOA ถูกครองด้วย DEX router จนสัญญาณจาก vesting มองไม่เห็นไหม (ที่มา: การ์ด Mukhia Table 1)
  - ทีมและกองทุนบางรายรับเหรียญแล้วส่งให้ OTC desk หรือ market maker โดยไม่ผ่าน deposit address ที่มีป้าย จะตามเส้นทางนี้ได้ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - ข่าว unlock ที่ประกาศล่วงหน้าทำให้ราคาลงไปก่อนวันจริงแล้วไหม ส่วนที่เหลือหลังวัน claim ยังเกินค่าธรรมเนียมของรายย่อยไหม (ที่มา: I-091)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-mukhia-eoa-contract-scaling.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-159

**กิจกรรมเท่ากันแต่คนต่างกัน: เหรียญที่การโอนเพิ่มจาก EOA กับ EOA ไปต่อ ส่วนเหรียญที่การโอนเพิ่มจาก contract กับ contract กลับ**

- **ที่มา:** [Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks](papers/cards/2025-mukhia-eoa-contract-scaling.md), [Dissecting Ethereum Blockchain Analytics: What We Learn from Topology and Geometry of Ethereum Graph](papers/cards/2019-li-ethereum-topology-price.md)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** ตัวชี้วัด on-chain ทั่วไปนับจำนวนรายการรวมทุกชนิด Mukhia et al. แสดงว่าการโอนที่มี EOA เป็นผู้ส่งมีสถิติคงที่ แต่การโอนที่มี contract เกี่ยวข้องเปลี่ยนไปมาและหางหนา ไอเดียนี้ถามว่าคนกลุ่มไหนอยู่เบื้องหลังการเพิ่มของกิจกรรม การโอน EOA–EOA ที่เพิ่มขึ้นคือผู้ถือคนใหม่จำนวนมากรับและส่งเหรียญกันเอง ซึ่งเป็นความต้องการที่ทยอยมา การโอน SC–SC ที่เพิ่มขึ้นคือ bot ของ arbitrage aggregator และ MEV ที่วิ่งรอบ pool ตามความผันผวน โดยไม่มีผู้ถือใหม่ คนที่ดูแค่จำนวนรายการรวม เช่นตัวแปรใน baseline ของ Li et al. เห็นสองแบบเป็นแบบเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เมื่อเรียงเหรียญตามการเพิ่มของรายการรวมในสัปดาห์ แล้วแบ่งตามชนิดที่โตมากที่สุด เหรียญที่การเพิ่มมาจาก EOA–EOA มีผลตอบแทน 5–15 วันถัดไปสูงกว่าเหรียญที่การเพิ่มมาจาก SC–SC
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในกลุ่ม SC–SC ผลตอบแทนถัดไปกลับทิศกับสัปดาห์ที่วัด ส่วนในกลุ่ม EOA–EOA ไปทางเดียวกัน คำอธิบายที่ใช้แค่จำนวนรายการรวมทำนายทิศเดียวกันทั้งสองกลุ่ม
  3. ค่า β ของ Taylor's law ของผู้ส่งที่เพิ่มขึ้นต่างกันระหว่างสองกลุ่มเหรียญ
- **ทดสอบเล็กสุด:** เลือก 40 เหรียญ ERC-20 ดึงการโอนรายวัน 6 เดือนจาก Dune แยกสี่ชนิดด้วยตาราง contract ของ Ethereum คำนวณการเพิ่มรายสัปดาห์ของแต่ละชนิด แล้วจัดสองกลุ่มตามชนิดที่โตมากที่สุด ดูผลตอบแทนส่วนเกิน 5 และ 15 วันถัดไป เทียบกับการเรียงด้วยจำนวนรายการรวม
- **ข้อมูลที่ต้องใช้:** การโอน ERC-20 พร้อมสถานะ contract จาก Dune (ฟรีภายในโควตา) หรือ Etherscan (ฟรี มีเพดาน) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Mukhia et al. วัดสามช่วงช่วงละสามเดือนในปี 2017–2018 ความคงที่ของ EOA–EOA ยังเห็นในข้อมูลปัจจุบันที่มี smart wallet และ account abstraction ซึ่งทำให้ผู้ใช้จริงกลายเป็น contract ไหม (ที่มา: การ์ด Mukhia ทำที่ไหน)
  - Li et al. (2019) ใช้จำนวนเส้นและจำนวน node เป็น baseline M1 การแยกชนิดเพิ่มอะไรจาก baseline นั้น (ที่มา: การ์ด Li Table 1)
  - wallet ของ exchange เป็น EOA ทำให้การถอนจาก exchange นับเป็น EOA–EOA จะแยกส่วนนี้ออกอย่างไร (ที่มา: Coquide et al. 2024 ใช้ป้ายของ explorer แยก exchange ออก)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-mukhia-eoa-contract-scaling.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-160

**ผู้ส่งที่ส่งซ้ำหาคู่เดิม: จับ market maker ที่ได้เหรียญยืมจากโปรเจกต์ขณะเติมสต็อกเข้า exchange**

- **ที่มา:** [Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks](papers/cards/2025-mukhia-eoa-contract-scaling.md), [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Mukhia et al. วัดความสัมพันธ์ V ~ N^α ระหว่างจำนวนครั้งที่ส่งกับจำนวนผู้รับไม่ซ้ำ ผู้ส่งที่ α สูงคือคนที่ส่งซ้ำหาคู่เดิมถี่ ๆ ในตลาดคริปโต รูปแบบนี้ตรงกับ market maker ที่ได้เหรียญจากโปรเจกต์ผ่านสัญญายืมหรือ option แล้วเติมสต็อกเข้า exchange ไม่กี่แห่งเป็นระยะ ส่วน α ต่ำคือผู้แจกที่ส่งครั้งเดียวหาคนจำนวนมาก ไอเดียนี้เข้าดูเฉพาะช่วงหลัง listing ใหม่หรือหลังวัน unlock เมื่อ wallet ที่ α สูงเริ่มส่งเหรียญเข้า exchange ถี่ขึ้น แปลว่ามีเหรียญถูกเตรียมไว้ขาย สัญญาของ market maker มักมีวันครบกำหนดและราคา strike ที่ทำให้เขาขายเมื่อราคาเกินระดับหนึ่ง คนที่ดูราคาเห็นแค่แรงขายที่ทยอยออก
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัปดาห์ที่ผู้ส่ง α สูงส่งเหรียญเข้า deposit address ของ exchange มากกว่าสองเท่าของค่าปกติ ตามด้วยผลตอบแทนส่วนเกินติดลบใน 3–15 วัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลแรงกว่าเมื่อเหรียญเพิ่งผ่าน listing ใหม่ภายใน 60 วัน และเมื่อผู้ส่งมีป้าย market maker บน explorer ถ้าเป็นแค่การฝากของรายย่อยทั่วไป ชนิดของผู้ส่งไม่ควรมีผล
- **ทดสอบเล็กสุด:** เลือก 10 เหรียญที่ listing บน Binance หรือ Upbit ในปีที่ผ่านมา ดึงการโอน 60 วันหลัง listing คำนวณ α ของผู้ส่ง 100 อันดับแรก เลือกผู้ส่งที่ α สูงสุด 10 ราย ดูป้ายบน Etherscan หรือ Arkham แล้ววาดปริมาณที่เขาส่งเข้า exchange รายวันคู่กับราคา
- **ข้อมูลที่ต้องใช้:** การโอนจาก Etherscan API (ฟรี มีเพดาน) · ป้ายชื่อจาก Etherscan และ Arkham (ดูทางเว็บฟรี ยังไม่ได้ตรวจเงื่อนไข API) · วัน listing จากประกาศของ exchange (ฟรี) · ราคาจาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - ใน Mukhia et al. α ถูก fit กับผู้ส่งทุกรายรวมกัน α ราย address ที่มีจำนวนครั้งไม่มากจะประมาณได้มั่นคงพอไหม (ที่มา: การ์ด Mukhia สมการ 1–2)
  - market maker ใช้ wallet หลายใบและหมุนเปลี่ยน จะรวม wallet เป็น entity ได้แค่ไหนด้วยป้ายจาก explorer อย่างเดียว (ที่มา: การ์ด Coquide ได้ป้ายแค่ 5.26% ของ address)
  - การเติมสต็อกอาจเป็นการเตรียมขายฝั่งเดียวหรือเตรียมวาง quote ทั้งสองฝั่งก็ได้ จะแยกสองแบบนี้จากข้อมูลบน chain ได้ไหม (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-mukhia-eoa-contract-scaling.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-161

**ตัด contract ออกก่อนสร้างกราฟการถือร่วม: กราฟ PPMI ของผู้ใช้แยกกลุ่มเหรียญได้ชัดขึ้นและเพื่อนบ้านขยับด้วยกันมากขึ้นไหม**

- **ที่มา:** [Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks](papers/cards/2025-mukhia-eoa-contract-scaling.md), tools/idea_graph_toy.py ของผู้ใช้ (กราฟ holder-PPMI และ tf-idf ของ 24 เหรียญ edge homophily 33% เทียบกับ 13% แบบสุ่ม), I-078 (wallet เป็นตะกร้า), I-084 (LSA บนเมทริกซ์ wallet × เหรียญ)
- **ตัวช่วยคิดที่ใช้:** รวมสองงาน, ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม
- **คำถาม:** Q1, Q4
- **กลไกที่สมมติ:** กราฟการถือร่วมใน tools/idea_graph_toy.py ใช้รายชื่อผู้ถืออันดับต้นที่ปนทั้ง wallet ของคน และ contract อย่าง DEX pool lending vault bridge และ multisig ของ exchange contract เหล่านี้ถือเหรียญแทนคนจำนวนมากและไม่ได้ตัดสินใจขายเอง Mukhia et al. แสดงว่าพฤติกรรมของ EOA กับ contract ต่างกันเป็นระบบ ไอเดียนี้ตัด contract ออกก่อนนับการถือร่วม เส้นที่เหลือจึงมาจากคนหรือกองทุนที่ตัดสินใจเอง ซึ่งเป็นคนที่จะขายพร้อมกันเมื่อถูกเรียกหลักประกัน เส้นที่ถูกตัดทิ้งคือเส้นที่เกิดเพราะเหรียญสองตัวอยู่ใน pool หรือ vault เดียวกัน ซึ่งขยับด้วยกันด้วยเหตุผลอื่น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. edge homophily ของกราฟที่ตัด contract สูงกว่า 33% ที่ได้จากกราฟเดิม
  2. เพื่อนบ้านจากกราฟที่ตัด contract มี residual correlation สูงกว่าเพื่อนบ้านจากกราฟเดิม ในวันที่ BTC ลงแรง
  3. ข้อที่คำอธิบายอื่นไม่ทำนาย: คู่ที่เชื่อมกันเฉพาะในกราฟเดิมเพราะอยู่ใน pool เดียวกัน ขยับด้วยกันในวันปกติแต่ไม่แยกตัวจากตัวเทียบมากขึ้นในวันที่มีการบังคับปิดสถานะ ส่วนคู่ที่เชื่อมกันเฉพาะในกราฟ EOA แยกตัวมากขึ้นในวันแบบนั้น
- **ทดสอบเล็กสุด:** ใช้ไฟล์ผู้ถือ 200 อันดับแรกของ 24 เหรียญที่มีอยู่แล้ว ตรวจว่า address ไหนเป็น contract ด้วย Blockscout หรือ Etherscan สร้าง PPMI สองแบบ คือแบบเดิมและแบบ EOA อย่างเดียว แล้วเทียบ edge homophily และ residual correlation ของเพื่อนบ้านห้าอันดับแรกด้วยราคาชุดเดียวกับการทดสอบ I-078
- **ข้อมูลที่ต้องใช้:** research/data/onchain/holders-ethereum-2026-12-10.csv (มีแล้ว) · สถานะ contract ของ address จาก Blockscout หรือ Etherscan (ฟรี) · ราคาชุดเดียวกับการทดสอบ I-078
- **คำถามตอนทดสอบ:**
  - หลังตัด contract เหลือตะกร้ากี่ใบ ถ้าเหลือน้อยกว่า 350 ใบมาก กราฟยังเสถียรไหม (ที่มา: ประวัติของ I-078)
  - multisig ของกองทุนเป็น contract แต่ตัดสินใจเหมือนคน ควรเก็บไว้ไหม และจะแยกจาก contract ของ protocol อย่างไร (ที่มา: Coquide et al. 2024 ใช้ป้ายแยก fund ออกจาก protocol)
  - I-078 พบว่าผลพึ่งกลุ่ม meme เป็นหลัก การตัด contract เปลี่ยนภาพนี้ไหม (ที่มา: research/tests/I-078/result.md)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2025-mukhia-eoa-contract-scaling.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-162

**กองทุนเปลี่ยนจากผู้สะสมเป็นผู้กระจายในเหรียญเดียว: ใช้ PCTB รายเหรียญของ wallet กองทุนเป็นสัญญาณแรงขายที่ทยอยออกหลายวัน**

- **ที่มา:** [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Coquide et al. ใช้ PageRank และ CheiRank บนเครือข่ายหลาย token ดูว่ากองทุนเป็นผู้สะสมหรือผู้กระจายในแต่ละเหรียญ แต่ไม่ได้ต่อกับราคา กองทุนที่ตัดสินใจลดสถานะในเหรียญหนึ่งไม่ขายทีเดียว เพราะสภาพคล่องบาง จึงแบ่งขายผ่านหลาย exchange และ OTC เป็นวันหรือสัปดาห์ การเปลี่ยนเครื่องหมายของ PCTB รายเหรียญจากสะสมเป็นกระจายเห็นได้ตั้งแต่การโอนชุดแรก ขณะที่แรงขายส่วนใหญ่ยังไม่ออก รายย่อยที่ถือ 2–15 วันอยู่ในกรอบเวลาเดียวกับการขายแบบแบ่งไม้ของกองทุน ไอเดียนี้จึงย่อ snapshot จากรายเดือนเป็นรายวัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันที่ PCTB รายวันของ wallet กองทุนในเหรียญหนึ่งเปลี่ยนจากสะสมเป็นกระจาย เหรียญนั้นมีผลตอบแทนส่วนเกินติดลบต่อเนื่อง 3–15 วัน ไม่ใช่แค่วันเดียว
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลแรงกว่าเมื่อปลายทางของการกระจายเป็น deposit address ของ exchange และอ่อนกว่าเมื่อปลายทางเป็น wallet ของกองทุนอื่น คำอธิบายแบบ "กองทุนรู้ข่าวร้าย" ทำนายผลเท่ากันทั้งสองปลายทาง
- **ทดสอบเล็กสุด:** เลือก wallet ที่ Etherscan ติดป้าย fund 20–30 ใบ ดึงการโอนเข้าออก 1 ปี สร้างเครือข่ายที่ node คือคู่ผู้ใช้กับ token รายวัน คำนวณ PCTB ของกลุ่ม wallet กองทุนต่อเหรียญ หาวันที่เครื่องหมายเปลี่ยนจากสะสมเป็นกระจายในเหรียญที่มีราคาบน CoinGecko แล้วทำ event study 1–15 วัน แยกตามปลายทาง
- **ข้อมูลที่ต้องใช้:** รายชื่อ wallet ป้าย fund จาก Etherscan (ฟรีทางเว็บ) · การโอนจาก Etherscan API หรือ Alchemy Transfer API แบบฟรี (มีเพดาน) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Coquide et al. วิเคราะห์ ego network รอบผู้เล่นที่รู้ชื่อเป็น snapshot รายปี รายเดือน และรายวัน PCTB รายวันของกองทุนเดียวมี noise จากการโอนภายในระหว่าง wallet ของกองทุนเองแค่ไหน (ที่มา: การ์ด Coquide ทำอย่างไรข้อ 5)
  - น้ำหนักเส้นในงานนี้เป็นจำนวนครั้งไม่ใช่มูลค่า กองทุนที่ส่งก้อนใหญ่ครั้งเดียวถูกนับน้อยไปไหม และน้ำหนักตามมูลค่าให้ผลต่างไหม (ที่มา: การ์ด Coquide หน้า 4)
  - บริการ on-chain analytics หลายรายแจ้งเตือนการโอนของกองทุนแบบทันที หลังการแจ้งเตือนเป็นที่นิยม ผลในข้อแรกยังอยู่ไหม (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-coquide-alameda-multitoken.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-163

**กองทุนล้ม: เหรียญที่กองทุนเป็นผู้สะสมรายใหญ่ถูกขายบังคับตามส่วนแบ่ง PageRank ของกองทุน แล้วฟื้นเมื่อการโอนออกจาก wallet ของกองทุนหยุด**

- **ที่มา:** [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md), I-078 (wallet เป็นตะกร้า)
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า, กลับทิศ
- **คำถาม:** Q2
- **กลไกที่สมมติ:** Coquide et al. เห็นว่า Alameda สลับระหว่างสะสมกับกระจายอย่างแรงช่วงล้มละลาย เมื่อกองทุนหรือผู้กู้รายใหญ่มีปัญหา ผู้ให้กู้เรียกหลักประกัน และต่อมาผู้ชำระบัญชีต้องขายทรัพย์สินเพื่อคืนเจ้าหนี้ ทั้งสองกลุ่มขายโดยไม่สนราคา เหรียญที่โดนมากคือเหรียญที่กองทุนเป็น node ใหญ่ในฝั่งสะสม ไม่ใช่เหรียญที่ beta สูง ไอเดียนี้เข้าเทรดเฉพาะวันที่ความเดือดร้อนของกองทุนเป็นข่าว ขาแรกคือหลีกหรือขายเหรียญในชุดที่กองทุนสะสม ขาที่สองกลับทิศเป็นซื้อเมื่อการโอนออกจาก wallet ของกองทุนหรือกองทรัพย์สินหยุด เพราะแรงขายที่ไม่เกี่ยวกับพื้นฐานหมดแล้ว
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในสัปดาห์แรกหลังข่าว ผลตอบแทนส่วนเกินของเหรียญแปรตามส่วนแบ่ง PageRank ของกองทุนในเหรียญนั้น หลังคุม beta และมูลค่าตลาด
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: เมื่อการโอนออกจาก wallet ของกองทุนหยุด เหรียญที่ลงมากกลับขึ้นใน 5–15 วัน ถ้าการลงเป็นการปรับมุมมองต่อพื้นฐานของเหรียญ จะไม่มีการกลับที่ผูกกับวันที่การโอนหยุด
- **ทดสอบเล็กสุด:** ใช้กรณีศึกษาสามถึงสี่กรณี เช่น Alameda (พ.ย. 2022) Three Arrows Capital (มิ.ย. 2022) และ Celsius (มิ.ย.–ก.ค. 2022) ทำรายชื่อเหรียญที่แต่ละรายเป็นผู้สะสมในหกเดือนก่อนเหตุการณ์ด้วย PCTB เทียบผลตอบแทนส่วนเกิน 1–30 วันหลังข่าวกับเหรียญขนาดใกล้กันที่ไม่อยู่ในชุด และหาวันที่การโอนออกจาก wallet หยุด
- **ข้อมูลที่ต้องใช้:** wallet ที่มีป้ายของกองทุนที่ล้มบน Etherscan และ Arkham (ฟรีทางเว็บ) · การโอนจาก Etherscan API (ฟรี มีเพดาน) · ราคาจาก CoinGecko (ฟรี) · วันข่าวจากสื่อ
- **คำถามตอนทดสอบ:**
  - จำนวนกรณีน้อยและกระจุกในปี 2022 ซึ่งทั้งตลาดลง จะแยกผลของกองทุนออกจากตลาดหมีได้แค่ไหน (ที่มา: คำถามของผู้ช่วย)
  - กองทรัพย์สินของ FTX ขายผ่านผู้จัดการลงทุนนอก chain และบางส่วนเป็นเหรียญที่ยังล็อก การโอนบน chain จะบอกวันที่แรงขายหมดได้ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - ในชุดบัญชีของ Coquide et al. มีบัญชีที่ป้ายเป็น Binance Deposit ปนอยู่ในกลุ่ม Alameda ป้ายของ explorer ปนหรือผิดบ่อยแค่ไหน (ที่มา: การ์ด Coquide หน้า 3)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-coquide-alameda-multitoken.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-164

**กองทุนหมุนเงินจากเหรียญหนึ่งไปอีกเหรียญ: เครือข่ายหลาย token เห็นคู่ที่ wallet เดียวกันสะสมตัวหนึ่งขณะกระจายอีกตัว แล้วส่วนต่างกลับเมื่อการหมุนจบ**

- **ที่มา:** [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่, กลับทิศ
- **คำถาม:** Q1, Q2, Q3
- **กลไกที่สมมติ:** เครือข่ายการโอนแบบเดิมรวมทุกเหรียญของ wallet เป็น node เดียว กองทุนที่ขายเหรียญ A ไปซื้อเหรียญ B จึงดูเป็นกลาง Coquide et al. แยก node ตามคู่ผู้ใช้กับ token จึงเห็นว่าบัญชีเดียวสะสมตัวหนึ่งและกระจายอีกตัวพร้อมกัน ไอเดียนี้ใช้โครงเดียวกับกองทุนรวมที่ปรับพอร์ต คือการหมุนเงินดัน B ขึ้นและกด A ลงเกินพื้นฐานชั่วคราว ตามเลนส์ความสัมพันธ์สามแหล่ง ความสัมพันธ์ที่ผูกด้วยคนถือคาดว่าดันเกินแล้วกลับ เมื่อ PCTB ของทั้งสองขากลับใกล้ศูนย์ คือกองทุนหมุนเสร็จ ส่วนต่าง B ลบ A จะกลับบางส่วน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในช่วงที่ wallet กองทุนสะสม B และกระจาย A พร้อมกัน ผลตอบแทนของ B ชนะ A
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: หลังวันที่ PCTB ของทั้งสองขากลับใกล้ศูนย์ ส่วนต่าง B ลบ A กลับทิศใน 5–15 วัน และขนาดการกลับแปรตามขนาดของการหมุน ถ้ากองทุนหมุนเพราะรู้ข่าวพื้นฐาน ส่วนต่างจะไม่กลับ
- **ทดสอบเล็กสุด:** จาก wallet ป้าย fund 20–30 ใบ หาเหตุการณ์ที่ wallet เดียวมี PCTB ฝั่งสะสมในเหรียญหนึ่งและฝั่งกระจายในอีกเหรียญในสัปดาห์เดียวกัน เก็บ 20–40 เหตุการณ์ แล้ววาดส่วนต่างผลตอบแทนของคู่ตั้งแต่เริ่มหมุนจนจบและ 15 วันหลังจบ
- **ข้อมูลที่ต้องใช้:** การโอนของ wallet ป้าย fund จาก Etherscan API (ฟรี มีเพดาน) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การสะสมบน chain อาจเป็นแค่การถอนจาก exchange มาเก็บ ไม่ใช่การซื้อใหม่ จะแยกการซื้อจริงออกจากการย้ายที่เก็บได้ไหม (ที่มา: การ์ด Coquide ใช้จำนวนครั้งไม่ใช่มูลค่า และรวม entity ด้วยป้าย)
  - ขา short ของ A ต้องมี perp หรือยืมได้ ถ้าไม่มี ขา long อย่างเดียวยังเห็นผลไหม (ที่มา: คำถามของผู้ช่วย)
  - เหตุการณ์ที่หาได้มีพอไหมเมื่อจำกัดเฉพาะเหรียญที่มีราคา (ที่มา: การ์ด Coquide กรองเหลือ 835 token)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-coquide-alameda-multitoken.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-165

**market maker ก่อนวัน listing: ปริมาณที่ wallet ป้าย market maker และนักลงทุนต้นทางส่งเข้า exchange ใหม่ก่อนเปิดซื้อขาย บอกขนาดของแรงขายช่วงแรก**

- **ที่มา:** [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md), I-099 (เหรียญที่ exchange เกาหลีเพิ่งรับเข้าซื้อขาย)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **กลไกที่สมมติ:** Coquide et al. ใช้เครือข่ายหลาย token กับ wallet ที่ติดป้าย fund ไอเดียนี้เปลี่ยนกลุ่ม wallet เป็น market maker ที่มีป้ายบน explorer และเปลี่ยนตัวจุดชนวนเป็นวัน listing ใหม่บน exchange ใหญ่ ก่อนวันเปิดซื้อขาย market maker ที่โปรเจกต์ว่าจ้างต้องโอนเหรียญเข้า exchange เพื่อวาง quote ส่วนนักลงทุนต้นทางที่อยากขายก็โอนเข้าเช่นกัน ปริมาณที่ถูกโอนเข้าก่อนวันเปิดคือสต็อกที่พร้อมขายในวันแรก ๆ รายย่อยที่ซื้อตามข่าว listing ไม่เห็นตัวเลขนี้ เมื่อสต็อกขายหมด แรงกดดันก็หยุด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัดส่วนของ supply หมุนเวียนที่ไหลเข้า exchange ใหม่ในสามวันก่อน listing แปรผกผันกับผลตอบแทนจากราคาเปิดวันแรกถึงวันที่ 5–10
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ส่วนที่มาจาก wallet ป้าย market maker ให้ผลอ่อนกว่าส่วนที่มาจาก wallet ของนักลงทุนต้นทาง เพราะ market maker วางทั้งสองฝั่งขณะที่นักลงทุนต้นทางขายฝั่งเดียว ถ้าเป็นแค่ "ขายข่าว" แหล่งที่มาของเหรียญไม่มีผล
- **ทดสอบเล็กสุด:** เลือก 15 listing ใหม่บน Binance หรือ Upbit ในปีที่ผ่านมาของเหรียญ ERC-20 ดึงการโอนเข้า address ที่มีป้ายของ exchange นั้นในเจ็ดวันก่อนเปิด แยกตามป้ายของผู้ส่ง แล้ววางเทียบกับผลตอบแทนวันแรกถึงวันที่ 10
- **ข้อมูลที่ต้องใช้:** ประกาศ listing ของ exchange (ฟรี) · การโอนและป้ายจาก Etherscan (ฟรี) และ Arkham (เว็บฟรี) · ราคารายชั่วโมงหรือรายวันจาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - exchange ใช้ deposit address แยกรายลูกค้าแล้วรวบเข้า hot wallet ป้ายครอบคลุมแค่ hot wallet จะตามการฝากรายลูกค้าได้ไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - I-099 ดูผลต่อเพื่อนบ้านในวัน listing ของ exchange เกาหลี ไอเดียนี้ดูตัวเหรียญเอง ข้อมูลชุดเดียวกันตอบทั้งสองข้อได้ไหม (ที่มา: I-099)
  - เหรียญที่ listing บน chain อื่นต้องใช้ explorer ที่มีป้ายน้อยกว่า ผลจะเปลี่ยนตามความครบของป้ายไหม (ที่มา: การ์ด Coquide ได้ป้าย 5.26% ของ address)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2024-coquide-alameda-multitoken.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-166

**VC ขายพอร์ตพร้อมกัน: วัน unlock ของเหรียญหนึ่งกดเหรียญอื่นที่มี VC ผู้นำรอบเดียวกันและปลดล็อกแล้ว**

- **ที่มา:** [Cryptocurrency co-investment network: token returns reflect investment patterns](papers/cards/2023-mungo-coinvestment-network.md), I-091 (ตารางปลดล็อกที่อยู่แค่ใน docs), Strategy 3 ของคอร์ส (กองทุนที่ถือร่วมถูกไถ่ถอนพร้อมกัน)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน, กลไกเดิม ข้อมูลใหม่
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Mungo et al. พบว่าเหรียญที่มีนักลงทุนร่วมขยับด้วยกันมากกว่าคู่สุ่มในเวลาเดียวกัน ไอเดียนี้ระบุว่านักลงทุนร่วมทำอะไร กองทุน VC มีอายุกองและต้องคืนเงินให้ LP เมื่อเหรียญในพอร์ตปลดล็อก VC ขายเพื่อทำกำไรหรือปรับพอร์ต และหลายครั้งขายเหรียญอื่นในพอร์ตที่ปลดล็อกแล้วไปพร้อมกันเพื่อคุมสัดส่วน คนที่ดูแค่ปฏิทิน unlock เห็นแรงขายเฉพาะเหรียญที่ปลดล็อก ไม่เห็นว่าเหรียญพี่น้องในพอร์ตเดียวกันโดนด้วย แรงนี้หยุดเมื่อ VC ขายถึงสัดส่วนที่ต้องการ ราคาของพี่น้องจึงกลับได้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในสามวันรอบวัน unlock ก้อนใหญ่ของเหรียญ A เหรียญ B ที่มี VC ผู้นำรอบเดียวกันมีผลตอบแทนส่วนเกินติดลบเมื่อเทียบกับเหรียญ category เดียวกันที่ไม่มี VC ร่วม
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ผลในข้อแรกอยู่เฉพาะ B ที่ส่วนของ VC ปลดล็อกแล้ว ถ้าส่วนของ VC ใน B ยังล็อก ผลไม่ควรเห็น คำอธิบายแบบ "ข่าวร่วมของพอร์ต" หรือ "ธีมเดียวกัน" ไม่ขึ้นกับสถานะการล็อก
  3. ส่วนที่ B ลงเกินกลับภายใน 5–15 วัน
- **ทดสอบเล็กสุด:** ดึงรอบระดมทุนจาก DefiLlama raises แทน Crunchbase เลือก VC ที่ลงทุนอย่างน้อย 5 เหรียญที่ซื้อขายได้ ดึงปฏิทิน unlock ของเหรียญเหล่านั้น หา unlock ที่ขนาดเกิน 2% ของ supply หมุนเวียน แล้วทำ event study ของเหรียญพี่น้องในพอร์ต แยกเป็นพี่น้องที่ปลดล็อกแล้วกับที่ยังล็อก
- **ข้อมูลที่ต้องใช้:** รอบระดมทุนและผู้ลงทุนจาก DefiLlama raises (ฟรี) หรือ CryptoRank (เว็บฟรีบางส่วน) · ปฏิทิน unlock จาก DefiLlama หรือ Tokenomist (ต้องตรวจว่าฟรีแค่ไหน) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Mungo et al. ใช้ Crunchbase ที่ต้องเสียเงิน DefiLlama raises ครอบคลุมนักลงทุนครบแค่ไหน และมีแค่ผู้นำรอบหรือทุกราย (ที่มา: การ์ด Mungo ทำที่ไหน)
  - Mungo et al. ทดสอบเฉพาะผลตอบแทนในช่วงเดียวกัน ความสัมพันธ์ที่พบอาจมาจากธีมที่ VC เลือกลงทุนตามกัน ตัวเทียบแบบ SBM ที่ใช้ป้ายประเภทแยกผลนี้ออกได้พอไหม (ที่มา: การ์ด Mungo ทำอย่างไรข้อ 4)
  - VC บางราย hedge ด้วย perp ก่อนวัน unlock แรงขายจึงอาจเกิดใน perp ก่อนวันจริง ควรวัดช่วงก่อนวัน unlock ด้วยไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-mungo-coinvestment-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-167

**จากขยับพร้อมกันเป็นขยับตาม: เพื่อนร่วม VC ทำนายวันถัดไปแบบตามกันหรือแบบกลับตัว ขึ้นกับว่าวันนั้นเป็นวันข่าวหรือวัน unlock**

- **ที่มา:** [Cryptocurrency co-investment network: token returns reflect investment patterns](papers/cards/2023-mungo-coinvestment-network.md), [A Time-Varying Network for Cryptocurrencies](papers/cards/2021-guo-crypto-network-momentum.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Mungo et al. วัดเฉพาะการขยับในช่วงเดียวกัน Guo et al. พบว่าผลตอบแทนของเพื่อนร่วมชุมชนทำนายวันถัดไปแบบตามกัน ส่วนเลนส์ความสัมพันธ์สามแหล่งคาดว่าความสัมพันธ์ที่ผูกด้วยคนถือดันเกินแล้วกลับ สองทางนี้ชี้ต่างกัน และเส้นจาก VC อยู่ตรงกลาง เพราะ VC เป็นทั้งคนโปรโมตและคนขาย ในวันที่ VC ประกาศข่าวหรือโปรโมตพอร์ต ผู้ติดตามซื้อเหรียญพี่น้องตามทีละตัวในหลายวัน จึงตามกัน ในวันที่ VC ขายจาก unlock แรงขายดันเพื่อนลงเกินแล้วกลับ ไอเดียนี้ใช้ชนิดของวันแยกสองกลไกออกจากกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ผลตอบแทนเฉลี่ยของเพื่อนร่วม VC ในวัน t ทำนายผลตอบแทนของเหรียญในวัน t+1 ถึง t+5 ในทิศเดียวกันเมื่อวัน t ไม่มี unlock ในพอร์ต
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: เมื่อวัน t มี unlock ก้อนใหญ่ในพอร์ตของ VC เครื่องหมายของการทำนายกลับเป็นลบ คำอธิบายที่มีกลไกเดียวทำนายเครื่องหมายเดียวทุกวัน
- **ทดสอบเล็กสุด:** สร้างกราฟเหรียญกับเหรียญจาก DefiLlama raises แบบเดียวกับ Mungo et al. ใช้เหรียญที่มีราคา 100–200 ตัว คำนวณสัญญาณผลตอบแทนเฉลี่ยของเพื่อนแบบ Guo et al. แล้ว regress ผลตอบแทน 1–5 วันถัดไปบนสัญญาณ แยกวันที่มีและไม่มี unlock ในพอร์ต
- **ข้อมูลที่ต้องใช้:** DefiLlama raises (ฟรี) · ปฏิทิน unlock จาก DefiLlama หรือ Tokenomist (ต้องตรวจ) · ราคารายวันจาก CoinGecko หรือ exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - Guo et al. ใช้ข้อมูลปี 2016–2018 และถือหนึ่งวัน ผลของเพื่อนร่วมชุมชนยังเห็นในช่วงล่าสุดและในกรอบ 2–15 วันไหม (ที่มา: การ์ด Guo Section 4.2)
  - วันที่มี unlock ในพอร์ตของ VC ใหญ่อาจมีเกือบทุกสัปดาห์ จะแยกวันข่าวกับวัน unlock ได้ชัดแค่ไหน (ที่มา: คำถามของผู้ช่วย)
  - เพื่อนร่วม VC ซ้ำกับเพื่อนใน category เดียวกันแค่ไหน ควรเทียบกับ SBM แบบ Mungo et al. ไหม (ที่มา: การ์ด Mungo ทำอย่างไรข้อ 4)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-mungo-coinvestment-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-168

**คู่ที่ VC เชื่อมแต่ wallet และเอกสารไม่เชื่อม: ขยับด้วยกันหลัง unlock เท่านั้น**

- **ที่มา:** [Cryptocurrency co-investment network: token returns reflect investment patterns](papers/cards/2023-mungo-coinvestment-network.md), tools/idea_graph_toy.py ของผู้ใช้ (กราฟ holder-PPMI และ tf-idf ของ 24 เหรียญ edge homophily 33% เทียบกับ 13% แบบสุ่ม), I-096 (ถือร่วมกับเอกสารคล้าย ทิศต่างกัน)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1
- **กลไกที่สมมติ:** ก่อน unlock เหรียญของ VC ล็อกอยู่ใน contract VC จึงยังขายไม่ได้ เส้นจาก VC ในช่วงนี้มีแค่เรื่องเล่าร่วม หลัง unlock VC กลายเป็นผู้ถือที่ขายได้จริง และเริ่มเป็นคนถือร่วมแบบเดียวกับกองทุนใน 13F ไอเดียนี้ดูเฉพาะคู่ที่กราฟ VC เชื่อมแต่กราฟการถือร่วมจาก wallet และกราฟ tf-idf ของเอกสารใน tools/idea_graph_toy.py ไม่เชื่อม คู่แบบนี้แยกผลของ VC ออกจากผลของผู้ถือรายย่อยร่วมและผลของธีมเดียวกัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่เชื่อมเฉพาะในกราฟ VC มี residual correlation สูงกว่าคู่สุ่มที่ขนาดใกล้กัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: residual correlation ของคู่ในข้อแรกสูงขึ้นหลังจากที่ส่วนของ VC ในทั้งสองเหรียญปลดล็อกแล้ว และต่ำก่อนหน้านั้น ถ้าความสัมพันธ์มาจากธีมหรือการเลือกของ VC ระดับควรเท่ากันทั้งก่อนและหลัง
- **ทดสอบเล็กสุด:** ใช้ 24 เหรียญใน tools/idea_graph_toy.py เพิ่มกราฟที่สามจาก DefiLlama raises หาคู่ที่เชื่อมเฉพาะในกราฟ VC แล้วเทียบ residual correlation รายวันก่อนและหลังวัน cliff ของนักลงทุนต้นทางของทั้งคู่
- **ข้อมูลที่ต้องใช้:** DefiLlama raises (ฟรี) · วัน cliff จากเอกสาร tokenomics หรือ Tokenomist (ต้องตรวจ) · ราคาจาก CoinGecko (ฟรี) · กราฟเดิมจาก tools/idea_graph_toy.py (มีแล้ว)
- **คำถามตอนทดสอบ:**
  - 24 เหรียญอาจมีคู่ที่เชื่อมเฉพาะในกราฟ VC น้อยมาก ต้องขยายจักรวาลไปเท่าไร (ที่มา: คำถามของผู้ช่วย)
  - Mungo et al. พบว่าผลจางลงเมื่อระยะในเครือข่ายห่างขึ้น ควรนับเฉพาะ d = 1 หรือรวม d = 2 ด้วย (ที่มา: การ์ด Mungo ทำอย่างไรข้อ 4)
  - I-096 แยกคู่ตามการถือร่วมกับเอกสาร ไอเดียนี้เพิ่มแกน VC คำตอบของ I-096 เปลี่ยนไหมเมื่อคุมเส้น VC (ที่มา: I-096)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-mungo-coinvestment-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-169

**นักลงทุนร่วมแบบรายย่อย: เหรียญที่ออกผ่าน launchpool รอบใกล้กันมี farmer ชุดเดียวกันเป็นผู้ถือ ขยับด้วยกันช่วงแรกแล้วจางลง**

- **ที่มา:** [Cryptocurrency co-investment network: token returns reflect investment patterns](papers/cards/2023-mungo-coinvestment-network.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, สลับตัวจุดชนวน
- **คำถาม:** Q1, Q2
- **กลไกที่สมมติ:** Mungo et al. ใช้นักลงทุนสถาบันที่ลงทุนร่วมเป็นเส้นเชื่อม ไอเดียนี้เปลี่ยนนักลงทุนร่วมเป็นกลุ่ม farmer ที่ stake เหรียญใน launchpool ของ exchange เดียวกันแล้วได้เหรียญใหม่ทุกรอบ farmer ไม่ได้อยากถือ เขาขายเหรียญที่ได้ภายในไม่กี่วันแล้วหมุนเงินไปรอรอบถัดไป เหรียญที่ออกในรอบใกล้กันจึงถูกขายโดยคนกลุ่มเดียวกันในจังหวะเดียวกัน เมื่อรอบใหม่เปิด farmer อาจขายเหรียญรอบเก่าที่ยังเหลือเพื่อเติมเงิน stake แรงนี้หมดเมื่อ farmer ออกไปจนเหลือแต่ผู้ถือที่ตั้งใจถือ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญจาก launchpool ของ exchange เดียวกันที่ออกห่างกันไม่เกิน 60 วัน มี residual correlation สูงกว่าเหรียญ category เดียวกันที่ออกผ่านช่องทางอื่น ในช่วง 30 วันแรกหลัง listing
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: วันที่ launchpool รอบใหม่เปิดให้ stake เหรียญจากรอบก่อนหน้ามีผลตอบแทนส่วนเกินติดลบ แล้วกลับใน 5–10 วัน ถ้าความสัมพันธ์มาจากธีมของเหรียญ วันเปิดรอบใหม่ไม่ควรมีผล
  3. residual correlation ในข้อแรกลดลงตามอายุของเหรียญหลัง listing
- **ทดสอบเล็กสุด:** รวบรวมรายชื่อเหรียญ launchpool ของ Binance สองปีจากประกาศ ดึงราคารายวัน คำนวณ residual correlation ของคู่ที่ออกห่างกันไม่เกิน 60 วันในช่วง 30 วันแรก เทียบกับคู่ category เดียวกัน และทำ event study รอบวันเปิด stake ของรอบใหม่
- **ข้อมูลที่ต้องใช้:** ประกาศ launchpool ของ exchange (ฟรี) · ราคารายวันจาก exchange public API (ฟรี) · category จาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - เหรียญ launchpool หลายตัวมีตาราง unlock และ market maker ชุดเดียวกัน จะแยกผลของ farmer ออกจากผลของ market maker ได้ไหม (ที่มา: คำถามของผู้ช่วย)
  - ช่วง 30 วันแรกหลัง listing ผันผวนสูงมาก residual correlation จะมั่นคงพอไหมเมื่อจำนวนคู่มีจำกัด (ที่มา: คำถามของผู้ช่วย)
  - Mungo et al. ใช้ Configuration Model คุมผลของเหรียญที่มีนักลงทุนมาก ไอเดียนี้ควรคุมด้วยอะไร เช่นขนาดของรอบ launchpool (ที่มา: การ์ด Mungo ทำอย่างไรข้อ 4)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2023-mungo-coinvestment-network.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-170

**เรือที่จมกลับขึ้น: เหรียญท้องถิ่นของ chain ที่ถูกขายเพื่อย้ายเงินไป chain ที่กำลังร้อน ฟื้นใน 3–10 วันเมื่อความสนใจจางลง**

- **ที่มา:** [One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets](papers/cards/2026-ma-cross-chain-spillover.md)
- **ตัวช่วยคิดที่ใช้:** เปลี่ยนกรอบเวลา, กลับทิศ, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้
- **คำถาม:** Q2, Q3
- **กลไกที่สมมติ:** Ma et al. พบว่าเมื่อ asset บน chain หนึ่งพุ่ง asset บน chain อื่นตกในครึ่งวันเดียวกัน และอธิบายว่าเงินของนักลงทุนมีจำกัด คนบน chain B ขายเหรียญเพื่อ bridge เงินไปซื้อของบน chain A ผู้ขายกลุ่มนี้ไม่ได้ขายเพราะข่าวของเหรียญบน B จึงเป็นแรงขายที่ไม่เกี่ยวกับพื้นฐาน ผู้เขียนแยกตะกร้า local-only ที่ไม่ list ใน CEX และไม่ bridge ไว้แล้วแต่ไม่ได้ใช้ทำนาย เหรียญกลุ่มนี้ไม่มีผู้ซื้อจากที่อื่นมารับ จึงลงลึกกว่า เมื่อความสนใจที่ chain A จางลง เงินบางส่วนกลับมาหรือผู้ซื้อในท้องถิ่นเข้ามารับ ไอเดียนี้ขยายกรอบจากครึ่งวันเป็น 3–10 วันและกลับทิศเป็นซื้อเรือที่จม
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังครึ่งวันที่ chain A พุ่งเกินสองเท่าของส่วนเบี่ยงเบนมาตรฐาน ตะกร้า local-only ของ chain B ที่ตกในช่วงเดียวกันมีผลตอบแทนสูงกว่าช่วงปกติของตัวเองใน 3–10 วันถัดไป
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: การฟื้นใหญ่กว่าในตะกร้า local-only เทียบกับตะกร้าที่ list ใน CEX ของ chain เดียวกัน ถ้าการตกเป็นข่าวร้ายของ chain B ทั้งสองตะกร้าไม่ควรฟื้น
- **ทดสอบเล็กสุด:** สร้างตะกร้าครึ่งวันสามแบบตาม Ma et al. สำหรับ Solana และ Arbitrum จาก CoinGecko on-chain DEX API ช่วงหนึ่งปี หาครึ่งวันที่ chain หนึ่งพุ่งแรง แล้วดูผลตอบแทนสะสม 3–10 วันของตะกร้า local-only และตะกร้าที่ list ใน CEX ของอีก chain
- **ข้อมูลที่ต้องใช้:** ราคาจาก pool ใหญ่สุดผ่าน CoinGecko on-chain DEX API (ฟรี มีเพดาน) · รายชื่อ token และสถานะ CEX จาก CoinGecko API (ฟรี)
- **คำถามตอนทดสอบ:**
  - Ma et al. ทดสอบความสัมพันธ์ในครึ่งวันเดียวกัน ไม่ได้ทดสอบการทำนาย การตกในครึ่งวันนั้นกลับหมดภายในครึ่งวันถัดไปจนไม่เหลือให้ถือ 3–10 วันไหม (ที่มา: การ์ด Ma ทำอะไร)
  - เหรียญ local-only สภาพคล่องบาง spread และ slippage บน DEX กินผลตอบแทนการฟื้นแค่ไหนสำหรับขนาดเงินของผู้ใช้ (ที่มา: คำถามของผู้ช่วย)
  - ช่วงข้อมูลของ Ma et al. คือ 2022–2025 ซึ่งมี memecoin บน Solana เป็นตัวขับสำคัญ ภาพเดียวกันเห็นในปี 2026 ไหม (ที่มา: การ์ด Ma ทำที่ไหน)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-ma-cross-chain-spillover.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-171

**วัดเงินที่ย้ายจริง: net bridge flow และ stablecoin ที่ไหลข้าม chain อธิบายสหสัมพันธ์ติดลบข้าม chain ได้ไหม หรือเป็นความสนใจที่ไม่มีเงินย้าย**

- **ที่มา:** [One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets](papers/cards/2026-ma-cross-chain-spillover.md)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ข้อขัดแย้งเป็นการทดสอบ, ข้อจำกัดเป็นไอเดีย
- **คำถาม:** Q2, Q1
- **กลไกที่สมมติ:** Ma et al. วัดความสนใจทางอ้อมด้วย innovation ของอัตรา staking และผลตอบแทน native token วรรณกรรม contagion ทำนายว่า chain ขยับไปทางเดียวกัน ส่วน Ma et al. ทำนายตรงข้าม ไอเดียนี้วัดตัวละครโดยตรง คือคนที่ bridge เงินออกจาก chain B ไป chain A และคนที่ย้าย stablecoin ข้าม chain ถ้ากลไกแย่งเงินเป็นจริง สหสัมพันธ์ติดลบต้องแรงในช่วงที่มีเงินย้ายจริง ถ้าความสนใจอย่างเดียวพอ เช่นคนแค่ขายบน B แล้วถือเงินสดไว้ สหสัมพันธ์ติดลบจะเห็นแม้ไม่มีการ bridge
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัมประสิทธิ์ข้าม chain ระหว่าง A กับ B ติดลบมากขึ้นในวันที่ net bridge flow จาก B ไป A อยู่ในควินไทล์บน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ทิศของ flow มีผล ถ้าเงินไหลจาก A ไป B สัมประสิทธิ์ไม่ติดลบมากขึ้นแม้ขนาด flow เท่ากัน คำอธิบายแบบ "ความผันผวนรวมสูง" ไม่แยกทิศ
  3. supply ของ stablecoin บน B ที่ลดลงนำหน้าการตกของตะกร้า local-only ของ B
- **ทดสอบเล็กสุด:** ดึง bridge volume รายวันแยกทิศของ Arbitrum Base และ Solana จาก DefiLlama พร้อม supply ของ stablecoin ราย chain ช่วงหนึ่งปี สร้างตะกร้ารายวันแบบ Ma et al. แล้ว regress ผลตอบแทนของ B บนผลตอบแทนของ A โดยมี interaction กับ net flow จาก B ไป A
- **ข้อมูลที่ต้องใช้:** bridge volume และ stablecoin ราย chain จาก DefiLlama (ฟรี) · ราคา DEX จาก CoinGecko on-chain DEX API (ฟรี มีเพดาน)
- **คำถามตอนทดสอบ:**
  - DefiLlama รายงาน bridge volume รายวัน แต่ Ma et al. ใช้ครึ่งวัน ความละเอียดรายวันพอจับกลไกไหม (ที่มา: การ์ด Ma Section 3.1)
  - เงินที่ย้ายผ่าน CEX คือฝากจาก chain B เข้า exchange แล้วถอนไป chain A ไม่ผ่าน bridge จะวัดส่วนนี้อย่างไร (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Ma et al. วัดราคาในหน่วย native token เมื่อแปลงเป็นดอลลาร์เพื่อเทียบกับ flow ที่เป็นดอลลาร์ ผลเปลี่ยนไหม (ที่มา: การ์ด Ma Section 4.1.1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-ma-cross-chain-spillover.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-172

**beta ที่มาจากสูตร pool: เหรียญเล็กที่จับคู่กับ native token พุ่งตาม native token เป็นดอลลาร์ แล้วถูกขายเป็น native ทีละน้อยจนราคาในหน่วย native ลง**

- **ที่มา:** [One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets](papers/cards/2026-ma-cross-chain-spillover.md)
- **ตัวช่วยคิดที่ใช้:** สลับเครื่องมือ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **กลไกที่สมมติ:** Ma et al. วัดราคาในหน่วย native token เพราะ pool บน chain จับคู่กับ native token ส่วนเครื่องมือทั่วไปแสดงราคาเป็นดอลลาร์ สองหน่วยนี้ให้คำตอบต่างกันมากที่สุดในวันที่ native token ขยับแรง ใน pool แบบ TOKEN/SOL เมื่อ SOL ขึ้นเป็นดอลลาร์ อัตรา TOKEN ต่อ SOL ไม่เปลี่ยนจนกว่าจะมีคนซื้อขาย ราคาดอลลาร์ของเหรียญเล็กจึงขึ้นตาม SOL ทันทีโดยไม่มีใครซื้อเหรียญนั้นเลย ผู้ถือที่วัดกำไรเป็นดอลลาร์เห็นกำไรและทยอยขายเหรียญเป็น SOL ขณะที่คนที่จะซื้อเหรียญเล็กเพราะ SOL ขึ้นมีไม่มาก ราคาในหน่วย SOL จึงไหลลงหลายวันจนส่วนที่ขึ้นตามสูตรหายไป เหรียญที่ pool หลักจับคู่กับ USDC ไม่มีกลไกนี้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. หลังวันที่ native token ขึ้นเกิน 8% เหรียญเล็กที่ pool หลักจับคู่กับ native token มีผลตอบแทนในหน่วย native ติดลบใน 2–7 วัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: เหรียญขนาดใกล้กันบน chain เดียวกันที่ pool หลักจับคู่กับ USDC ไม่มีการไหลลงแบบนี้ ถ้าเป็นแค่ "เหรียญเล็กกลับตัวหลังตลาดขึ้น" ชนิดของคู่ใน pool ไม่ควรมีผล
  3. ขนาดของการไหลลงแปรตามสัดส่วนของปริมาณขายเป็น native ใน pool หลังวันนั้น
- **ทดสอบเล็กสุด:** เลือกเหรียญบน Solana 30 ตัวที่ pool หลักจับคู่กับ SOL และ 30 ตัวที่จับคู่กับ USDC จาก CoinGecko on-chain DEX API หาวันที่ SOL ขึ้นแรงในหนึ่งปี แล้วเทียบผลตอบแทน 2–7 วันในหน่วย SOL ของสองกลุ่ม
- **ข้อมูลที่ต้องใช้:** pool หลัก คู่ใน pool และ OHLCV จาก CoinGecko on-chain DEX API (ฟรี มีเพดาน) · ราคา SOL จาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - aggregator และ arbitrage bot ปรับราคาข้าม pool ที่จับคู่ต่างกันอยู่ตลอด สำหรับเหรียญที่มีทั้ง pool SOL และ pool USDC ช่องว่างนี้ถูกปิดภายในไม่กี่วินาทีไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Ma et al. ตัด wrapped native token และ stablecoin ออกจากตะกร้า เมื่อแยกตามคู่ใน pool แต่ละกลุ่มเหลือเหรียญพอไหม (ที่มา: การ์ด Ma หน้า 17)
  - ผู้ใช้ซื้อขายผ่าน exchange หรือ DEX ถ้าต้องถือบน DEX ค่าแก๊สและ slippage เทียบกับขนาดของผลเป็นเท่าไร (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-ma-cross-chain-spillover.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-173

**สลับตัวจุดชนวนเป็นวัน TGE ของ chain ใหม่: เหรียญของ chain คู่แข่งประเภทเดียวกันถูกขายในสัปดาห์ airdrop ตามขนาดของ airdrop เทียบกับ TVL ของคู่แข่ง**

- **ที่มา:** [One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets](papers/cards/2026-ma-cross-chain-spillover.md)
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, ใครถูกบังคับ ใครรู้ช้า, กลับทิศ
- **คำถาม:** Q2
- **กลไกที่สมมติ:** Ma et al. ใช้อัตรา staking และผลตอบแทน native token แทนความสนใจ ไอเดียนี้ใช้เหตุการณ์ที่รู้วันล่วงหน้าแทน คือวันที่ chain ใหม่หรือ L2 ใหม่แจก token และเปิดซื้อขาย ช่วงก่อนวันนั้น farmer ย้ายเงินออกจาก chain คู่แข่งไปทำกิจกรรมบน chain ใหม่ หลังวันนั้น ผู้ได้ airdrop และนักเก็งกำไรย้ายความสนใจไป chain ใหม่ คนที่ถือเหรียญของ chain คู่แข่งจึงเจอแรงขายจากการย้ายเงินที่ไม่เกี่ยวกับข่าวของตัวเอง เมื่อสัปดาห์ airdrop ผ่านไปและ farmer ขาย airdrop เสร็จ เงินบางส่วนกลับมา ไอเดียนี้มีสองขา ขาแรกวัดการตกของคู่แข่ง ขาที่สองกลับทิศเป็นซื้อคู่แข่งหลังสัปดาห์ airdrop
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในเจ็ดวันรอบวัน TGE ตะกร้า local-only ของ chain คู่แข่งประเภทเดียวกันมีผลตอบแทนส่วนเกินติดลบ
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ขนาดการตกแปรตามมูลค่า airdrop ที่ claim ได้หารด้วย TVL ของ chain คู่แข่ง ไม่ใช่ตามความดังของข่าวหรือมูลค่าตลาดของ chain ใหม่
  3. ตะกร้าเดียวกันฟื้นใน 5–15 วันหลังสัปดาห์ TGE
- **ทดสอบเล็กสุด:** รวบรวม TGE ของ L2 หรือ chain ใหม่ 6–10 ครั้ง กำหนด chain คู่แข่งประเภทเดียวกันไว้ก่อนดูข้อมูล ดึงราคาตะกร้า local-only ของคู่แข่งจาก CoinGecko on-chain DEX API แล้วทำ event study ตั้งแต่ 7 วันก่อนถึง 15 วันหลัง TGE
- **ข้อมูลที่ต้องใช้:** วัน TGE และมูลค่า airdrop จากประกาศและ CoinGecko (ฟรี) · TVL ราย chain จาก DefiLlama (ฟรี) · ราคา DEX จาก CoinGecko on-chain DEX API (ฟรี มีเพดาน)
- **คำถามตอนทดสอบ:**
  - TGE ที่ใหญ่พอมีไม่ถึงสิบครั้ง จะแยกผลออกจากสภาพตลาดรวมช่วงนั้นได้แค่ไหน (ที่มา: คำถามของผู้ช่วย)
  - Ma et al. เริ่มแบบจำลองที่มีตัวแปรของ chain ตั้งแต่ $ARB ออกในปี 2023 ซึ่งเป็นเหตุการณ์ TGE เอง การเลือกเหตุการณ์จะทับกับข้อมูลที่ใช้ตั้งสมมติฐานไหม (ที่มา: การ์ด Ma Section 4.2.1)
  - farmer ย้ายเงินก่อนวัน snapshot ซึ่งอาจอยู่ก่อน TGE หลายเดือน หน้าต่างรอบ TGE จับแรงที่ตั้งใจวัดไหม (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-ma-cross-chain-spillover.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-174

**peer momentum ของ Guo บนชุมชนสมัยใหม่: ชุมชนจากกราฟผู้ถือร่วมกับกราฟเอกสารให้สัญญาณทิศตรงข้ามกันในกรอบ 2–15 วันไหม**

- **ที่มา:** [A Time-Varying Network for Cryptocurrencies](papers/cards/2021-guo-crypto-network-momentum.md), tools/idea_graph_toy.py ของผู้ใช้ (กราฟ holder-PPMI และ tf-idf ของ 24 เหรียญ edge homophily 33% เทียบกับ 13% แบบสุ่ม), I-096 (ถือร่วมกับเอกสารคล้าย ทิศต่างกัน)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา, รวมสองงาน
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Guo et al. เชื่อมเหรียญด้วย hashing algorithm และ proof type แต่เหรียญยุคปัจจุบันส่วนใหญ่เป็น token บน chain เดียวกัน ป้ายนี้จึงแยกเหรียญได้น้อย ไอเดียนี้คงสัญญาณเดิมคือผลตอบแทนเฉลี่ยของเพื่อนร่วมชุมชน แต่เปลี่ยนแหล่งของชุมชนเป็นสองกราฟที่ผู้ใช้สร้างไว้แล้ว และถือ 2–15 วันแทนหนึ่งวัน ตามเลนส์ความสัมพันธ์สามแหล่ง ชุมชนจากเอกสารคล้ายกันคือกลุ่มที่ข่าวของตัวหนึ่งเกี่ยวกับตัวอื่น คนที่ตามธีมซื้อตัวที่ตามหลังทีหลัง จึงตามกัน ชุมชนจากผู้ถือร่วมคือกลุ่มที่ flow ของคนกลุ่มเดียวกันดันพร้อมกัน เมื่อ flow หยุด ส่วนที่ดันเกินกลับ
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัญญาณ peer return จากชุมชน tf-idf ทำนายผลตอบแทน 2–10 วันถัดไปเป็นบวก
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: สัญญาณ peer return จากชุมชน holder-PPMI ทำนายเป็นลบในกรอบเดียวกัน คำอธิบายแบบ momentum ทั่วไปทำนายบวกทั้งสองกราฟ
- **ทดสอบเล็กสุด:** ใช้ 24 เหรียญและสองกราฟใน tools/idea_graph_toy.py หาชุมชนด้วย label propagation ที่มีอยู่แล้ว คำนวณสัญญาณผลตอบแทนเฉลี่ยของเพื่อนร่วมชุมชนรายวันตาม Guo et al. แล้วหา rank IC กับผลตอบแทน 1 วัน 5 วัน และ 10 วันถัดไปแยกตามกราฟ ใช้ราคาย้อนหลังหนึ่งปี
- **ข้อมูลที่ต้องใช้:** กราฟจาก tools/idea_graph_toy.py (มีแล้ว) · ราคารายวันจาก exchange public API หรือ CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - Guo et al. ใช้ 182 เหรียญ ตัวอย่าง 24 เหรียญพอให้ IC แยกจากศูนย์ไหม และควรขยายเป็นเท่าไร (ที่มา: การ์ด Guo ทำที่ไหน)
  - กราฟของผู้ใช้สร้างจากผู้ถือ ณ วันเดียวในปี 2026 การใช้กับราคาย้อนหลังทั้งปีเป็นการมองไปข้างหน้าไหม Guo et al. ใช้ kernel เฉพาะอดีตเพื่อกันปัญหานี้ (ที่มา: การ์ด Guo Remark 1)
  - I-096 เสนอทิศตรงข้ามกันในระดับคู่ ไอเดียนี้ทำในระดับชุมชน สองข้อนี้ควรทดสอบด้วยข้อมูลชุดเดียวกันไหม (ที่มา: I-096)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2021-guo-crypto-network-momentum.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-175

**ใครตามช้าในชุมชน: เหรียญที่ไม่มี perp ไล่ตามเพื่อนที่มี perp และช่องว่างหายไปเมื่อมันได้ perp**

- **ที่มา:** [A Time-Varying Network for Cryptocurrencies](papers/cards/2021-guo-crypto-network-momentum.md)
- **ตัวช่วยคิดที่ใช้:** ใครถูกบังคับ ใครรู้ช้า, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, สลับเครื่องมือ
- **คำถาม:** Q3, Q1
- **กลไกที่สมมติ:** Guo et al. พบว่าผลตอบแทนของเพื่อนร่วมชุมชนทำนายวันถัดไป แต่ไม่ได้บอกว่าใครช้า ไอเดียนี้ระบุตัวละคร เมื่อเหรียญผู้นำในธีมขยับ เทรดเดอร์ที่ใช้ leverage และ market maker บน exchange ใหญ่ซื้อขายเหรียญที่มี perp ทันที ส่วนเหรียญที่ซื้อขายได้แค่ spot หรือบน DEX ไม่มีใคร hedge หรือ arbitrage ด้วย perp ได้ ราคาจึงปรับตามเมื่อรายย่อยที่ตามธีมค่อยหาเจอ ช่องว่างนี้ควรเปลี่ยนทันทีเมื่อเหรียญนั้นได้ perp listing เพราะคนกลุ่มที่ทำราคาเร็วเข้ามา
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. สัญญาณ peer return ของ Guo et al. ทำนายผลตอบแทน 1–5 วันถัดไปแรงกว่าในเหรียญที่ไม่มี perp เทียบกับเหรียญที่มี perp ในชุมชนเดียวกัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: สำหรับเหรียญเดียวกัน ความแรงของการทำนายลดลงหลังวันที่ได้ perp listing บน exchange ใหญ่ ถ้าความช้ามาจากขนาดหรือสภาพคล่องอย่างเดียว การได้ perp ซึ่งไม่ได้เปลี่ยนขนาดในวันเดียวไม่ควรมีผล
- **ทดสอบเล็กสุด:** เลือก 30 เหรียญที่ได้ perp บน Binance ในสองปีที่ผ่านมา กำหนดชุมชนจาก category ของ CoinGecko คำนวณสัญญาณ peer return แล้วเทียบ slope ของการทำนาย 1–5 วันใน 60 วันก่อนและ 60 วันหลังวันได้ perp
- **ข้อมูลที่ต้องใช้:** วัน perp listing จากประกาศของ exchange (ฟรี) · ราคา spot รายวันจาก CoinGecko (ฟรี) · category จาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การได้ perp มักมาพร้อมปริมาณซื้อขายและความสนใจที่เพิ่มขึ้น จะแยกผลของ perp ออกจากผลของความสนใจได้ไหม (ที่มา: คำถามของผู้ช่วย)
  - Guo et al. ใช้ชุมชนจาก dynamic CASC ที่เปลี่ยนตามเวลา การใช้ category คงที่ให้ภาพต่างไปไหม (ที่มา: การ์ด Guo ทำอย่างไรข้อ 3)
  - เหรียญที่ไม่มี perp มี spread กว้าง ช่องว่างที่เห็นเกินค่าธรรมเนียมของรายย่อยที่ถือ 2–15 วันไหม (ที่มา: Q3 ใน watchlist)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2021-guo-crypto-network-momentum.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-176

**momentum ของชุมชนกลับทิศเมื่อ funding ของทั้งชุมชนร้อน: เพื่อนขึ้นวันนี้ ตามกันหนึ่งวัน แล้วกลับเมื่อ long ที่ใช้ leverage ถูกบังคับปิด**

- **ที่มา:** [A Time-Varying Network for Cryptocurrencies](papers/cards/2021-guo-crypto-network-momentum.md)
- **ตัวช่วยคิดที่ใช้:** กลับทิศ, เปลี่ยนกรอบเวลา, สลับตัวจุดชนวน
- **คำถาม:** Q2, Q3
- **กลไกที่สมมติ:** Guo et al. ถือหนึ่งวันและดูผลไปถึงวันที่เจ็ด ไอเดียนี้ถามว่าหลังวันแรกเกิดอะไร และเข้าเฉพาะช่วงที่ funding ของชุมชนสูง เมื่อทั้งชุมชนขึ้นพร้อมกัน เทรดเดอร์เปิด long ด้วย perp ใน member ตัวอื่นตาม funding rate และ open interest ของชุมชนพุ่ง คนที่ถือ long จ่าย funding ทุกแปดชั่วโมง และเมื่อราคาย่อเล็กน้อย long ที่ใช้ leverage สูงถูกบังคับปิด การปิดบังคับขายเหรียญโดยไม่สนราคาจนกว่า open interest ส่วนเกินจะหมด ไอเดียนี้คาดว่า momentum ของ Guo อยู่ในวันแรก และกลับเป็น reversal ในวัน 3–15 เมื่อ funding ของชุมชนสูง
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวัน t+1 สัญญาณ peer return ทำนายบวกตาม Guo et al. ส่วนผลตอบแทนสะสมวัน t+3 ถึง t+15 ถูกทำนายเป็นลบเมื่อ funding เฉลี่ยของชุมชนอยู่ในควินไทล์บน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: การกลับตัวกระจุกใน member ที่ open interest เพิ่มมากที่สุด ไม่ใช่ใน member ที่ผลตอบแทนขึ้นมากที่สุด ถ้าเป็นการกลับตัวแบบ overreaction ทั่วไป ตัวที่ขึ้นมากควรกลับมาก
- **ทดสอบเล็กสุด:** ใช้เหรียญที่มี perp บน Binance 60–100 ตัว กำหนดชุมชนตาม category ดึง funding rate และ open interest รายวัน คำนวณสัญญาณ peer return แล้วหา IC กับผลตอบแทน t+1 และผลตอบแทนสะสม t+3 ถึง t+15 แยกตามควินไทล์ของ funding ของชุมชน
- **ข้อมูลที่ต้องใช้:** funding rate ย้อนหลังจาก Binance public API (ฟรี) · open interest ย้อนหลังจาก endpoint สาธารณะ (ย้อนหลังได้จำกัด ต้องตรวจ หรือเก็บเองไปข้างหน้า) · ราคาจาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - endpoint open interest ย้อนหลังของ exchange ให้ข้อมูลกี่วัน ถ้าสั้นเกินไปต้องเก็บไปข้างหน้ากี่เดือนจึงพอทดสอบ (ที่มา: ความรู้ทั่วไปของผู้ช่วย ยังไม่ได้ตรวจ)
  - Guo et al. รายงานผลถึง t+7 ผลในวันที่ 2–7 ของเขาเป็นบวกหรือลบ ตัวเลขนี้ช่วยตั้งความคาดหวังก่อนรันได้ไหม (ที่มา: การ์ด Guo ทำอย่างไรข้อ 4)
  - funding สูงพร้อมกันทั้งตลาดในช่วงขาขึ้นใหญ่ จะแยก funding ระดับชุมชนออกจากระดับตลาดอย่างไร (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2021-guo-crypto-network-momentum.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-177

**เส้นมีทิศจาก Lasso ที่ Guo ใช้แค่เป็นวัตถุดิบ: ผู้ตามคือเหรียญที่ไม่มีคนทำราคาเร็ว และบทบาทนี้คงอยู่ข้ามหน้าต่างไหม**

- **ที่มา:** [A Time-Varying Network for Cryptocurrencies](papers/cards/2021-guo-crypto-network-momentum.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q3, Q1
- **กลไกที่สมมติ:** Guo et al. ถดถอยผลตอบแทนพรุ่งนี้ของแต่ละเหรียญบนผลตอบแทนวันนี้ของทุกเหรียญด้วย adaptive Lasso ได้เครือข่ายมีทิศ แล้วใช้เครือข่ายนั้นแค่รวมกับเส้นเทคโนโลยีเพื่อหาชุมชน ไอเดียนี้ใช้เครือข่ายนั้นอ่านว่าใครช้า เหรียญที่มี in-degree สูงคือเหรียญที่ราคาปรับตามคนอื่นช้า เพราะไม่มี market maker ใหญ่ ไม่มี perp หรือมีคนเฝ้าน้อย ไอเดียนี้คาดว่าบทบาทผู้ตามผูกกับลักษณะของคนที่เทรดเหรียญนั้น และเปลี่ยนเมื่อคนกลุ่มนั้นเปลี่ยน เช่นเมื่อ market maker รายใหม่เข้าหรือออก หรือเมื่อเหรียญได้ listing ใหม่
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. เหรียญที่มี in-degree สูงในหน้าต่าง 360 วันหนึ่ง ยังมี in-degree สูงในหน้าต่างถัดไปมากกว่าที่คาดจากการสุ่ม
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: in-degree สัมพันธ์กับการไม่มี perp และจำนวน exchange ที่ list น้อย มากกว่าสัมพันธ์กับมูลค่าตลาด ถ้าความช้ามาจากขนาดอย่างเดียว มูลค่าตลาดจะอธิบายได้หมด
- **ทดสอบเล็กสุด:** ใช้ราคารายวันของ 100 เหรียญสามปี ทำ adaptive Lasso แบบ Guo et al. ทุกเดือนด้วยหน้าต่าง 360 วัน นับ in-degree ของแต่ละเหรียญ หา rank correlation ของ in-degree ระหว่างหน้าต่างที่ห่างกันสามเดือน แล้ว regress in-degree บนมูลค่าตลาด จำนวน exchange และการมี perp
- **ข้อมูลที่ต้องใช้:** ราคารายวันจาก CoinGecko หรือ exchange public API (ฟรี) · จำนวน exchange ที่ list จาก CoinGecko (ฟรี) · สถานะ perp จาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - Guo et al. เขียนเองว่าเครือข่ายจาก Lasso บางมากและมี noise ความคงที่ของ in-degree จะแยกจาก noise ได้ไหม (ที่มา: การ์ด Guo หน้า 8)
  - ราคาปิดรายวันตามเวลา UTC ทำให้เหรียญที่ซื้อขายมากในบางภูมิภาคดูเหมือนนำหรือตามเพราะเวลาปิดไหม (ที่มา: Ma et al. 2026 ใช้ครึ่งวันเพื่อแยกเวลาทำการของแต่ละภูมิภาค)
  - ผู้ตามที่หาได้มี spread กว้างจนกินผลไหม (ที่มา: Q3 ใน watchlist)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2021-guo-crypto-network-momentum.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-178

**รูปร่างกราฟบอกทิศ ไม่ใช่แค่ขนาด: ก้อนแตกออก (B0) คือการกระจายเหรียญก่อนขาย ส่วนวงปิด (B1) คือการโอนวนก่อนปั่นแล้วเท**

- **ที่มา:** [Dissecting Ethereum Blockchain Analytics: What We Learn from Topology and Geometry of Ethereum Graph](papers/cards/2019-li-ethereum-topology-price.md)
- **ตัวช่วยคิดที่ใช้:** ข้อมูลเดิม กลไกใหม่, ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Li et al. ใช้รูปร่างของกราฟการโอนรายวันทำนายว่าจะมีวันที่ราคาเปลี่ยนเกิน 25% หรือไม่ แต่ไม่ได้ทำนายทิศ ไอเดียนี้อ่าน Betti number เป็นพฤติกรรมของคน เมื่อทีมหรือนักลงทุนรายใหญ่แตกเหรียญจาก wallet หลักไปหลาย wallet ใหม่ก่อนทยอยขายเข้า exchange กราฟของ 150 address หลักแตกเป็นหลายก้อน B0 จึงขยับผิดปกติ เมื่อกลุ่มที่ปั่นราคาโอนเหรียญวนระหว่าง wallet ของตัวเองเพื่อสร้างปริมาณ กราฟเกิดวงปิด B1 จึงขยับผิดปกติ ทั้งสองกลุ่มรู้ว่าจะทำอะไรต่อ ส่วนคนที่ดูราคาเห็นแค่ว่ามีอะไรกำลังจะเกิด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. วันที่ rolling depth ของ B0 ผิดปกติ ตามด้วยผลตอบแทนติดลบใน 2–10 วันบ่อยกว่าเป็นบวก
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: วันที่ rolling depth ของ B1 ผิดปกติ ตามด้วยการขึ้นก่อนแล้วลงภายในสองสัปดาห์ ส่วนวันที่จำนวนเส้นหรือจำนวน node ผิดปกติในระดับเดียวกันไม่ได้บอกทิศ
- **ทดสอบเล็กสุด:** เลือก 15 เหรียญ ERC-20 ดึงการโอนรายวันหนึ่งปี เก็บ 150 address ที่มีเส้นมากที่สุดต่อวันตาม Li et al. คำนวณ B0 และ B1 ด้วยไลบรารี TDA แบบโอเพนซอร์ส เช่น ripser หรือ gudhi หาวันที่ depth ต่ำสุด 5% แล้วนับทิศของผลตอบแทน 2–10 วันถัดไปแยกตาม B0 และ B1
- **ข้อมูลที่ต้องใช้:** การโอนรายวันจาก Etherscan API หรือ Dune (ฟรี มีเพดาน) · ราคาจาก CoinGecko (ฟรี) · ไลบรารี TDA แบบโอเพนซอร์ส (ฟรี)
- **คำถามตอนทดสอบ:**
  - Li et al. ใช้เหรียญมูลค่าเกิน 100 ล้านดอลลาร์ 31 ตัวในช่วงปี 2015–2018 และไม่ได้บอกแหล่งราคา ภาพเดียวกันเห็นในเหรียญปัจจุบันไหม (ที่มา: การ์ด Li ทำที่ไหน)
  - เมื่อ DEX pool และ router อยู่ใน 150 address หลัก วงปิดอาจเกิดจากการ swap ผ่าน pool ตามปกติ ต้องตัด contract ออกก่อนไหม (ที่มา: Mukhia et al. 2025 แยก EOA กับ contract)
  - Li et al. แปลงจำนวนที่โอนเป็นระยะห่าง การเปลี่ยนวิธีแปลงเปลี่ยนคำตอบไหม (ที่มา: การ์ด Li Section 3.1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-li-ethereum-topology-price.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-179

**วันที่ TDA เห็นแต่ตัวนับธรรมดาไม่เห็น: precision ที่ Betti เพิ่มมาอยู่ในวันที่จำนวนรายการปกติไหม**

- **ที่มา:** [Dissecting Ethereum Blockchain Analytics: What We Learn from Topology and Geometry of Ethereum Graph](papers/cards/2019-li-ethereum-topology-price.md)
- **ตัวช่วยคิดที่ใช้:** ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา
- **คำถาม:** Q4
- **กลไกที่สมมติ:** Li et al. รายงานว่าการเพิ่ม Betti เข้าโมเดลยก precision ได้ถึงราว 40% เหนือ baseline ที่ใช้จำนวนเส้น จำนวน node และ clustering coefficient แต่ไม่ได้บอกว่าส่วนที่เพิ่มเกิดในวันแบบไหน ไอเดียนี้ดูเฉพาะวันที่สองวิธีไม่เห็นด้วยกัน คือวันที่รูปร่างกราฟผิดปกติขณะที่จำนวนรายการปกติ วันแบบนี้คือวันที่ผู้เล่นใหญ่จัดโครงสร้าง wallet ใหม่อย่างเงียบ ๆ โดยไม่ได้เพิ่มปริมาณ เช่นย้ายเหรียญเข้า custodian หรือ market maker ก่อน listing หรือ unlock ข่าวที่ทำให้ราคาขยับแรงยังไม่ออก คนที่ดูตัวชี้วัด on-chain แบบนับจำนวนจึงไม่เห็น ไอเดียนี้เลือก h ให้ตรงกรอบถือ 2–15 วันของผู้ใช้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ depth ของ Betti ผิดปกติแต่จำนวนเส้นและจำนวน node อยู่ในช่วงปกติ โอกาสที่จะมีวัน |R| ≥ 25% ใน 15 วันถัดไปสูงกว่าวันปกติ
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในวันที่ทั้งสองวิธีผิดปกติพร้อมกัน Betti ไม่เพิ่ม precision เหนือตัวนับ ถ้า TDA ให้ผลเพราะเป็นตัวแปรที่ละเอียดกว่าโดยทั่วไป มันควรเพิ่ม precision ในทุกวัน
  3. วันที่สองวิธีไม่เห็นด้วยกันอยู่ก่อนเหตุการณ์ที่มีประกาศ เช่น listing หรือ unlock บ่อยกว่าที่คาดจากการสุ่ม
- **ทดสอบเล็กสุด:** ใช้โค้ดและข้อมูลที่ผู้เขียนบอกว่าอยู่ใน github.com/yitao416/EthereumCurves ถ้าเปิดได้ แบ่งวันใน test set เป็นสี่กลุ่มตามว่า Betti และตัวนับผิดปกติหรือไม่ แล้วเทียบ precision ของ M1 กับ M2–M4 ในแต่ละกลุ่ม
- **ข้อมูลที่ต้องใช้:** ข้อมูลและโค้ดของ Li et al. บน GitHub (ฟรี ยังไม่ได้เปิดดู) · ถ้าใช้ข้อมูลใหม่ การโอนจาก Etherscan หรือ Dune (ฟรี มีเพดาน) · วัน listing และ unlock จากประกาศ (ฟรี)
- **คำถามตอนทดสอบ:**
  - test set ของ Li et al. คือหนึ่งในสามส่วนหลังของแต่ละเหรียญ เฉลี่ยราว 100 วันต่อเหรียญ เมื่อแบ่งเป็นสี่กลุ่ม แต่ละกลุ่มเหลือวันพอไหม (ที่มา: การ์ด Li ทำที่ไหนและทำอย่างไรข้อ 4)
  - เป้า |R| ≥ 25% ใน h วันเป็นเหตุการณ์ไม่บ่อย precision ที่รายงานแปรตาม h แค่ไหน (ที่มา: การ์ด Li Table 1)
  - ผู้เขียนบอกว่ามีผล ARIMA ในภาคผนวกเสริมที่ยังไม่ได้เปิด ผลนั้นเปลี่ยนภาพไหม (ที่มา: การ์ด Li สถานะการตรวจ)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-li-ethereum-topology-price.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-180

**คู่เหรียญที่รูปร่างกราฟการโอน cointegrate กัน: มี market maker หรือทีมชุดเดียวกันอยู่เบื้องหลัง และส่วนต่างราคากลับใน 2–15 วัน**

- **ที่มา:** [Dissecting Ethereum Blockchain Analytics: What We Learn from Topology and Geometry of Ethereum Graph](papers/cards/2019-li-ethereum-topology-price.md), [Inside Alameda Research: A Multi-Token Network Analysis](papers/cards/2024-coquide-alameda-multitoken.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q1, Q3
- **กลไกที่สมมติ:** Li et al. ทดสอบว่าคู่ที่รูปร่างกราฟ cointegrate ในครึ่งแรกมีราคา cointegrate ในครึ่งหลังหรือไม่ แต่ไม่ได้เทรดส่วนต่าง ไอเดียนี้ถามว่าทำไมรูปร่างกราฟของสองเหรียญจึงเดินด้วยกัน คำตอบที่มีตัวละครคือ market maker รายเดียวกันดูแลสต็อกของทั้งสองเหรียญ หรือทีมเดียวกันออกทั้งสองเหรียญ wallet ชุดเดียวกันจึงอยู่ใน 150 address หลักของทั้งคู่ เมื่อ market maker ต้องคืนเหรียญที่ยืมหรือปรับสต็อก เขาขายหรือซื้อทั้งสองพร้อมกันแต่ไม่เท่ากัน ส่วนต่างจึงเบี่ยงชั่วคราวแล้วกลับเมื่อการปรับจบ ป้ายชื่อแบบ Coquide et al. ใช้ตรวจว่ามี wallet ร่วมจริงไหม
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. คู่ที่เลือกด้วย cointegration ของรูปร่างกราฟ มีส่วนต่างราคาที่กลับเข้าค่าเฉลี่ยด้วย half-life 2–15 วันบ่อยกว่าคู่ที่เลือกด้วย cointegration ของราคาในช่วงเดียวกัน
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: คู่ที่รูปร่างกราฟ cointegrate มี address ร่วมใน 150 address หลักมากกว่าคู่สุ่ม และ address ร่วมเหล่านั้นมีป้าย market maker หรือทีมบ่อยกว่าป้าย exchange ถ้าการเดินด้วยกันของรูปร่างมาจากวงจรตลาดรวม ไม่ควรมี address ร่วมเป็นพิเศษ
- **ทดสอบเล็กสุด:** ใช้ 30 เหรียญ ERC-20 ดึงการโอนหนึ่งปี คำนวณ B0 รายวัน ทดสอบ cointegration ของ B0 ทุกคู่ในครึ่งปีแรก แล้วในครึ่งปีหลังวัด half-life ของส่วนต่างราคาของคู่ที่ผ่าน เทียบกับคู่ที่ผ่าน cointegration ของราคา และนับ address ร่วมพร้อมป้าย
- **ข้อมูลที่ต้องใช้:** การโอนจาก Etherscan API หรือ Dune (ฟรี มีเพดาน) · ป้าย address จาก Etherscan และ Arkham (เว็บฟรี) · ราคาจาก CoinGecko (ฟรี)
- **คำถามตอนทดสอบ:**
  - การทดสอบ cointegration ทุกคู่ของ 30 เหรียญคือ 435 คู่ จะมีคู่ที่ผ่านโดยบังเอิญกี่คู่ และควรเทียบกับการสลับวันแบบสุ่มไหม (ที่มา: คำถามของผู้ช่วย)
  - ในงานของ Li et al. แต่ละเหรียญมีประวัติเฉลี่ย 297 วัน ช่วงร่วมของคู่สั้นลงอีก ครึ่งหนึ่งของช่วงร่วมยาวพอสำหรับ cointegration ไหม (ที่มา: การ์ด Li ทำที่ไหน)
  - ขาที่ต้อง short ในเหรียญเล็กมี perp ไหม ถ้าไม่มี จะเทรดเฉพาะขา long ตอนส่วนต่างกว้างได้ไหม (ที่มา: Q3 ใน watchlist)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-li-ethereum-topology-price.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-181

**TDA บอกว่าจะขยับแรง funding บอกว่าฝั่งไหนจะถูกบังคับปิด: รวมสองสัญญาณให้ได้ทิศ**

- **ที่มา:** [Dissecting Ethereum Blockchain Analytics: What We Learn from Topology and Geometry of Ethereum Graph](papers/cards/2019-li-ethereum-topology-price.md)
- **ตัวช่วยคิดที่ใช้:** สลับเครื่องมือ, รวมสองงาน, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q2
- **กลไกที่สมมติ:** Li et al. ทำนายขนาดของการเปลี่ยนแปลงแต่ไม่บอกทิศ ไอเดียนี้ถือขาที่สองด้วยเครื่องมืออื่น คือ perp ซึ่งมี funding rate และ open interest บอกว่าเทรดเดอร์ที่ใช้ leverage เอียงไปทางไหน เมื่อรูปร่างกราฟผิดปกติแปลว่ามีผู้เล่นใหญ่เตรียมทำอะไรบางอย่าง ถ้าราคาเริ่มขยับ ฝั่งที่แออัดใน perp จะถูกบังคับปิดเป็นทอด ๆ การปิดบังคับขยายการขยับไปทางตรงข้ามกับฝั่งที่แออัด
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ depth ของ Betti ผิดปกติและ funding อยู่ในควินไทล์บน การขยับแรงใน 15 วันถัดไปเป็นทางลงบ่อยกว่าทางขึ้น และกลับกันเมื่อ funding ติดลบมาก
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: funding ที่สุดขั้วโดยไม่มีความผิดปกติของรูปร่างกราฟให้ทิศที่ชัดน้อยกว่า ถ้า funding อย่างเดียวพอบอกทิศ การเพิ่มรูปร่างกราฟจะไม่เปลี่ยนอะไร
- **ทดสอบเล็กสุด:** ใช้ 15 เหรียญ ERC-20 ที่มี perp บน Binance คำนวณ depth ของ B0 และ B1 รายวันหนึ่งปี ดึง funding รายวัน แล้วนับทิศของการขยับเกิน 15% ใน 15 วันถัดไปในตารางสองคูณสาม คือรูปร่างผิดปกติหรือไม่ คูณ funding ระดับบน กลาง และล่าง
- **ข้อมูลที่ต้องใช้:** การโอนจาก Etherscan หรือ Dune (ฟรี มีเพดาน) · funding rate จาก Binance public API (ฟรี) · ราคาจาก exchange public API (ฟรี)
- **คำถามตอนทดสอบ:**
  - เหรียญ ERC-20 ที่มี perp และมีการโอนบน Ethereum มากพอมีกี่ตัว หลายเหรียญย้ายไปอยู่บน L2 หรือใน exchange จนกราฟบน Ethereum ไม่สะท้อนผู้ถือไหม (ที่มา: คำถามของผู้ช่วย)
  - การขยับแรงที่เกิดพร้อมกันทั้งตลาดจะถูกนับซ้ำในทุกเหรียญ ควรหักผลตอบแทนตลาดก่อนนับไหม (ที่มา: Peng et al. 2026 พบว่า PC1 ของคริปโตอธิบาย 55% ของความแปรปรวน)
  - Li et al. ใช้ Random Forest แยกต่อเหรียญ การรวมเหรียญเป็น panel เปลี่ยนผลไหม (ที่มา: การ์ด Li ทำอย่างไรข้อ 4)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2019-li-ethereum-topology-price.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-182

**CryptoGAT บนกราฟที่ไม่ใช่ราคา: เปลี่ยนกราฟสหสัมพันธ์เป็นกราฟการถือร่วมของ wallet แล้วดูว่า attention ได้อะไรเพิ่มในวันที่มีการบังคับปิดสถานะ**

- **ที่มา:** [CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting?](papers/cards/2026-peng-cryptogat.md), tools/idea_graph_toy.py ของผู้ใช้ (กราฟ holder-PPMI และ tf-idf ของ 24 เหรียญ edge homophily 33% เทียบกับ 13% แบบสุ่ม), I-078 (wallet เป็นตะกร้า)
- **ตัวช่วยคิดที่ใช้:** กลไกเดิม ข้อมูลใหม่, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน
- **คำถาม:** Q4, Q1
- **กลไกที่สมมติ:** Peng et al. สร้างกราฟจากสหสัมพันธ์ของราคาในช่วง train และพบว่า attention บนเพื่อนบ้านทำนายได้ดีกว่าแบบจำลองอนุกรมเวลา ในคริปโตที่สหสัมพันธ์เฉลี่ยสูงถึง 0.528 กราฟสหสัมพันธ์เชื่อมเกือบทุกคู่ จึงอาจแค่ส่งต่อปัจจัยตลาด ไอเดียนี้ใช้กราฟจากคนถือร่วม ซึ่งบอกว่าใครจะขายพร้อมกันเมื่อถูกเรียกหลักประกัน เส้นที่อยู่ในกราฟการถือร่วมแต่ไม่อยู่ในกราฟสหสัมพันธ์คือคู่ที่ปกติไม่ขยับด้วยกัน แต่มีเจ้าของกลุ่มเดียวกัน ในวันที่มีการบังคับปิดสถานะ เจ้าของกลุ่มนั้นขายทั้งสองพร้อมกัน แบบจำลองที่เห็นเส้นนี้จะรู้ก่อนแบบจำลองที่เห็นแค่สหสัมพันธ์
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. GAT บนกราฟการถือร่วมให้ IC ใกล้หรือต่ำกว่า GAT บนกราฟสหสัมพันธ์ในวันปกติ
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: ในวันที่ยอดการบังคับปิดสถานะทั้งตลาดสูง GAT บนกราฟการถือร่วมให้ IC สูงกว่า และส่วนที่เพิ่มมาจากเส้นที่อยู่ในกราฟการถือร่วมแต่ไม่อยู่ในกราฟสหสัมพันธ์ ถ้ากราฟเป็นแค่ทางให้ปัจจัยตลาดไหลผ่าน ชนิดของวันไม่ควรมีผล
- **ทดสอบเล็กสุด:** ใช้ 24 เหรียญที่มีกราฟ holder-PPMI อยู่แล้ว สร้าง GAT ขนาดเล็กตาม Peng et al. สองตัวบนราคารายวันชุดเดียวกัน ตัวหนึ่งใช้กราฟสหสัมพันธ์จากช่วง train อีกตัวใช้กราฟ holder-PPMI แล้วเทียบ rank IC รายวันในช่วง test แยกวันที่ BTC ลงแรงซึ่งใช้แทนวันบังคับปิดสถานะไปก่อน
- **ข้อมูลที่ต้องใช้:** กราฟ holder-PPMI จาก tools/idea_graph_toy.py (มีแล้ว) · OHLCV รายวันจาก Binance public API (ฟรี) · ยอดการบังคับปิดสถานะทั้งตลาด (แหล่งยังต้องหา เช่น dashboard สาธารณะ)
- **คำถามตอนทดสอบ:**
  - Peng et al. ใช้ 66 เหรียญและช่วงทดสอบราว 200 วัน 24 เหรียญพอให้ GAT เรียนอะไรได้ไหม หรือควรเริ่มจาก label propagation ที่มีอยู่แล้ว (ที่มา: การ์ด Peng ทำที่ไหน)
  - กราฟการถือร่วมสร้างจากภาพ ณ วันเดียวในปี 2026 การใช้กับช่วง train ในอดีตเป็นการมองไปข้างหน้าไหม (ที่มา: Guo et al. 2021 ใช้ kernel เฉพาะอดีต)
  - I-078 พบว่าในวันที่ BTC ลงแรง เพื่อนบ้านจากการถือร่วมไม่ได้แยกจากตัวเทียบชัดขึ้น ข้อมูลวันบังคับปิดสถานะจริงให้ภาพต่างไหม (ที่มา: research/tests/I-078/result.md)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-peng-cryptogat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-183

**อ่าน attention ของ CryptoGAT ว่าใครทำราคา: attention ที่กองบนเหรียญ hedge กับบนเหรียญเล็กในธีมเดียวกันให้สัญญาณที่อยู่ได้นานต่างกันไหม**

- **ที่มา:** [CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting?](papers/cards/2026-peng-cryptogat.md)
- **ตัวช่วยคิดที่ใช้:** สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q4, Q3
- **กลไกที่สมมติ:** Peng et al. ใช้ attention weight รวมข้อมูลจากเพื่อนบ้าน แต่ไม่ได้รายงานว่า attention ไปกองที่ใคร และเทรดทุกวันด้วยต้นทุน 10 bps ต่อข้าง ซึ่งต่ำกว่าค่าธรรมเนียมที่รายย่อยไทยจ่าย ไอเดียนี้ใช้ attention เป็นตัวบอกกลไก market maker ที่ถือสต็อกเหรียญเล็กมัก hedge ด้วยเหรียญใหญ่ที่มี perp เมื่อเหรียญใหญ่ขยับ เขาปรับ quote ของเหรียญเล็กตามแต่ไม่ครบทันที ถ้า attention กองที่เพื่อนบ้านที่เป็นเหรียญ hedge สัญญาณควรหมดเร็วเพราะ market maker ปิดช่องในวันเดียว ถ้า attention กองที่เหรียญเล็กด้วยกันในธีมเดียว การไล่ตามมาจากรายย่อยที่ตามธีมซึ่งช้ากว่า สัญญาณควรอยู่ได้หลายวันและถือรายสัปดาห์ได้
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. IC ของการทำนายผลตอบแทน 5 วันจาก CryptoGAT ยังเป็นบวกเมื่อปรับพอร์ตสัปดาห์ละครั้ง
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: เหรียญที่ attention กองที่เพื่อนบ้านขนาดเล็กในธีมเดียวกันมี IC 5 วันสูงกว่าเหรียญที่ attention กองที่ BTC หรือ ETH และกลับกันสำหรับ IC 1 วัน ถ้า GAT แค่จับปัจจัยตลาด ชนิดของเพื่อนบ้านที่ได้ attention ไม่ควรแยก IC ตามกรอบเวลา
- **ทดสอบเล็กสุด:** สร้าง CryptoGAT ซ้ำบน 66 เหรียญจาก Binance ช่วงเดียวกับ Peng et al. ดึง attention weight ในช่วง test จัดเหรียญเป็นสองกลุ่มตามเพื่อนบ้านที่ได้ attention มากที่สุด แล้วเทียบ IC 1 วันและ 5 วันของสองกลุ่ม พร้อมคำนวณผลหลังค่าธรรมเนียมที่ผู้ใช้จ่ายจริงเมื่อปรับพอร์ตรายวันและรายสัปดาห์
- **ข้อมูลที่ต้องใช้:** OHLCV รายวันจาก Binance public API (ฟรี) · ค่าธรรมเนียมจริงของผู้ใช้จาก exchange ที่ใช้
- **คำถามตอนทดสอบ:**
  - Peng et al. ไม่ได้บอกค่า τ ของเกณฑ์สร้างเส้น ค่า τ ที่ต่างกันเปลี่ยนว่าใครเป็นเพื่อนบ้านแค่ไหน (ที่มา: การ์ด Peng Table VI)
  - attention weight ของ GAT สะท้อนความสำคัญจริง หรือเป็นค่าหนึ่งในหลายค่าที่ให้ผลเท่ากัน ควรทดสอบด้วยการตัดเพื่อนบ้านออกแทนไหม (ที่มา: คำถามของผู้ช่วย)
  - ช่วงทดสอบของ Peng et al. คือราว 200 วันก่อนมกราคม 2026 ซึ่งเป็นสภาพตลาดช่วงเดียว ผลในช่วงอื่นเป็นอย่างไร (ที่มา: การ์ด Peng ทำที่ไหน)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-peng-cryptogat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-184

**เส้นลบที่หายไปเมื่อใช้ค่าสัมบูรณ์: แยกเส้นบวกกับเส้นลบใน CryptoGAT แล้วดูว่าเส้นลบคือคู่ข้าม chain ที่แย่งเงินกันตาม Ma et al. ไหม**

- **ที่มา:** [CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting?](papers/cards/2026-peng-cryptogat.md), [One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets](papers/cards/2026-ma-cross-chain-spillover.md), I-071 (เส้นลบในกราฟ residual)
- **ตัวช่วยคิดที่ใช้:** ข้อจำกัดเป็นไอเดีย, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน
- **คำถาม:** Q4, Q1, Q2
- **กลไกที่สมมติ:** Peng et al. เก็บเส้นที่ |สหสัมพันธ์| เกินเกณฑ์และใช้ค่าสัมบูรณ์เป็นน้ำหนัก เครื่องหมายจึงหาย และใช้กราฟคงที่ตลอดช่วงทดสอบ Ma et al. พบว่าเหรียญบน chain ต่างกันขยับสวนกันเพราะเงินของนักลงทุนย้ายตามความสนใจ สองงานนี้ชี้ต่างกันว่าความสัมพันธ์ข้ามเหรียญเป็นทางเดียวกันเสมอหรือไม่ ไอเดียนี้คงเครื่องหมายไว้และให้กราฟเปลี่ยนตามเวลา เมื่อเงินย้ายจาก chain หนึ่งไปอีก chain เส้นระหว่างเหรียญสองฝั่งกลายเป็นลบ แบบจำลองที่เห็นเครื่องหมายจะรู้ว่าเหรียญฝั่งที่ถูกขายจะไม่ตามเพื่อนบ้านที่กำลังขึ้น
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. GAT ที่แยกเส้นบวกกับเส้นลบเป็นสองชนิดให้ IC สูงกว่า GAT ที่ใช้ค่าสัมบูรณ์ เมื่อจักรวาลรวมเหรียญจากหลาย chain
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: IC ที่เพิ่มมากระจุกในวันที่ native token ของ chain หนึ่งขึ้นแรง และเส้นลบส่วนใหญ่เป็นคู่ข้าม chain ถ้าเส้นลบเป็นแค่ noise ของการประมาณสหสัมพันธ์ จะไม่กระจุกตามชนิดของวันหรือชนิดของคู่
- **ทดสอบเล็กสุด:** สร้างจักรวาล 40–60 เหรียญจาก native token และเหรียญใหญ่ของ Ethereum Solana BNB Arbitrum และ Avalanche สร้างกราฟสหสัมพันธ์แบบมีเครื่องหมายจาก residual หลังตัดปัจจัยตลาด นับว่าเส้นลบเป็นคู่ข้าม chain กี่ส่วน แล้วเทียบ GAT สองแบบในช่วง test เดียวกัน
- **ข้อมูลที่ต้องใช้:** OHLCV รายวันจาก Binance public API (ฟรี) · chain ของแต่ละเหรียญจาก CoinGecko (ฟรี) · ถ้าต้องการเหรียญที่อยู่บน DEX อย่างเดียว ใช้ CoinGecko on-chain DEX API (ฟรี มีเพดาน)
- **คำถามตอนทดสอบ:**
  - Ma et al. พบสหสัมพันธ์ติดลบในตะกร้า local-only ที่ไม่ list ใน CEX ซึ่ง Binance ไม่มี จักรวาลจาก Binance จะเห็นผลนี้ไหม (ที่มา: การ์ด Ma ทำอย่างไรข้อ 1)
  - สหสัมพันธ์ของราคาดิบในคริปโตเกือบทั้งหมดเป็นบวก ต้องตัดปัจจัยตลาดก่อนจึงจะเห็นเส้นลบ การตัดแบบไหนไม่สร้างเส้นลบปลอม (ที่มา: การ์ด Peng PC1 อธิบาย 55% และ I-071)
  - Ma et al. วัดในหน่วย native token ส่วน Peng et al. ใช้คู่ USDT หน่วยที่ต่างกันเปลี่ยนเครื่องหมายของเส้นไหม (ที่มา: การ์ด Ma Section 4.1.1)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-peng-cryptogat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –

### I-185

**เหรียญที่หลุดจากที่เพื่อนบ้านในกราฟบอกในวันบังคับปิดสถานะ: กลับเข้าหาเพื่อนใน 2–5 วัน เฉพาะตัวที่ open interest ลด**

- **ที่มา:** [CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting?](papers/cards/2026-peng-cryptogat.md), I-074 (เพื่อนบ้านในกราฟ residual ขยับก่อน)
- **ตัวช่วยคิดที่ใช้:** สลับตัวจุดชนวน, กลับทิศ, ใครถูกบังคับ ใครรู้ช้า
- **คำถาม:** Q2, Q3
- **กลไกที่สมมติ:** CryptoGAT ทำนายว่าเหรียญตามเพื่อนบ้าน ไอเดียนี้ใช้กราฟเดียวกันในทิศกลับ คือดูเหรียญที่ผลตอบแทนวันนี้ห่างจากค่าที่เพื่อนบ้านในกราฟบอก และเข้าเฉพาะวันที่มีคนถูกบังคับซื้อขาย ในวันที่การบังคับปิดสถานะก้อนใหญ่เกิดขึ้น เหรียญที่มี long ใช้ leverage แออัดถูกขายลงลึกกว่าเพื่อนบ้านที่พื้นฐานใกล้กัน การลงส่วนเกินนี้ไม่ได้มาจากข่าว เมื่อการปิดบังคับจบ ผู้ซื้อที่เห็นราคาถูกเทียบเพื่อนบ้านเข้ามาปิดช่อง รายย่อยที่ถือ 2–5 วันรับความเสี่ยงช่วงนี้ได้ ส่วน HFT ไม่ถือข้ามวัน
- **ถ้ากลไกนี้จริง ต้องเห็น:**
  1. ในวันที่ยอดการบังคับปิดสถานะทั้งตลาดสูง residual ของเหรียญเทียบกับค่าที่เพื่อนบ้านในกราฟบอก กลับทิศใน 2–5 วันแรงกว่าในวันปกติ
  2. ข้อที่คำอธิบายอื่นไม่ทำนาย: การกลับกระจุกในเหรียญที่ open interest ลดลงมากในวันนั้น ไม่ใช่ในเหรียญที่ปริมาณซื้อขาย spot เพิ่ม ถ้าเป็นการกลับตัวทั่วไปของเหรียญที่ลงแรง ทั้งสองกลุ่มควรกลับเท่ากัน
- **ทดสอบเล็กสุด:** ใช้ 60 เหรียญที่มี perp บน Binance สร้างกราฟสหสัมพันธ์แบบ Peng et al. จาก 6 เดือนก่อนหน้า คำนวณ residual รายวันเทียบค่าเฉลี่ยถ่วงของเพื่อนบ้าน ใช้วันที่ open interest รวมทั้งตลาดลดลงเกิน 10% ในวันเดียวแทนวันบังคับปิดสถานะ แล้วดูผลตอบแทน 2–5 วันของเหรียญที่ residual ต่ำสุด แยกตามการเปลี่ยนของ open interest รายเหรียญ
- **ข้อมูลที่ต้องใช้:** OHLCV และ open interest จาก Binance public API (ฟรี แต่ open interest ย้อนหลังได้จำกัด ต้องตรวจ) · ยอดการบังคับปิดสถานะทั้งตลาดจาก dashboard สาธารณะ (แหล่งยังต้องหา)
- **คำถามตอนทดสอบ:**
  - I-074 เสนอว่า residual ของเพื่อนทำนายแบบตามกัน ขณะที่ residual ของตัวเองทำนายแบบกลับ ไอเดียนี้ใช้ residual ของตัวเองเทียบเพื่อน สองข้อนี้แยกกันได้ไหมในข้อมูลชุดเดียวกัน (ที่มา: I-074)
  - Peng et al. ใช้กราฟคงที่ที่สร้างจากช่วง train ในวันบังคับปิดสถานะ สหสัมพันธ์ทั้งตลาดพุ่ง เพื่อนบ้านจากช่วงปกติยังใช้เป็นตัวเทียบได้ไหม (ที่มา: การ์ด Peng ทำอย่างไรข้อ 1)
  - วันบังคับปิดสถานะมักต่อกันหลายวัน การเข้าเร็วเจอรอบที่สองไหม และควรรอให้ open interest หยุดลดก่อนเข้าไหม (ที่มา: คำถามของผู้ช่วย)
- **สถานะ:** เปิด
- **ประวัติ:** 2026-12-10 สร้างจากการ์ด 2026-peng-cryptogat.md ในขั้นขยาย 2026-12-10 (สายเครือข่าย คริปโต)
- **บทเรียนและไอเดียลูก:** –
