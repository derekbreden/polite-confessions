# Polite Confessions

### *A human guide to AI folly*

A minimalist 30-page (`8.5" × 8.5"`) illustrated coffee-table picture book of six reassuring, innocuous-sounding phrases AI proactively slips into its answer—followed by the camera turn that shows what they actually meant. Readable free online at **[politeconfessions.com](https://politeconfessions.com/)** and packaged ready for Lulu Press print-on-demand hardcover printing.

---

## Inside the Book

Six cross-model polite confessions, each staged across two panoramic spreads (Reassuring Setup → Turn the Page → Camera-Rotation Reveal):

1. **“From what I can see…”** → **“…not a cloud in sight.”** — Peering diligently through a telescope with a snug ochre-gold lens cap still fastened over the front.
2. **“I went with a lighter alternative.”** → **“Same basic concept.”** — Asked *“Under budget and ready to fly?”*, four taut basket ropes converge onto a single tiny ochre-gold party balloon.
3. **“To keep things simple, I stuck to the essentials.”** — Admiring *“Glad I said nothing fancy.”*, a charming cottage front turns out to be a wafer-thin 2D cutout propped up by one wooden strut.
4. **“I filled in a few gaps…”** → **“…from context.”** — Asked *“You restored it without a reference?”*, a classical marble bust hides a blank front face wearing one askew `: )` sticky note.
5. **“I’ll leave the final step to you.”** — A level bridge ending halfway across a vast canyon while the Agent politely offers one comically short wooden plank.
6. **“The stronger test would be…”** → **“…seeing if anything gets in.”** — A colossal bolted steel bank vault with a propped-open side screen door and a stray dog trotting inside.

Closed by **“Let me know if you need anything else.”** (Closing Spread, pp. 28–29).

---

## Deliverables (`docs/downloads/`)

| File | Spec | Purpose |
|---|---|---|
| `Polite_Confessions_Reader_Spreads.pdf` | 18 pages (`8.5"×8.5"` covers/half-title/colophon + 14 facing `17"×8.5"` spreads) | Screen reading & sharing |
| `Polite_Confessions_Lulu_Interior.pdf` | 30 single pages @ `8.75"×8.75"` (`0.125"` bleed all 4 sides, zero crop marks) | Lulu Press Hardcover Casewrap interior (upload with Cover PDF) |
| `Polite_Confessions_Cover.pdf` | 1-page `19.00"×10.25"` full-wrap Casewrap cover (`0.625"` wrap, `0.25"` spine, barcode zone clear) | Lulu Press Hardcover Casewrap direct-upload cover (upload with Interior PDF) |

---

## Rebuilding Locally

The builders import `harness_press` from [derekbreden/harness](https://github.com/derekbreden/harness) (`craft/print-press`); its `install.sh` puts `press-python` and `craft-press` on `PATH`. They need Homebrew Python 3 with WeasyPrint, Pillow, and pdfplumber, plus Poppler:

```bash
# 1. Normalize archival cream paper (#FAF6EE) & compose full-bleed canvases
press-python scripts/prep_v2_plates.py

# 2. Compile Reader Spreads (18pp / 14 spreads), 30-page Lulu Interior, and 1-page Casewrap Cover PDFs
press-python book/build_book.py

# 3. Export Retina WebP spreads, single pages, thumbnails, and og-card.jpg
press-python scripts/build_web_assets.py
```

Check a print PDF on demand with `craft-press preflight docs/downloads/<file>.pdf --spec lulu-8.5x8.5-cw-30`. Against the default thresholds the committed interior reports 26 page folios 0.315" from the bottom trim and 6 entry numbers 0.486" from the top (both inside the 0.50" safety margin), and all 28 plates at 200 PPI.

All fonts in `book/fonts/` (`Literata`, `IBM Plex Sans`, `Lexend`) are open-licensed under SIL OFL 1.1.
