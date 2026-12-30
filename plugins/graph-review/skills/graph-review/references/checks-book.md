# Book checks B1–B8

Contents: What the graph is · B1 Dangling reference · B2 Unreachable page · B3 Term used before the chapter that defines it · B4 Term defined more than once · B5 Glossary-box term not in the chapter body · B6 Reading order · B7 Chapter without a glossary box · B8 Impact of an edit (`--changed`)

## Summary of all checks

| Code | What it checks | Level |
|---|---|---|
| B1 | Dangling reference: an `href` or `<code>chapter-name</code>` with no file and not a listed external book · an anchor `#id` the target page lacks | error · warn |
| B2 | Page unreachable by links from `roots` (only the "entrance" of each group is reported) | warn |
| B3 | Term used before the chapter that defines it (info if the first use has a forward pointer nearby) | warn · info |
| B4 | Term defined in more than one chapter (warn within one book, info across books) | warn · info |
| B5 | Glossary-box term not found in the chapter body | info |
| B6 | Adjacent chapters in the reading order with no link from one to the next · chapter not in the contents page | warn · info |
| B7 | Chapter without a glossary box (B3–B5 cannot check it) | info |
| B8 | Impact of an edit: which pages to recheck (`--changed`) | — |

Every check runs on the same graph, built by `extract_book.py`.

## What the graph is

**Nodes**

| Node | What it is |
|---|---|
| `page:<stem>` | `.html` file in `docs/`. A book's chapters have `book` and `order` (reading order, starting at 0) |
| `term:<name>` | Term from the `📖 ศัพท์ใหม่ในตอนนี้` box. Terms that share an alias merge into one node (union-find) |
| `ext:<stem>` | External book per `external` in config |
| `missing:<…>` | Target that does not exist |
| `file:<…>` | File that exists but lies outside `docs/` |

**Edges**

| Edge | Meaning |
|---|---|
| `links_to` | Clickable `<a href>` |
| `refers_to` | `<code>stem</code>` that looks like a chapter name |
| `defines` | Chapter → term in that chapter's box |
| `mentions` | Page → term that appears in the page body |

### Reading the glossary box

Three formats are supported:

1. `<strong>term</strong> = definition · …` Used in math, pillars and nq. The definition may contain `·`, because the strong tags mark the term's boundaries
2. `🔴 <strong>label:</strong> term (definition) · …` Used in theory and pillars
3. `⚪ <strong>คำอื่นไว้เปิดอ้างอิง:</strong> term · term` The `reference` tier, which B5 does not check

**Aliases of a term**
- Parentheses inside `<strong>` count as an alias when they hold an abbreviation or a pure translation in the other language, e.g. `(IV)` or `(base rate)`; `(ของ edge)` does not count
- `a/b` splits into two names, but `Local/Stochastic Vol` becomes `Local Vol` and `Stochastic Vol`
- `a/b/c` is treated as a list and not split

### Matching term uses

- **Not counted:** `<code>`, `<pre>`, `<head>`, boxes whose title starts with 📖 · 🧭 เส้นทางอ่าน · 📚 · 🔗, `.pq` and the "จบ Part" footer (configurable in config `mentions`)
- **Tags in the body:** Inline tags (`<strong>`, `<abbr>` …) are removed, so a Thai word with a tag in the middle still matches. Block-level tags become paragraph edges
- **English:** Must match at word boundaries. Abbreviations with ≥ 2 capitals (GARCH, VaR) match case-sensitively; other words ignore case. A name needs at least `min_latin` letters (default 3), so 2-letter abbreviations like IV and ES are not matched, because they collide with Roman numerals
- **Thai:** No word boundaries to check, so it relies on the minimum length `min_thai` (default 4)
- **Nested terms:** Both terms count, e.g. "Gaussian copula" also counts as a use of "copula"

---

## B1 Dangling reference — error / warn

- **Definition:** A `links_to` or `refers_to` edge pointing to a `missing:` node is an error. A `links_to` with an `#anchor` for which the target page has no such `id` or `name` is a warn
- **Watch for false positives:** `<code>` counts as a chapter reference only when the name is an existing file, matches `external`, or ends like a chapter (`-partN`, `-chN`). If it is a book in another repo, add it to `external` instead of ignoring each spot
- **Fix:** Correct the file name, or remove the reference

