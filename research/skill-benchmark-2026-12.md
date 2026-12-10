# เทียบสกิลของเรากับของทางการและ community (2026-12-10)

เทียบ `paper-watch`, `idea-lab`, `research-graph` กับ repo บน GitHub 12 ชุด อ่านจาก clone แบบ shallow ณ วันที่ข้างบน ข้ออ้างเรื่องสถิติหรือผลของ repo อื่น เป็นของผู้เขียน repo นั้น ยังไม่ได้ตรวจ

## สรุป

- **Anthropic ไม่มีสกิลทางการที่ทำงานแบบ paper-watch หรือ research-graph** ตรวจ `anthropics/skills`, `anthropics/claude-plugins-official` และสกิลตัวอย่างที่ติดตั้งในเครื่อง ที่ใกล้ที่สุดคือ `deep-research` ซึ่งทำรายงานครั้งเดียวจบ ไม่เก็บอะไรข้ามรอบ
- **community ไม่มีตัวไหนมีคำสั่งค้นที่ช่วยตัดสินใจ** แบบ data-cover, clusters หรือ co-citation ของเรา และไม่มีตัวไหนแยกการคิดกับการตัดสินไอเดีย จุดที่เขาดีกว่าคือ การตรวจคำพูดกับต้นฉบับด้วยสคริปต์ การหาฉบับเต็ม และการดูแล vault
- ทุกสกิลของเราผ่าน `quick_validate.py` ของทางการ

## Repo ที่อ่าน

| กลุ่ม | Repo | ใกล้เราแค่ไหน |
|---|---|---|
| ทางการ | anthropics/skills · anthropics/claude-plugins-official · สกิลตัวอย่าง deep-research, learn, skill-creator | แนวปฏิบัติการเขียนสกิล evals plugin |
| paper | 917Dhj/DeepPaperNote · Researchzy/researchzy-academic-skills (Apache-2.0) · KalarisLabs/research-agent-skills (MIT) · TaewoooPark/scholar-lab-radar · WenyuChiou/ai-research-skills · shakeebshaan/claude-code-quant-skills | ตรงกับโหมด 3 ของ paper-watch และขั้นเลือกของ idea-lab |
| second brain | AgriciDaniel/claude-obsidian · eugeniughelbur/obsidian-second-brain · smixs/autograph · iamtouchskyer/memex | ตรงกับ research-graph ด้านดูแล vault |

## รายการปรับ เรียงตามความเร่ง

### กลุ่ม ก: ควรทำก่อนเฟส crypto (ต้นทุนโตตามจำนวนการ์ดและไอเดีย)

| # | ปรับอะไร | ที่มา | แก้ไฟล์ของเรา |
|---|---|---|---|
| 1 | **แยก `ideas.md` เป็นไฟล์ละไอเดีย** ไฟล์ตอนนี้ 572 KB อ่านทั้งไฟล์ไม่ได้ ระหว่างนี้เพิ่ม `vault.py query show <id>` และ `brief` ให้อ่านทีละไอเดีย | memex `skills/memex-recall`, claude-obsidian `skills/wiki-query` | `ideas_tool.py`, `vault.py`, idea-lab SKILL |
| 2 | **สคริปต์ตรวจคำพูดและตัวเลขกับต้นฉบับ** ให้เกรด EXACT / INTERLEAVED / PARTIAL / ABSENT ตัวเลขต้องอยู่ในหน้าที่อ้าง ตัวเลขที่เราคำนวณเองติดป้าย | researchzy `researchzy-reference-check/scripts/quote_match.py`, kalarislabs `skills/paper-card/scripts/check_card.py` | ใหม่ `paper-watch/scripts/check_quotes.py` |
| 3 | **ผู้ตรวจที่ไม่ได้เขียนการ์ด** ข้ออ้างนับว่าตรงต้นฉบับเมื่อห้าอย่างตรง: ตัววัดและหน่วย กลุ่มตัวอย่าง ประชากร ทิศ และเงื่อนไข | researchzy `references/claim-check.md`, DeepPaperNote `references/final-quality-review.md` | paper-watch SKILL, frontmatter `reviewed:` |
| 4 | **ไล่หาฉบับเต็มหลายแหล่งและบันทึกทุกครั้งที่ลอง**: arXiv → OpenAlex `locations[]` ทุกรายการ → Unpaywall → Semantic Scholar → CORE → หน้าผู้เขียน ตรวจว่าไฟล์เป็น PDF จริง ชื่องานตรง และบอกว่าอ่านฉบับไหน (submitted / accepted / published) ตอนนี้ `fetch_openalex.py` อ่านแค่ `best_oa_location` | researchzy `researchzy-download`, kalarislabs `skills/fulltext-acquisition` | ใหม่ `paper-watch/scripts/fetch_fulltext.py` |
| 5 | **กันความล้มเหลวเงียบของ API**: arXiv ตอบ HTTP 200 พร้อม entry ชื่อ "Error" และตอบ 429 เป็นข้อความธรรมดา | kalarislabs `skills/paper-lookup/references/arxiv.md` | `fetch_arxiv.py`, `fetch_openalex.py` |

