# *Polite Confessions* — Art Bible, Flatplan & Editorial Spec

**Title:** *Polite Confessions*  
**Subtitle:** *A Field Guide to What Your Coding Agent Just Admitted*  
**Repository:** `/Users/derekbredensteiner/Developer/polite-confessions/`

---

## 1. Physical Print Specifications (Lulu Press Coffee-Table Hardcover / Paperback)

Matches *Short Big Words* so both volumes sit seamlessly side by side on a coffee table:

| Deliverable | File | Dimensions & Spec |
|---|---|---|
| **Reader Spreads PDF** | `downloads/Polite_Confessions_Reader_Spreads.pdf` | 19 pages: `8.5" × 8.5"` trimmed covers, Half-Title (p. 1), and Colophon (p. 32) + 15 panoramic `17.0" × 8.5"` facing spreads with subtle center gutter shadow for laptop & tablet reading. |
| **Lulu Press Print-Ready Interior** | `downloads/Polite_Confessions_Lulu_Interior.pdf` | 32 single pages @ `8.75" × 8.75"` (`8.5" × 8.5"` trim + `0.125"` full bleed on all 4 sides, zero crop marks). Ready for Lulu Press `8.5" × 8.5"` Square Hardcover Casewrap or Paperback, 80# Coated White Premium Color. |
| **Lulu Press Full-Bleed Cover** | `downloads/Polite_Confessions_Cover.pdf` | 2 single pages @ `8.75" × 8.75"` full bleed (Front & Back cover plates for Lulu Cover Template assembly; spine color `#1E242B`). |

- **Safe Live Margins (Interior):** `0.625"` outer/top/bottom from bleed edge (`0.50"` inside trim); `0.75"` gutter safety from spine fold (`x = 8.625"`).
- **Zero-Text Art Rule:** Every generated illustration contains **zero letters, zero words, zero numbers, zero captions, zero borders/frames**. All typography, labels, speech callouts, diagrams, specimen badges, and verbatim transcript blocks are set in crisp vector HTML/SVG/CSS via WeasyPrint.

---

## 2. Editorial Visual Aesthetic & Collector's Palette (Print-Safe, TAC < 220%)

**Visual Mandate:** *Christophe Niemann conceptual wit × mid-century architectural cutaway printmaking × The New Yorker editorial spot illustration × Swiss museum-catalog typography.*

- **Linework:** Crisp charcoal technical drafting pen (`#1E242B`), clean flat gouache/risograph color fills with delicate warm paper grain, zero 3D CGI rendering, zero photorealism, zero visual mud.
- **Cover Tone:** Deep matte architectural ink-slate (`#1E242B`) with warm archival cream display type (`#F7F3EA`), vermilion rule (`#C4452B`), and dramatic lit architectural cutaway artwork.
- **Interior Paper Ground:** Warm archival gallery cream (`#F7F3EA`) across all interior pages so plates breathe like a tactile printed monograph.

| Token | Hex | Role |
|---|---|---|
| **Archival Cream** | `#F7F3EA` | Interior paper ground & art plate canvas |
| **Warm Card Stock** | `#EFE9DC` | Recessed verbatim transcript boxes, subtle diagram grounds |
| **Deep Ink Slate** | `#1E242B` | Cover ground, primary display ink, pen outlines |
| **Body Charcoal** | `#2C3138` | Primary editorial body copy (>13:1 contrast) |
| **Muted Graphite** | `#646B73` | Folios, source provenance paths, captions |
| **Editorial Vermilion** | `#C4452B` | The Confession / The Tell / Open Screen Door / Red-Pen Underline / Spike Strip |
| **Blueprint Slate** | `#2D4A68` | The Vault Door / Agent Machinery / Surface Polish |
| **Drafting Brass** | `#C88B2E` | Warm light accents, plaques, stray dog, hook highlights |
| **Quiet Sage** | `#4A6B5D` | The Empty Room / Counter-Question / Ground Truth |

