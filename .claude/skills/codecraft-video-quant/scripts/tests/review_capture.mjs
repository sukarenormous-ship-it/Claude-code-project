// Opens review.html in a real browser and exercises the capture loop.
// Usage: node review_capture.mjs <review.html> <screenshot.png>   (exits non-zero on failure)
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
const require = createRequire(import.meta.url);
const pw = require("playwright");
const [file, shot] = process.argv.slice(2);
const fail = (m) => { console.error("FAIL " + m); process.exit(1); };
const browser = await pw.chromium.launch();
const context = await browser.newContext({ viewport: { width: 1200, height: 800 } });
const page = await context.newPage();
const errors = [], requests = [];
page.on("pageerror", (e) => errors.push(e.message));
page.on("request", (r) => { if (/^https?:/.test(r.url())) requests.push(r.url()); });
await page.goto(pathToFileURL(file).href);
const notes = page.locator("#notes");
const seek = (t) => page.evaluate((t) => window.review.seek(t), t);

await seek(5.0);
await page.keyboard.press("t");
if (!(await notes.inputValue()).includes("[00:05.0 | s02 | ]")) fail("t key: " + (await notes.inputValue()));

// after capture the cursor waits inside the brackets, so the note is typed straight in
await page.keyboard.type("text too small");
if (!(await notes.inputValue()).includes("[00:05.0 | s02 | text too small]")) fail("typing: " + (await notes.inputValue()));

// a second capture goes on its own line; 'ะ' is the T key on a Thai keyboard
await page.locator("body").click({ position: { x: 5, y: 5 } });
await seek(1.2);
await page.evaluate(() => document.dispatchEvent(new KeyboardEvent("keydown", { key: "ะ", code: "KeyT", bubbles: true })));
const lines = (await notes.inputValue()).trim().split("\n");
if (lines.length !== 2 || lines[1] !== "[00:01.2 | s01 | ]") fail("Thai layout: " + JSON.stringify(lines));

// clicking a scene jumps to its start
await page.locator('[data-scene="s02"]').click();
const t = await page.evaluate(() => window.review.time());
if (Math.abs(t - 3.5) > 0.05) fail("scene button went to " + t);

// phone width: no sideways scrolling
await page.setViewportSize({ width: 390, height: 844 });
if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) fail("overflows at phone width");
await page.setViewportSize({ width: 1200, height: 800 });
if (shot) await page.screenshot({ path: shot });
if (errors.length) fail("page errors: " + errors.join("; "));
if (requests.length) fail("went online: " + requests.join(", "));
await browser.close();
console.log("ok");