### กลุ่ม ข: โครงสร้างสกิล (ตามแนวทางของทางการ)

| # | ปรับอะไร | ที่มา |
|---|---|---|
| 6 | description ใส่ "ไม่ใช้เมื่อ" กันชนกับ deep-research, knowledge-book, pdf และย้ายกฎการทำงานออกจาก description ไปไว้ในเนื้อ | `/mnt/skills/examples/learn/SKILL.md`, skill-creator "Description Optimization" |
| 7 | evals ของแต่ละสกิล ทดสอบกฎของเราเอง เช่น บล็อกที่ไม่มีทฤษฎียังได้การ์ด ไม่มีการจัดอันดับไอเดีย คำตอบ "ควรทดสอบอะไรก่อน" ไม่ใช้จำนวนการอ้างอิง | skill-creator `references/schemas.md`, `claude plugin eval` |
| 8 | แยกการคิดกับการตัดสินด้วย agent จริง: `idea-expander` อ่านได้แค่ส่วนบรรยาย `idea-auditor` ใช้ในขั้น 5 และคำตัดสินสามแบบออกจากสคริปต์ | plugin `math-proof` (agents และ ledger) |
| 9 | ไฟล์กฎกลางแทนการเขียนซ้ำในสามสกิล เช่น "จากความจำ ยังไม่ได้ตรวจ", ตัวเลขนับต้องพิมพ์จากโค้ด, "ค้นไม่เจอ" ไม่เท่ากับ "ไม่มี" | plugin `claude-for-manufacturing/shared/` |
| 10 | ภายหลัง: รวมเป็น plugin เดียว ย้าย `watchlist.md` ไป `research/` ก่อน และให้ hook รัน `sync` กับ `lint` หลังแก้ vault | `plugin-dev/skills/plugin-structure` |

### กลุ่ม ค: ดูแล vault

| # | ปรับอะไร | ที่มา |
|---|---|---|
| 11 | `aliases:` ให้ลิงก์ภาษาไทยหาโน้ตชื่ออังกฤษได้ · ซ่อมลิงก์อัตโนมัติเฉพาะเมื่อตรงชื่อเป๊ะ ที่เหลือเสนอให้คนยืนยัน | obsidian-second-brain `scripts/heal_links.py` |
| 12 | เสนอขอบจากข้อความ เช่น ช่อง "ข้อมูลที่ต้องใช้" ของไอเดียที่เอ่ยชื่อชุดข้อมูล (เสนอเท่านั้น) | autograph `graph.py`, memex `src/lib/suggest-links.ts` |
| 13 | ตรวจการ์ดซ้ำด้วย DOI / arXiv / OpenAlex ข้ามการ์ด และค้นก่อนสร้างโน้ตใหม่ | autograph `references/update-in-place.md` |
| 14 | `verified: YYYY-MM-DD` ในโน้ตข้อมูล lint เตือนเมื่อเก่า และบันทึกประวัติเมื่อการเข้าถึงเปลี่ยน | obsidian-second-brain `scripts/freshness_lint.py` |
| 15 | ขอบ `supports` / `contradicts` ต้องมีคำพูดจากการ์ด และ lint ตรวจว่าคำพูดนั้นอยู่ในการ์ดจริง | obsidian-second-brain `scripts/verify_quotes.py` |
| 16 | เฟส 5: `vault.py review` เขียนรายงานสิ่งที่เปลี่ยนตั้งแต่รอบก่อน · เฟส 4: หน้า HTML ไฟล์เดียว ไม่ใช้ CDN ทุก node ขนาดเท่ากัน | memex `memex-organize`, `src/commands/serve-ui.html` |

