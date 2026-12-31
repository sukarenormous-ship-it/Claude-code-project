---
name: quant-owl-mascot-prompts
description: Character bible and ready-to-use image generation prompts for the Quant Explainer Owl Mascot (Light Editorial Clean 2D Vector style), aligned with the codecraft-video-quant skill.
version: 2026-12-31
theme: Light Editorial (#F8FAFC)
---

# Quant Owl Mascot — Character Bible & Prompt Pack

Use this file to keep the channel mascot 100% consistent across videos, character sheets, thumbnails, and end cards. Always attach the locked reference image (your saved master picture, or one of the four kept in this folder: `think.jpg`, `explain.jpg`, `warn.jpg`, `ok.jpg`) when generating new poses.

## 1. Character Lock Spec (Never Drift)
- **Species & Proportions:** Cute, smart stylized cartoon owl; rounded head with neat ear tufts, large expressive eyes, warm taupe-gray (`#B8A99A`) and soft cream (`#F4EDE4`) plumage, small golden-ochre beak and feet.
- **Signature Glasses:** Thin dark slate (`#0F172A`) rounded-rectangular glasses.
- **Outfit:** Crisp white crew-neck t-shirt layered under a tailored dark navy-slate (`#0F172A` / `#1E293B`) structured overshirt jacket with slightly rolled-up sleeves.
- **Signature Marker (Left Chest):** Tiny minimalist sky-blue (`#0284C7`) rising line-chart lapel pin.
- **Art Style:** Clean 2D editorial vector illustration, flat soft cel-shaded colors, crisp uniform dark slate (`#0F172A`) outlines, no photorealistic textures, no messy shading.
- **Background Rules:**
  - For **standalone previews / thumbnails:** Solid off-white (`#F8FAFC`) with ultra-subtle light-gray dot grid.
  - For **video sprites / character sheets:** Pure solid white (`#FFFFFF`) or transparent PNG with generous margins and **no text/borders** for clean extraction into `codecraft-video-quant`.

---

## 2. Master Base Prompt (Hero Pose)

```text
Clean 2D editorial vector illustration of a cute, smart cartoon owl mascot for a modern tech and quant explainer YouTube channel, flat soft cel-shaded style with crisp dark slate (#0F172A) outlines. The stylized owl has warm soft taupe-gray and cream plumage, neat little ear tufts, big expressive intelligent eyes behind thin rounded-rectangular dark glasses, and a calm, friendly, slightly inquisitive expression. Wearing a crisp white crew-neck t-shirt under a tailored dark navy-slate (#0F172A) structured overshirt jacket with slightly rolled sleeves, and a tiny minimalist sky-blue (#0284C7) rising line-chart lapel pin on the left chest. Standing in a charming three-quarter pose, holding a sleek dark stylus pen in one wing-hand gesturing neatly as if pointing to a diagram. Clean solid off-white (#F8FAFC) background with an ultra-subtle faint light-gray dot grid, Light Editorial color palette, crisp vector silhouette, generous white space, no text, no clutter.
```

---

## 3. Four-Pose Character Sheet Prompt (Attach Reference Image)

Use with the locked master owl image as reference to generate all 4 core video beats in one 2×2 grid:

```text
Create a clean 2x2 character expression sheet featuring the exact same cartoon owl mascot from the reference image, keeping the identical plumage, ear tufts, thin rounded-rectangular glasses, white t-shirt, dark navy-slate overshirt jacket with rolled sleeves, tiny sky-blue rising line-chart lapel pin, and clean 2D editorial vector line art with flat cel-shading. Show 4 distinct full-body poses evenly spaced in a 2x2 layout on a pure solid white (#FFFFFF) background with generous margins, no borders, no grid lines, and no text:
- Top-left (Hook / Skeptical): One eyebrow raised curiously, one wing-hand resting thoughtfully on chin as if spotting a flaw in a chart.
- Top-right (Explain / Pointing): Friendly calm half-smile, holding the sleek dark stylus pen in one wing-hand pointing neatly to the side.
- Bottom-left (Warning / Trade-off): Serious attentive expression, leaning slightly forward with one wing-finger raised in a polite cautionary gesture.
- Bottom-right (Decision Rule / Confident): Warm reassuring smile, giving a confident thumbs-up gesture.
```

---

## 4. Individual Pose Prompts (For Single Sprites & Thumbnails)

Attach the master reference image and swap only the pose block:

### A. `owl_hook_skeptical` (Contrarian Hook)
```text
Keep the exact same cartoon owl mascot, outfit, glasses, sky-blue chart pin, and clean 2D editorial vector style from the reference image. Change the pose to a skeptical, inquisitive expression with one eyebrow raised and one wing-hand resting thoughtfully on the chin. Pure solid white (#FFFFFF) background, full body centered, no text.
```

### B. `owl_explain_stylus` (Mechanism / Flow Diagram)
```text
Keep the exact same cartoon owl mascot, outfit, glasses, sky-blue chart pin, and clean 2D editorial vector style from the reference image. Pose in a calm, friendly three-quarter stance holding a sleek dark stylus pen pointing smoothly upward-right toward a chart. Pure solid white (#FFFFFF) background, full body centered, no text.
```

### C. `owl_warn_risk` (Trade-off / Overfitting Warning)
```text
Keep the exact same cartoon owl mascot, outfit, glasses, sky-blue chart pin, and clean 2D editorial vector style from the reference image. Change the pose to a serious, focused cautionary expression with one wing-finger raised upright as if warning about risk. Pure solid white (#FFFFFF) background, full body centered, no text.
```

### D. `owl_rule_confident` (Decision Rule `DO / DON'T`)
```text
Keep the exact same cartoon owl mascot, outfit, glasses, sky-blue chart pin, and clean 2D editorial vector style from the reference image. Change the pose to a warm, confident smile giving a neat thumbs-up gesture. Pure solid white (#FFFFFF) background, full body centered, no text.
```

### E. `owl_cta_coffee` (End Card / Comment Prompt)
```text
Keep the exact same cartoon owl mascot, outfit, glasses, sky-blue chart pin, and clean 2D editorial vector style from the reference image. Change the pose to a relaxed friendly smile holding a minimalist dark slate coffee mug with one wing-hand and waving gently with the other. Pure solid white (#FFFFFF) background, full body centered, no text.
```

---

## 5. How the skill uses the owl

A pose of section 4 is a picture of the skill once it is cut out and kept in `assets/art/`. A scene names it, and the template sets its size and place:

| Pose (section 4) | Source picture here | Name in a scene |
|---|---|---|
| A. `owl_hook_skeptical` | `think.jpg` | `art:owl-think` |
| B. `owl_explain_stylus` | `explain.jpg` | `art:owl-explain` |
| C. `owl_warn_risk` | `warn.jpg` | `art:owl-warn` |
| D. `owl_rule_confident` | `ok.jpg` | `art:owl-ok` |
| E. `owl_cta_coffee` | not made yet | none |

In `timeline.json`, as the `picture` of `AskHook` or `EndCard`, or of the `rule` of `GuessCards`:

```json
{"id": "s01", "beat": "hook", "template": "AskHook",
 "props": {"lines": [{"text": "RSI เกิน 70 ให้ขาย"}], "question": "จริงไหม?", "picture": "art:owl-think"}}
```

The owl is never put over a chart, a number or the subtitles, and there is at most one in a scene (the rules: `references/channel.md`, "The owl").

**A new pose**, in the channel's repository: save the owner's picture (pure white background, full body, the taller the better: in the four here the owl is about 440 px tall) as
`owl/<pose>.jpg`, run `python3 assets/art/make/cut_owl.py <a folder>` from the skill's folder, look at `owl-<pose>.png` on a light and a dark background, copy it to `assets/art/`, and
add its line to `references/visual-system.md` and `references/channel.md`. From then on it is `art:owl-<pose>`.
