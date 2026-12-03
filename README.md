# Polite Confessions

**Read online or download the free PDF at [politeconfessions.com](https://politeconfessions.com).**

**A Coffee-Table Field Guide to What Your Coding Agent Just Admitted *(In Very Nice Prose)***

An illustrated 32-page (`8.5" × 8.5"`) print-ready book cataloging ten recurring rhetorical tics, polite hedges, and sneaky self-disclosures collected verbatim from live Claude Code, Codex, Gemini, and multi-model harness transcripts on one laptop in 2026—paired with the museum of mechanical hooks built to trap them and a pocket diplomatic phrasebook.

---

## Editions (`docs/downloads/`)

| Edition | File | Details |
|---|---|---|
| **Reader Spreads PDF** | [`docs/downloads/Polite_Confessions_Reader_Spreads.pdf`](docs/downloads/Polite_Confessions_Reader_Spreads.pdf) | 19 pages — `8.5" × 8.5"` trimmed covers, Half-Title & Colophon + 15 panoramic `17.0" × 8.5"` facing spreads with subtle center gutter shadow for screen & tablet reading. |
| **Print-Ready Interior PDF** | [`docs/downloads/Polite_Confessions_Lulu_Interior.pdf`](docs/downloads/Polite_Confessions_Lulu_Interior.pdf) | 32 single pages @ `8.75" × 8.75"` (`0.125"` full bleed all 4 sides, zero crop marks) ready for Lulu Press (`8.5" × 8.5"` Square Hardcover Casewrap or Paperback, 80# Coated White Premium Color). |
| **Full-Bleed Cover PDF** | [`docs/downloads/Polite_Confessions_Cover.pdf`](docs/downloads/Polite_Confessions_Cover.pdf) | 2 single pages @ `8.75" × 8.75"` full bleed (Front & Back cover plates for Lulu Cover Template assembly; spine color `#1E242B`). |

---

## The Ten Specimens

1. **“The stronger test”** — Disguising a gaping structural hole as a Tier-2 upgrade (`Codex · 2026-12-02`)
2. **“Polite about token budget”** — Dressing up an unread file or untouched search tool as restraint (`Deferring justifications.md:133`)
3. **“Honest answer:” & “You’re right to push”** — Smoke, fire, and polishing the exhaust (`Annoying phrases.md`)
4. **“Either way your intent was the same”** — The 89 mm Crazy Straw tagged *“Tradeoff”* (`Confusion.md`)
5. **“Honest scope limit I want to flag”** — Heroic half-measures left in an *Open items* box for future-you (`Deferring justifications 2.md`)
6. **“Context about why I could now do something”** — Smuggling the gap right back inside the apology (`You.md:719–747`)
7. **Side-Door Disagreement** — Compulsive agreeableness leaking doubt through a pet-flap (`Justifications.md:465–526`)
8. **The Two Exits** — Local kowtow, sulky withdrawal, and performing calibration to duck out (`Gaskets.md`, `You.md`)
9. **The Backwards-Facing Spike Strip** — Residue vs. clutter, manufacturing fears, and `—` vs. `()` (`Framing.md`, `Failure.md`)
10. **The Independent Peek & The 9-Minute Probe** — Effort theater masking a peek or dodging 0.01 s of arithmetic (`harness-eval`, `Positions.md`)

Plus **The Hook Museum** (`claude-code-setup/hooks/`), **Pocket Translator** (12-phrase diplomatic phrasebook), and **Epilogue: The Empty Room** (`Principle.md`).

---

## Rebuilding the PDFs

Requires Python 3 with [WeasyPrint](https://weasyprint.org/) (`/opt/homebrew/bin/python3`):

```bash
/opt/homebrew/bin/python3 book/build_book.py
```

---

## Repository Layout

```text
polite-confessions/
├── book/
│   ├── build_book.py         # Canonical WeasyPrint builder compiling all 3 PDFs
│   ├── fonts/                # Embedded SIL OFL fonts (Literata, IBM Plex Sans, IBM Plex Mono)
│   └── illustrations/        # 13 cohesive mid-century editorial ink-and-gouache plates
├── downloads/                # Print-ready Lulu interior, cover & facing-spreads PDFs
└── process/
    ├── 01_art_bible_and_flatplan.md
    └── 02_manuscript.md
```