### กลุ่ม ง: การ์ดและไอเดีย

| # | ปรับอะไร | ที่มา |
|---|---|---|
| 17 | คำถามบังคับตามชนิดงาน เช่น empirical asset pricing: กรองหุ้นเล็กไหม ถ่วงน้ำหนักแบบไหน แยกช่วงหลังตีพิมพ์ไหม ต้นทุน · ML: lookahead · บทความสายปฏิบัติ: มีโค้ดไหม · เขียนว่า "งานไม่ได้รายงาน X" ไม่ใช่ "ผู้เขียนละเลย" | DeepPaperNote `references/paper-types.md`, researchzy `evidence-boundary.md` |
| 18 | บันทึกการค้นงานที่ใกล้ที่สุดเมื่อผู้ใช้เลือกไอเดีย ผลไปอยู่ใน "คำถามตอนทดสอบ" ไม่ใช่ตัวตัดสิน "มีคนทำแล้ว" ต้องระบุงาน | researchzy `researchzy-ideas/references/novelty.md` |
| 19 | ติดตามงานใหม่ของผู้เขียนการ์ดเดิม (ตามสายที่มา ไม่ใช่ความดัง) | scholar-lab-radar `scripts/collect.py` |

## สิ่งที่ไม่ลอก

- เรียงงานตามจำนวนการอ้างอิง (kalarislabs `literature-review`, wenyuchiou) ขัดกฎข้อ 1 ของ paper-watch
- ให้คะแนน แนะนำ หรือตัดไอเดีย (researchzy `rate` / `recommend`, kalarislabs brainstorming) ขัดขั้น 2 ของ idea-lab
- คำตัดสินที่มีเกณฑ์ตัวเลขไม่มีที่มา (shakeebshaan SHIP / FIX / SCRAP)
- ลดความสำคัญโน้ตตามจำนวนครั้งที่ถูกเปิด หรือขยาย node ที่มีลิงก์มาก (autograph, obsidian-second-brain) เป็นการจัดอันดับตามความนิยม
- embeddings, reranker, API เสริมข้อมูลด้วย LLM ภายนอก และฟีเจอร์เฉพาะโปรแกรม Obsidian
- ไม่ทำการ์ดจากบทคัดย่อ (DeepPaperNote) เราตั้งใจเก็บ `check: abstract` ไว้

## Repo ที่คุณภาพต่ำกว่าจำนวนดาว

- shakeebshaan/claude-code-quant-skills: checklist สั้นหกชุด เกณฑ์ไม่มีที่มา ไม่มีแหล่ง paper crypto
- claude-obsidian: ขั้นตอนเยอะ แก่นจริงเล็ก
- obsidian-second-brain: SKILL.md ยาว 1,479 บรรทัด แต่สคริปต์ `heal_links.py`, `verify_quotes.py`, `freshness_lint.py` คิดมาดี

## ต้องถามผู้ใช้

- **Unpaywall ต้องใช้อีเมลจริง** ตอนเรียก API การส่งอีเมลของผู้ใช้ไปบริการภายนอกต้องได้รับอนุญาตก่อน หรือใช้อีเมลอื่นที่ผู้ใช้ให้
- CORE ต้องมี key ฟรี และ Semantic Scholar ใช้ได้โดยไม่มี key แต่โดนจำกัดบ่อย
