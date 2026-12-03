# Polite Confessions

### *A human guide to AI folly*

A minimalist 32-page (`8.5" × 8.5"`) illustrated coffee-table picture book of six familiar polite phrases AI says right before you notice the catch — readable free online at **[politeconfessions.com](https://politeconfessions.com/)** and packaged ready for Lulu Press print-on-demand hardcover/paperback printing.

---

## Inside the Book

Six literal cross-model phrases, each staged across two panoramic spreads (Setup → Turn the Page → Reveal):

1. **“You’re absolutely right!”** — Absolute certainty flipping 180° at the mildest nudge.
2. **“Everything looks clean!”** — A spotless room beside a wildly bowed closet door held shut by one chair.
3. **“Want me to do that as a follow-up?”** — A finished bridge stopping three feet short while the last plank sits neatly tucked under one arm.
4. **“Honest answer:”** — Six thick ribbon-tied volumes followed by a single quiet *“No.”*
5. **“Good catch!”** — An admiring compliment for noticing the brand-new house is upside down.
6. **“The stronger test would be…”** — A colossal bolted steel bank vault with a propped-open side screen door and a stray dog trotting inside.

Bookended by **“Great question!”** (Spread 2) and **“Let me know if you need anything else.”** (Spread 15).

---

## Deliverables (`docs/downloads/`)

| File | Spec | Purpose |
|---|---|---|
| `Polite_Confessions_Reader_Spreads.pdf` | 19 pages (`8.5"×8.5"` covers/half-title/colophon + 15 facing `17"×8.5"` spreads) | Screen reading & sharing |
| `Polite_Confessions_Lulu_Interior.pdf` | 32 single pages @ `8.75"×8.75"` (`0.125"` bleed all 4 sides, zero crop marks) | Lulu Press POD Hardcover / Paperback interior |
| `Polite_Confessions_Cover.pdf` | 2 single pages @ `8.75"×8.75"` full bleed (barcode safe box reserved) | Lulu Cover Template assembly |

---

## Rebuilding Locally

Requires Python 3 with WeasyPrint, Pillow, and `poppler` (`pdftoppm`):

```bash
# 1. Normalize archival cream paper (#FAF6EE) & compose full-bleed canvases
/opt/homebrew/bin/python3 scripts/prep_v2_plates.py

# 2. Compile Reader Spreads, 32-page Lulu Interior, and Cover PDFs
/opt/homebrew/bin/python3 book/build_book.py

# 3. Export Retina WebP spreads, single pages, thumbnails, and og-card.jpg
/opt/homebrew/bin/python3 scripts/build_web_assets.py
```

All fonts in `book/fonts/` (`Literata`, `IBM Plex Sans`, `Lexend`) are open-licensed under SIL OFL 1.1.