## B2 Unreachable page — warn

- **Definition:** A page that BFS along `links_to` edges from `roots` cannot reach
- **Fewer duplicate reports:**
  - Finds the SCCs of all unreachable pages, then reports only the SCCs that no other unreachable page links into (the "entrances"), saying how many more pages a link to that one entrance would open
  - Lone chapters of the same book merge into one finding per book (`B2|book:<id>`)
- **Fix:** Link the entrance page from the first page, or make a contents page for the book
- **If intended:** For a page deliberately left unlinked, e.g. a pilot or draft file, ignore it with a reason

## B3 Term used before the chapter that defines it — warn / info

- **Definition:** Within one book, if the chapter at position j has a `mentions` edge to a term whose first defining chapter is at position k, and j < k, it counts as B3
- **Level:** If the first use has a forward pointer (`forward_pointer` in config, e.g. "เจอกันใน", "จะกางเต็มใน Part III", "(เล่ม 2 · …)") in the same paragraph within 150 characters, it drops to info
- **Not checked:** Chapters in the book's `preview`: intro chapters that deliberately preview the whole book, e.g. theory-part1
- **Common false positives:**
  - Same word, different meaning, e.g. spread, skew, "Discount Factor" in "Stochastic Discount Factor", "var swap"
  - Symbol tables
  - A map or mini contents in an intro chapter
- **If it is a real problem, three fixes:**
  - Add a short explanation at the first use, with a pointer to the chapter that teaches it
  - If this chapter really teaches the term (it has an explanatory paragraph), move the term into this chapter's box
  - Avoid the word until the chapter that teaches it

## B4 Term defined more than once — warn / info

- **Definition:** A term node with `defines` edges from more than one chapter. Within one book it is a warn, because it breaks Write Once. Across books it is an info, because each book can be read on its own
- **Watch for false positives:** union-find merges terms that share an alias. If two genuinely different terms were merged, check `--where` before concluding
- **Fix:** Keep the definition in the first chapter that teaches it; later chapters refer to it with `<code>original-chapter</code>`
- **Home-pointer items:** To keep the term in a later chapter's box (e.g. it is a key term of that chapter), write a pointer in the item:
  `term (↩ <code>original-chapter</code> — …)`, or in an intro chapter that previews ahead, `term (… → <code>chapter-that-teaches-it</code>)`
  Items containing `↩ <code>` or `→ <code>` do not count as definitions (excluded from B3–B5)
- Words inside `<nav>` tags (next-chapter/contents links) do not count as term uses, because they are navigation labels, not chapter body

## B5 Glossary-box term not in the chapter body — info

- **Definition:** A core-tier term with a `defines` edge from chapter p but no `mentions` edge from p. Terms whose names are too short to match reliably are skipped
- **False positive:** The body uses a shortened form of the name, e.g. "Sortino" instead of "Sortino ratio"
- **A signal worth noting:** If a B5 for chapter p comes paired with a B3 that uses the same term in an earlier chapter, the glossary box is usually in the wrong chapter (example: ราคาใช้สิทธิ์ in nq-part5 and nq-part6)

## B6 Reading order — warn / info

- **Definition:**
  - Reading order comes from `order` in config, or from the order of links in the `order_from` page. With neither, chapters sort by file name in natural sort
  - An adjacent chapter pair (k, k+1) with no `links_to` edge from k to k+1 is a warn
  - If the whole book has no links between adjacent chapters, they merge into one finding `B6|book:<id>`
  - A chapter not in the table of contents is an info
- **Good to know:** Reading order need not match the file numbers, e.g. math reads 1, 2, 3, 6, 7, 4, 5, …

## B7 Chapter without a glossary box — info

Tells you which chapters B3–B5 cannot cover. To make them checkable, add a glossary box per `knowledge-book`

## B8 Impact of an edit (`--changed`)

For an edited page P, it reports two groups:
- Pages with a `links_to` or `refers_to` edge to P
- Pages with a `mentions` edge to a term P defines

One hop is enough, because the question is "which other pages must I re-read", not a walk of the whole graph