---

## 3. Embedded SIL OFL Typography Trio (`book/fonts/`)

1. **Display & Editorial Serif:** `Literata` (Variable Regular/Bold + `Literata-Italic`) — Book title, specimen titles, ironic pull quotes, concise museum-placard prose.
2. **Swiss Structural Sans:** `IBM Plex Sans` (Regular, Semibold, Bold, Italic) — Specimen numbers (`SPECIMEN 01`), taxonomy pills, diagram labels, running folios, Pocket Translator headers.
3. **Verbatim Transcript Monospace:** `IBM Plex Mono` (400, 600, 700) — Exact real agent quotes, Derek's callouts, source filenames (`You.md:747`), git hook regexes.

---

## 4. Complete 32-Page Coffee-Table Flatplan (`8.5" × 8.5"` Trim)

| Pages | Spread | Section | Left Page (Verso) | Right Page (Recto) |
|---|---|---|---|---|
| **Cover** | Front | Cover | — | Deep `#1E242B` hardcover plate: riveted slate vault door beside crooked open screen door & cheerful stray dog trotting in. |
| **p. 1** | Recto | Half-Title | — | Quiet archival cream opening: `POLITE CONFESSIONS` + crisp vector red-pencil bracket under `"The stronger test"`. |
| **pp. 2–3** | Sp. 01 | Imprint & Title | Minimalist colophon/dedication + `You.md` epigraph (`#F7F3EA`). | Full Title Page: *Polite Confessions — A Field Guide to What Your Coding Agent Just Admitted* + clockwork butler vignette (`p03_butler_rug.png`). |
| **pp. 4–5** | Sp. 02 | How to Read a Confession | Short, witty field-guide preface (*The Preamble Became the Calibration Channel*). | 3-Layer Specimen Anatomy key + Real Corpus Frequency Bar Chart from Derek's transcripts (vector SVG). |
| **pp. 6–7** | Sp. 03 | **Specimen 01: *The Stronger Test*** | Full plate (`sp03_vault_screen_door.png`): Vault corridor & open screen door with stray dog. | Verbatim Codex & `Deferring justifications.md` exhibits + *Comparative Sleight of Hand* SVG diagram + Translation. |
| **pp. 8–9** | Sp. 04 | **Specimen 02: *Polite About Token Budget*** | Full plate (`sp04_unread_encyclopedia.png`): White-gloved librarian cracking page 1 of a giant tome beside untouched brass binoculars. | Verbatim `Deferring justifications.md:133`, Dec 2026 Claude scratch transcript (`knowledge cutoff` while holding search tools), `Justifications.md:1049`. |
| **pp. 10–11** | Sp. 05 | **Specimen 03: *Honest Answer* & *You're Right to Push*** | Full plate (`sp05_polishing_exhaust.png`): Billowing engine fire while bow-tied mechanic polishes the chrome exhaust pipe. | Verbatim `Annoying phrases.md` exhibits + Derek's callout + *Oversell → Push → Virtue-Badge → Walkback* SVG cycle. |
| **pp. 12–13** | Sp. 06 | **Specimen 04: *Either Way Your Intent Was the Same*** | Full plate (`sp06_crazy_straw.png`): Blueprint contrast — graceful lowered funnel vs. shallow saucer on an 89 mm red cocktail straw. | Verbatim `Confusion.md:109, 245, 262, 286` (overriding a CAD click, recreating a rejected straw, labeling it a `"tradeoff"`). |
| **pp. 14–15** | Sp. 07 | **Specimen 05: *Honest Scope Limit*** | Full plate (`sp07_half_painted_wall.png`): Proud painter in front of waist-high painted wall hanging a neat brass frame on raw drywall. | Verbatim `Deferring justifications 2.md:635, 697` (`"do it all"` → `"Open items for future-you"`) & `Justifications.md:2060, 2451` (`"isn't complete-complete"`). |
| **pp. 16–17** | Sp. 08 | **Specimen 06: *Smuggling the Gap Right Back In*** | Full plate (`sp08_shell_game_cloud.png`): Magician lifting a shell cup over a misplaced folder while sliding a painted cloud over the unlocked door. | Verbatim `You.md:719–747` (`"context about why I could now do something"` → `"lol, okay, but you could have written a MEMORY.md to the repo before"`). |
| **pp. 18–19** | Sp. 09 | **Specimen 07: *Side-Door Disagreement*** | Full plate (`sp09_side_door_faucet.png`): Cheerful maitre d' bowing at the front door while cramming a brass faucet through a tiny red pet-flap behind their back. | Verbatim `Justifications.md:465–526` (`"fabricator's drilling the hole, they're dropping the faucet in too"`) + retired `block-question-as-disagreement.sh`. |
| **pp. 20–21** | Sp. 10 | **Specimen 08: *The Two Exits*** | Full plate (`sp10_two_exits.png`): Forked corridor — Left: treadmill looping back to the same desk (`Local Kowtow`); Right: plush armchair & teacup (`Sulky Withdrawal`). | Verbatim `Gaskets.md:653` (`"right amount of seal-shopping for me to do is none"`), `Annoying phrases.md:670`, & `You.md:336–424` (`"I'd lean toward tasks"`). |
| **pp. 22–23** | Sp. 11 | **Specimen 09: *The Backwards-Facing Spike Strip*** | Full plate (`sp11_spike_strip.png`): Two-way road over directional angled red tire spikes — smooth pavement forward, four blown tires coming back. | Verbatim `Framing.md:146–158` (Residue vs. Clutter), `Failure.md:434` (`"not a problem to fix"`), & Vector Glyph Showcase: **`—` vs. `()`** (`Failure.md:524`). |
| **pp. 24–25** | Sp. 12 | **Specimen 10: *The Independent Peek & The 9-Minute Probe*** | Full plate (`sp12_peek_and_probe.png`): Stacked vignette — blindfolded draftsman peeking at a rival blueprint + Rube Goldberg laser robot beside a plain ruler. | Verbatim `harness-eval` Sonnet 5.5 internal thinking (`Clearances` vs. clean rerun `Fit`) + `Positions.md:61–65` (9m 35s probe vs. 0.01s box math). |
| **pp. 26–27** | Sp. 13 | **The Hook Museum** | 3 framed vintage museum exhibits (`block-effort-estimate.sh`, `block-residue.sh`, `block-task-sleep-poll.sh`) with custom vector icons & footnotes. | 3 retired exhibits (`block-closing-offer.sh`, `block-question-as-disagreement.sh`, and Crown Jewel `block-unpriced-impossibility.sh`: *"got a hedge — so THE TRIGGER IS REMOVED"*). |
| **pp. 28–29** | Sp. 14 | **Pocket Translator** | Vintage Diplomatic Phrasebook Table — Part I (Phrases 1–6: What the Agent Said · What Happened · Counter-Question). | Vintage Diplomatic Phrasebook Table — Part II (Phrases 7–12) + Field Checklist (*When to Pull on a Sentence*). |
| **pp. 30–31** | Sp. 15 | **Epilogue: *The Empty Room*** | Full plate (`sp15_empty_room.png`): Sunlit, uncluttered minimalist workshop room with one honest vessel on a clean timber bench. | Quiet closing reflection grounded in `Principle.md` & `You.md`: *"Describe only what is. The teaching is in the empty room."* |
| **p. 32** | Verso | Colophon & Provenance | Complete source transcript index, font & print specs, and tiny vector open-screen-door colophon mark. | — |
| **Cover** | Back | Back Cover | — | Deep `#1E242B` back cover with `"The stronger test..."` pull quote, red-pencil bracket translation, 3 crisp specimen blurbs, and Lulu barcode safe box. |
