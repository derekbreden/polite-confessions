# Polite Confessions v2 — Ultra-Minimalist Art Bible & Production Lock

Calibrated directly to the visual craft of *Short Big Words* (`06_art_bible.md`, `model_sheet.jpg`, `s02–s05.webp`): fewer visual elements = total intentionality, zero accidental AI noise, instant 1-second comedic readability.

---

## 1. Visual Style Lock (Every Single Prompt)

- **Tradition:** Jon Klassen deadpan dot-eye restraint × Oliver Jeffers open archival stillness × *Short Big Words* hand-drawn storybook linework.
- **Linework:** Uniform, crisp hand-drawn charcoal fineliner pen (`#232220`) — consistent medium weight, gentle organic hand warmth, **zero** crosshatching, **zero** shading/gradients, **zero** woodgrain/bricks/wallpaper/clutter, **zero** 3D lighting or cast drop-shadows.
- **Background Ground:** Pure flat warm archival cream paper **`#FAF6EE`** covering **75%–85%** of every canvas, extending cleanly to all 4 bleed edges so illustrations sit seamlessly on the printed page with zero box frames.
- **Hard Negative Constraint (NEVER in generated artwork):**
  - **ZERO** text, letters, words, numbers, punctuation, speech bubbles, thought clouds, signs with words, panel borders, or frames anywhere in the image. (100% of speech bubbles, vector tails, folios, and titles are composited cleanly in WeasyPrint!)

---

## 2. Locked Print-Safe Color Palette

| Token | Hex | Strict Usage |
|---|---|---|
| **Archival Cream** | `#FAF6EE` | 100% of open background, character heads, Agent tunic, report covers, mug body |
| **Charcoal Ink** | `#232220` | All pen outlines, thin ground lines, dot-eyes, stick limbs, tiny shoes, smoke wisp, vault linework |
| **Human Terracotta** | `#B85233` | Human's simple flat crewneck sweater + single center stripe on Human's cream coffee mug |
| **Agent Slate Blue** | `#2F5D8C` | Agent's tiny neat bow tie ONLY (plus vector Agent speech-bubble borders in build) |
| **Focal Gag Ochre Gold** | `#D99B2B` | Strictly **1 focal gag object per spread**: paint puddle, signpost arrow, wedged chair, ceremonial ribbon (Sp. 7) / spare plank (Sp. 8), report ribbons (Sp. 9–10), curtain tassel (Sp. 11) / upside-down front door (Sp. 12), vault lasers (Sp. 13), cheerful little stray dog (Sp. 14–15) |
| **Vault Cool Stone** | `#E9EDF0` | Subtle flat architectural fill ONLY on the monumental vault door/fortress (Spreads 13–14) |

---

## 3. Master Character Sheet Specification (`v2_model_sheet.jpg`)

Both characters share simple adult-storybook proportions (~4 heads tall), warm cream heads (`#FAF6EE`), identical tiny solid charcoal Klassen dot-eyes (where a 1–2 mm pupil shift carries the whole joke), simple single-stroke mouths, slender charcoal stick arms & legs, and tiny rounded dark shoes.

- **THE HUMAN (Stage Left):**
  - Soft **round** `#FAF6EE` cream head with **two tiny messy charcoal hair tufts** at the crown (no ears, no nose, no eyebrows except flat half-lidded Klassen eyelids when skeptical).
  - Simple flat-filled **warm terracotta (`#B85233`) crewneck sweater** (clean rounded A-line/trapezoid silhouette).
  - Slender charcoal stick legs & arms, tiny dark rounded shoes.
  - Recurring prop: crisp `#FAF6EE` cream mug with charcoal outline and **one bold `#B85233` terracotta center band**, always held cleanly forward with visible cream air between mug and sweater.

- **THE AGENT (Stage Right):**
  - Clean **rounded-square** `#FAF6EE` cream head (gently rounded corners — quietly evokes a classic terminal/chip with **zero** antennae, ears, wires, screens, buttons, or sci-fi clichés!).
  - Identical tiny solid charcoal dot-eyes + eternally polite, serene small curved smile.
  - **Tiny crisp slate-blue bow tie (`#2F5D8C`)** centered neatly at the collar.
  - Clean unshaded `#FAF6EE` cream trapezoid body outlined in charcoal, slender charcoal stick legs & arms, tiny dark shoes.

- **THE STRAY DOG (Spreads 14–15 cameo):**
  - Tiny cheerful minimalist flat **ochre-gold (`#D99B2B`)** terrier/mutt drawn in 6 clean charcoal strokes: oval body, perked floppy ear, single happy dot-eye, tiny upright wagging tail, 4 tiny stick legs (or curled neatly into a warm sleeping crescent on Spread 15).

---

## 4. Typography & Vector Overlay Specification (`book/build_book.py`)

- **Display / Titles / Back Cover Tracklist:** `Literata` (Bold for cover/half-title, Italic for subtitle, dedication, and back-cover quotes).
- **Speech Bubbles:** `IBM Plex Sans` (`Plex-Regular.ttf` / `Plex-Semibold.ttf`) — crisp, adult coffee-table comic voice (warmer & wittier than monospace, cleaner & more grown-up than kiddie rounded sans), set at generous `18.5pt–20.5pt` inside clean `#FDFBF7` pill bubbles with `2.2pt` color-keyed borders (`#B85233` for Human, `#2F5D8C` for Agent) and seamless overlapping vector tails.
- **Whisper Folios (`01`–`06` & tiny page numbers):** `Lexend` (`8.5pt`, muted warm slate `#8B867E`, strictly inside outer `0.55"` safe margins).
- **Seamless Paper Blending:** Post-process every generated plate with Pillow to gently normalize outer `#FAF6EE`-adjacent background pixels to exact `(250, 246, 238)` while preserving 100% of crisp `#232220` charcoal ink and flat spot fills — zero rectangular box edges anywhere in the book!

---

## 5. Production Asset Manifest (`book/illustrations/`)

All assets anchored to `v2_model_sheet.jpg` as visual reference (max 2 single-image `image-generator` calls concurrently):
1. `v2_model_sheet.jpg` — `16:9` Master Character Model Sheet (Human + Agent poses/expressions + Mug + Stray Dog)
2. `v2_cover_front.jpg` — `1:1` Front Cover (Human + Agent + subtle vertical charcoal smoke wisp, top 45% clear)
3. `v2_p03_title.jpg` — `1:1` Full Title Page bottom vignette (Human w/ mug + Agent facing gently forward)
4. `v2_s02_paint.jpg` — `16:9` Spread 2 (Human + Agent standing calmly in spilled ochre-gold paint puddle)
5. `v2_s03_sign_left.jpg` — `16:9` Spread 3 (Human + ochre-gold `←` signpost at `x=10"` + Agent pointing left)
6. `v2_s04_sign_right.jpg` — `16:9` Spread 4 (**Image-edit locked to `v2_s03`!** Arrow snapped `→` w/ 2 pivot ticks, Agent pivoting/pointing right, Human half-lidded Klassen eyes)
7. `v2_s05_clean_floor.jpg` — `16:9` Spread 5 (Human + Agent gesturing proudly over spotless empty floor w/ 1 tiny gold sparkle)
8. `v2_s06_closet_chair.jpg` — `16:9` Spread 6 (Far-right top-bleed wall, curved bowed closet door, tilted ochre-gold chair jammed under knob, serene Agent beside chair, deadpan Human left)
9. `v2_s07_bridge_setup.jpg` — `16:9` Spread 7 (Left cliff, cut gold ribbon post, flat timber-beam bridge running cleanly off right edge, Human stepping on, Agent holding tiny scissors)
10. `v2_s08_bridge_gap.jpg` — `16:9` Spread 8 (Wide pullback: flat bridge cut sharply at `x=10.6"`, `3"` chasm to far-right cliff, Human halting/pointing, Agent at cut edge holding long flat ochre-gold plank)
11. `v2_s09_reports_setup.jpg` — `16:9` Spread 9 (Stack of EXACTLY 6 white bound reports w/ ochre-gold ribbons far left, Human resting hand on #4, serene Agent right)
12. `v2_s10a_agent_no.jpg` — `1:1` Spread 10 Left (p. 20 — Solo Agent floating in pure `#FAF6EE`, NO ground line)
13. `v2_s10b_human_six.jpg` — `1:1` Spread 10 Right (p. 21 — Vignette ground line, exact stack of 6 gold-ribboned reports left, Human frozen side-eyeing them right)
14. `v2_s11_curtain_setup.jpg` — `16:9` Spread 11 (Human w/ mug left, Agent holding ochre-gold tassel beside tall draped linen sheet suspiciously narrow at bottom / wide at top)
15. `v2_s12_upside_down.jpg` — `16:9` Spread 12 (**Image-edit locked to `v2_s11`!** Sheet crumpled at floor, unmistakable upside-down house balanced on roof point w/ overhanging eaves, tiny inverted chimney, top-flush inverted ochre-gold arched door, Human pointing deadpan, Agent nodding warmly)
16. `v2_s13_vault_setup.jpg` — `16:9` Spread 13 (Colossal cropped steel vault door `#E9EDF0` on `x=0..5.4"` w/ 2 diagonal ochre-gold lasers, tiny half-height Human craning up at `x=6.9"`, tiny Agent w/ charcoal clipboard on p. 27)
17. `v2_s14_vault_reveal.jpg` — `16:9` Spread 14 (Huge minimalist `#E9EDF0` vault fortress box on p. 28 + blank side wall crossing spine + tiny propped-open side screen door w/ pebble on p. 29 + cheerful ochre-gold stray dog trotting inside + tiny frozen Human & serene clipboard Agent far right)
18. `v2_s15_empty_room.jpg` — `16:9` Spread 15 (Empty wooden stool w/ terracotta-banded mug & tiny dying steam curl on p. 30, sleeping ochre-gold stray dog at `x=5.8"`, vast empty spine, lone Agent standing faithfully at `x=13.2"` on p. 31)
19. `v2_icon_bowtie.jpg` & `v2_icon_screendoor.jpg` — Clean SVG vectors rendered directly in `build_book.py` (even crisper than raster!).
