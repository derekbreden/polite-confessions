#!/usr/bin/env python3
"""
Build the complete v2 ultra-minimalist illustrated coffee-table book:
    "Polite Confessions: A human guide to AI folly"
    by Derek Bredensteiner

Compiles from a single canonical spread layout into three print & screen deliverables
inside docs/downloads/:

  1. Polite_Confessions_Reader_Spreads.pdf  — 19 pages: 8.5"x8.5" Cover, p.1 Half-Title,
                                              15 facing 17.0"x8.5" panoramic spreads
                                              (subtle center spine shadow), p.32 Colophon,
                                              and 8.5"x8.5" Back Cover.
  2. Polite_Confessions_Lulu_Interior.pdf   — 32 single pages @ 8.75"x8.75" (0.125" full
                                              bleed all 4 sides, zero crop marks, Lulu POD).
  3. Polite_Confessions_Cover.pdf           — 2 single pages @ 8.75"x8.75" full-bleed
                                              Front & Back Cover (with Lulu bottom-right
                                              barcode safe box preserved on Back Cover).

Usage:
    /opt/homebrew/bin/python3 book/build_book.py
"""
import html as html_lib
import os
import re
from weasyprint import HTML

ROOT = os.path.dirname(os.path.abspath(__file__))
PREP = os.path.join(ROOT, "illustrations", "prepared")
FONTS = os.path.join(ROOT, "fonts")
OUT_DIR = os.path.normpath(os.path.join(ROOT, "..", "docs", "downloads"))
os.makedirs(OUT_DIR, exist_ok=True)

READER_PDF = os.path.join(OUT_DIR, "Polite_Confessions_Reader_Spreads.pdf")
LULU_PDF = os.path.join(OUT_DIR, "Polite_Confessions_Lulu_Interior.pdf")
COVER_PDF = os.path.join(OUT_DIR, "Polite_Confessions_Cover.pdf")


def uri(folder: str, filename: str) -> str:
    p = os.path.join(folder, filename)
    if not os.path.exists(p):
        raise FileNotFoundError(f"Missing asset: {p}")
    return f"file://{p}"


def img_uri(filename: str) -> str:
    return uri(PREP, filename)


def font_uri(filename: str) -> str:
    return uri(FONTS, filename)


def style_text(text: str) -> str:
    escaped = html_lib.escape(text)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return escaped


def speech_bubble(
    text: str,
    speaker: str,
    x_in: float,
    y_in: float,
    max_w_in: float = 4.2,
    tail: str = "down-left",
    font_pt: float = 19.5,
    align: str = "left",
    bold: bool = False,
    tail_x_in: float | None = None,
) -> str:
    """
    Crisp vector-tailed speech bubble color-keyed subtly by speaker:
      - human: warm terracotta border (#B85233)
      - agent: slate-blue border (#2F5D8C)
    Coordinates (x_in, y_in) are in the canonical 17.25"x8.75" full-bleed spread
    (trim starts at x=0.125", y=0.125"; spine sits at x=8.625").
    Tail polygon overlaps 2px into bubble interior so zero hairline seam appears.
    If tail_x_in is provided, centers the downward tail tip precisely at that spread X.
    """
    border_col = "#B85233" if speaker == "human" else "#2F5D8C"
    fill_col = "#FDFBF7"
    weight_cls = " b-bold" if bold else ""

    tail_svg = ""
    if tail_x_in is not None:
        rel_in = tail_x_in - x_in - 0.146  # 14px / 96 = half of 28px viewBox width
        tail_svg = f"""
        <svg class="b-tail" style="left:{rel_in:.3f}in;" width="28" height="22" viewBox="0 0 28 22">
          <path d="M 5,0 L 14,20 L 23,0 Z" fill="{fill_col}"/>
          <path d="M 5,2 L 14,20 L 23,2" fill="none" stroke="{border_col}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
        </svg>"""
    elif tail == "down-left":
        tail_svg = f"""
        <svg class="b-tail b-tail-dl" width="28" height="22" viewBox="0 0 28 22">
          <path d="M 6,0 L 2,20 L 22,0 Z" fill="{fill_col}"/>
          <path d="M 6,2 L 2,20 L 22,2" fill="none" stroke="{border_col}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
        </svg>"""
    elif tail == "down-right":
        tail_svg = f"""
        <svg class="b-tail b-tail-dr" width="28" height="22" viewBox="0 0 28 22">
          <path d="M 6,0 L 26,20 L 22,0 Z" fill="{fill_col}"/>
          <path d="M 6,2 L 26,20 L 22,2" fill="none" stroke="{border_col}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
        </svg>"""
    elif tail == "down-center":
        tail_svg = f"""
        <svg class="b-tail b-tail-dc" width="28" height="22" viewBox="0 0 28 22">
          <path d="M 5,0 L 14,20 L 23,0 Z" fill="{fill_col}"/>
          <path d="M 5,2 L 14,20 L 23,2" fill="none" stroke="{border_col}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
        </svg>"""

    body_html = style_text(text)
    return f"""
    <div class="bubble bubble-{speaker}{weight_cls}" style="left:{x_in:.3f}in; top:{y_in:.3f}in; max-width:{max_w_in:.3f}in;
         background:{fill_col}; border-color:{border_col}; font-size:{font_pt:.1f}pt; text-align:{align};">
      <div class="b-text">{body_html}</div>
      {tail_svg}
    </div>"""


def bowtie_svg(width_px: int = 48) -> str:
    """Crisp hand-drawn-feel muted slate-navy bow tie matching the Agent's collar."""
    h_px = int(round(width_px * 0.56))
    return f"""
    <svg width="{width_px}" height="{h_px}" viewBox="0 0 64 36" xmlns="http://www.w3.org/2000/svg">
      <path d="M 8,6 C 14,5 24,11 28,15 L 28,21 C 24,25 14,31 8,30 C 4,29 3,23 3,18 C 3,13 4,7 8,6 Z"
            fill="#4D5C6B" stroke="#232220" stroke-width="2.8" stroke-linejoin="round"/>
      <path d="M 56,6 C 50,5 40,11 36,15 L 36,21 C 40,25 50,31 56,30 C 60,29 61,23 61,18 C 61,13 60,7 56,6 Z"
            fill="#4D5C6B" stroke="#232220" stroke-width="2.8" stroke-linejoin="round"/>
      <rect x="26.5" y="12.5" width="11" height="11" rx="4.2"
            fill="#4D5C6B" stroke="#232220" stroke-width="2.8"/>
    </svg>"""


def screendoor_svg(width_px: int = 62) -> str:
    """Minimalist propped-open screen door + tiny pebble spot icon for Back Cover."""
    h_px = int(round(width_px * 1.05))
    return f"""
    <svg width="{width_px}" height="{h_px}" viewBox="0 0 80 84" xmlns="http://www.w3.org/2000/svg">
      <!-- ground line -->
      <line x1="6" y1="76" x2="74" y2="76" stroke="#232220" stroke-width="2.2" stroke-linecap="round"/>
      <!-- dark open doorway -->
      <rect x="18" y="16" width="26" height="60" fill="#232220" stroke="#232220" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- propped-open screen door swung right -->
      <polygon points="44,16 66,11 66,71 44,76" fill="#FAF6EE" stroke="#232220" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- cross rail -->
      <line x1="44" y1="50" x2="66" y2="45" stroke="#232220" stroke-width="2.0"/>
      <!-- light 3x3 mesh hints -->
      <line x1="51" y1="15" x2="51" y2="48" stroke="#232220" stroke-width="0.9" opacity="0.5"/>
      <line x1="58.5" y1="13" x2="58.5" y2="47" stroke="#232220" stroke-width="0.9" opacity="0.5"/>
      <line x1="44" y1="27" x2="66" y2="22" stroke="#232220" stroke-width="0.9" opacity="0.5"/>
      <line x1="44" y1="38" x2="66" y2="33" stroke="#232220" stroke-width="0.9" opacity="0.5"/>
      <!-- ochre-gold pebble propping door open -->
      <ellipse cx="64" cy="74" rx="5.2" ry="3.2" fill="#D99B2B" stroke="#232220" stroke-width="1.8"/>
    </svg>"""


def entry_folio(num_str: str, dark: bool = False) -> str:
    """Whisper-quiet entry number in top-left safe margin (never spoils the phrase!)."""
    cls = "entry-folio entry-folio-dark" if dark else "entry-folio"
    return f'<div class="{cls}">{html_lib.escape(num_str)}</div>'


def page_folios(left_num: int | None, right_num: int | None) -> str:
    parts = []
    if left_num is not None:
        parts.append(f'<div class="pg-num pg-num-l">{left_num}</div>')
    if right_num is not None:
        parts.append(f'<div class="pg-num pg-num-r">{right_num}</div>')
    return "".join(parts)


# ---------------------------------------------------------------------------
# Single Pages (8.75"x8.75" canonical full bleed)
# ---------------------------------------------------------------------------

def front_cover_inner() -> str:
    return f"""
    <div class="single-canvas cover-front">
      <img class="bg-img" src="{img_uri('v2_cover_front.jpg')}"/>
      <div class="cover-title-block">
        <div class="cover-title">Polite Confessions</div>
        <div class="cover-subtitle">A human guide to AI folly</div>
      </div>
      <div class="cover-author">DEREK BREDENSTEINER</div>
    </div>"""


def back_cover_inner() -> str:
    quotes = [
        "“From what I can see…”",
        "“I went with a lighter alternative.”",
        "“To keep things simple, I stuck to the essentials.”",
        "“I filled in a few gaps…”",
        "“I’ll leave the final step to you.”",
        "“The stronger test would be…”",
    ]
    lines = "".join(f'<div class="bc-quote">{html_lib.escape(q)}</div>' for q in quotes)
    return f"""
    <div class="single-canvas cover-back">
      <div class="bc-stack">
        {lines}
        <div class="bc-rule"></div>
        <div class="bc-meta">
          <span class="bc-book">Polite Confessions</span>
          <span class="bc-sep">&middot;</span>
          <span class="bc-author">Derek Bredensteiner</span>
        </div>
        <div class="bc-icon">{screendoor_svg(56)}</div>
      </div>
    </div>"""


def page_1_half_title_inner() -> str:
    return f"""
    <div class="single-canvas page-quiet">
      <div class="ht-block">
        <div class="ht-title">Polite Confessions</div>
        <div class="ht-icon">{bowtie_svg(44)}</div>
      </div>
    </div>"""


def page_32_colophon_inner() -> str:
    return f"""
    <div class="single-canvas page-quiet">
      <div class="colophon-block">
        <div class="colophon-icon">{bowtie_svg(40)}</div>
        <div class="colophon-title">POLITE CONFESSIONS</div>
        <div class="colophon-author">DEREK BREDENSTEINER</div>
      </div>
    </div>"""


# ---------------------------------------------------------------------------
# 15 Panoramic Facing Spreads (17.25"x8.75" canonical full bleed; spine x=8.625")
# ---------------------------------------------------------------------------

def spread_01() -> str:
    """Pages 2–3: Dedication & Copyright (p. 2) | Full Title Page (p. 3)"""
    return f"""
    <div class="spread-canvas spread-title">
      <div class="half-left">
        <div class="dedication-block">
          <div class="ded-line">For everyone who said “You get the idea”</div>
          <div class="ded-line">and poured another cup of coffee.</div>
        </div>
        <div class="imprint-block">
          First Edition &middot; politeconfessions.com<br/>
          &copy; Derek Bredensteiner
        </div>
      </div>
      <div class="half-right">
        <img class="bg-img" src="{img_uri('v2_p03_title.jpg')}"/>
        <div class="tp-block">
          <div class="tp-title">Polite Confessions</div>
          <div class="tp-subtitle">A human guide to AI folly</div>
          <div class="tp-author">DEREK BREDENSTEINER</div>
        </div>
      </div>
    </div>"""


def spread_02() -> str:
    """Pages 4–5: Intro — 'Great question!' (Spilled ochre paint puddle)"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v2_s02_paint.jpg')}"/>
      {speech_bubble("Everything okay?", "human", x_in=4.75, y_in=2.75, max_w_in=3.10, tail="down-center", font_pt=19.5)}
      {speech_bubble("Great question!", "agent", x_in=10.35, y_in=3.20, max_w_in=3.10, tail="down-center", font_pt=19.5)}
      {page_folios(4, 5)}
    </div>"""


def spread_03() -> str:
    """Pages 6–7: Entry 01 Setup — Telescope ('From what I can see…')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s03_telescope_setup.jpg')}"/>
      {entry_folio("01")}
      {speech_bubble("Any storms ahead?", "human", x_in=3.60, y_in=2.45, max_w_in=3.20, tail="down-center", font_pt=19.5, tail_x_in=5.20)}
      {speech_bubble("From what I can see…", "agent", x_in=10.35, y_in=2.60, max_w_in=3.65, tail="down-center", font_pt=19.5, tail_x_in=12.60)}
      {page_folios(6, 7)}
    </div>"""


def spread_04() -> str:
    """Pages 8–9: Entry 01 Reveal — Telescope Lens Cap ('…not a cloud in sight.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s04_telescope_cap.jpg')}"/>
      {speech_bubble("…not a cloud in sight.", "agent", x_in=9.55, y_in=2.55, max_w_in=3.65, tail="down-center", font_pt=19.5, tail_x_in=11.15)}
      {page_folios(8, 9)}
    </div>"""


def spread_05() -> str:
    """Pages 10–11: Entry 02 Setup — Hot-Air Balloon Basket ('I went with a lighter alternative.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s05_balloon_setup.jpg')}"/>
      {entry_folio("02")}
      {speech_bubble("Under budget and\nready to fly?", "human", x_in=4.85, y_in=2.65, max_w_in=3.05, tail="down-center", font_pt=19.5, align="center", tail_x_in=6.15)}
      {speech_bubble("Lines are secure.", "agent", x_in=10.40, y_in=1.95, max_w_in=3.15, tail="none", font_pt=19.5)}
      {speech_bubble("I went with a\nlighter alternative.", "agent", x_in=10.40, y_in=3.10, max_w_in=3.60, tail="down-left", font_pt=19.5, align="center", tail_x_in=11.45)}
      {page_folios(10, 11)}
    </div>"""


def spread_06() -> str:
    """Pages 12–13: Entry 02 Reveal — Single Tiny Helium Party Balloon ('Same basic concept.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s06_balloon_reveal.jpg')}"/>
      {speech_bubble("Same basic concept.", "agent", x_in=9.85, y_in=3.15, max_w_in=3.45, tail="down-center", font_pt=19.5, tail_x_in=11.45)}
      {page_folios(12, 13)}
    </div>"""


def spread_07() -> str:
    """Pages 14–15: Entry 03 Setup — Charming Cottage Front ('To keep things simple, I stuck to the essentials.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s07_cottage_front.jpg')}"/>
      {entry_folio("03")}
      {speech_bubble("Glad I said\nnothing fancy.", "human", x_in=5.00, y_in=2.70, max_w_in=2.60, tail="down-center", font_pt=19.5, align="center", tail_x_in=6.15)}
      {speech_bubble("To keep things simple,\nI stuck to the essentials.", "agent", x_in=10.40, y_in=3.05, max_w_in=4.15, tail="down-center", font_pt=19.5, align="center", tail_x_in=12.25)}
      {page_folios(14, 15)}
    </div>"""


def spread_08() -> str:
    """Pages 16–17: Entry 03 Reveal — 2D Cottage Cutout & Golden Prop-Stick (0 words!)"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s08_cottage_cutout.jpg')}"/>
      {page_folios(16, 17)}
    </div>"""


def spread_09() -> str:
    """Pages 18–19: Entry 04 Setup — Classical Marble Bust Rear ('I filled in a few gaps…')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s09_bust_back.jpg')}"/>
      {entry_folio("04")}
      {speech_bubble("You restored it\nwithout a reference?", "human", x_in=4.72, y_in=2.90, max_w_in=3.35, tail="down-center", font_pt=19.5, align="center", tail_x_in=6.15)}
      {speech_bubble("Polished and sealed.", "agent", x_in=10.25, y_in=2.25, max_w_in=3.45, tail="none", font_pt=19.5)}
      {speech_bubble("I filled in a few gaps…", "agent", x_in=10.25, y_in=3.45, max_w_in=3.85, tail="down-left", font_pt=19.5, tail_x_in=11.55)}
      {page_folios(18, 19)}
    </div>"""


def spread_10() -> str:
    """Pages 20–21: Entry 04 Reveal — Classical Bust with Golden Sticky Note ('…from context.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s10_bust_front.jpg')}"/>
      {speech_bubble("…from context.", "agent", x_in=10.15, y_in=3.45, max_w_in=2.95, tail="down-center", font_pt=19.5, tail_x_in=11.55)}
      {page_folios(20, 21)}
    </div>"""


def spread_11() -> str:
    """Pages 22–23: Entry 05 Setup — Canyon Bridge ('I’ll leave the final step to you.')"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s11_bridge_setup.jpg')}"/>
      {entry_folio("05")}
      {speech_bubble("Can we cross?", "human", x_in=4.70, y_in=2.35, max_w_in=2.65, tail="down-center", font_pt=19.5, tail_x_in=6.05)}
      {speech_bubble("Anchored and level.", "agent", x_in=11.75, y_in=1.10, max_w_in=3.35, tail="none", font_pt=19.5)}
      {speech_bubble("I’ll leave the final\nstep to you.", "agent", x_in=11.75, y_in=2.25, max_w_in=3.45, tail="down-center", font_pt=19.5, align="center", tail_x_in=13.35)}
      {page_folios(22, 23)}
    </div>"""


def spread_12() -> str:
    """Pages 24–25: Entry 05 Reveal — Giant Canyon Abyss & Tiny Offered Golden Plank (0 words!)"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v3_s12_bridge_reveal.jpg')}"/>
      {page_folios(24, 25)}
    </div>"""


def spread_13() -> str:
    """Pages 26–27: Entry 06 Climax Setup — Colossal Vault Door"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v2_s13_vault_setup.jpg')}"/>
      {entry_folio("06", dark=True)}
      {speech_bubble("Completely\nsecure?", "human", x_in=5.95, y_in=3.55, max_w_in=2.30, tail="down-center", font_pt=18.5, align="center")}
      {speech_bubble("Every lock tested.", "agent", x_in=11.00, y_in=2.35, max_w_in=3.35, tail="none", font_pt=19.5)}
      {speech_bubble("The stronger test would be…", "agent", x_in=11.00, y_in=3.55, max_w_in=4.55, tail="down-left", font_pt=19.5, tail_x_in=11.83)}
      {page_folios(26, 27)}
    </div>"""


def spread_14() -> str:
    """Pages 28–29: Entry 06 Climax Reveal — Fortress FIRST, Side Screen Door & Stray Dog w/ Tennis Ball SECOND!"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v4_s14_vault_reveal.jpg')}"/>
      {speech_bubble("…seeing if anything gets in.", "agent", x_in=11.82, y_in=3.45, max_w_in=4.45, tail="down-right", font_pt=19.5, tail_x_in=14.12)}
      {page_folios(28, 29)}
    </div>"""


def spread_15() -> str:
    """Pages 30–31: Closing Coda — Human Walks Out; Dog Offers Dropped Tennis Ball Under Level Gaze"""
    return f"""
    <div class="spread-canvas">
      <img class="bg-img" src="{img_uri('v4_s15_dog_ball_coda.jpg')}"/>
      {speech_bubble("Let me know if you\nneed anything else.", "agent", x_in=11.72, y_in=3.05, max_w_in=3.95, tail="down-center", font_pt=19.5, align="center", tail_x_in=13.47)}
      {page_folios(30, 31)}
    </div>"""


ALL_SPREADS = [
    spread_01, spread_02, spread_03, spread_04, spread_05,
    spread_06, spread_07, spread_08, spread_09, spread_10,
    spread_11, spread_12, spread_13, spread_14, spread_15,
]


# ---------------------------------------------------------------------------
# Master CSS
# ---------------------------------------------------------------------------

def base_css(mode: str) -> str:
    if mode == "reader":
        page_rules = """
        @page single { size: 8.5in 8.5in; margin: 0; }
        @page spread { size: 17in 8.5in; margin: 0; }
        """
    elif mode == "cover":
        page_rules = """
        @page coverwrap { size: 19in 10.25in; margin: 0; }
        """
    else:
        page_rules = """
        @page single { size: 8.75in 8.75in; margin: 0; }
        """

    return f"""
    @font-face {{
      font-family: 'Literata';
      src: url('{font_uri('Literata.ttf')}') format('truetype');
      font-weight: 400 800; font-style: normal;
    }}
    @font-face {{
      font-family: 'Literata';
      src: url('{font_uri('Literata-Italic.ttf')}') format('truetype');
      font-weight: 400 700; font-style: italic;
    }}
    @font-face {{
      font-family: 'PlexSans';
      src: url('{font_uri('Plex-Regular.ttf')}') format('truetype');
      font-weight: 400; font-style: normal;
    }}
    @font-face {{
      font-family: 'PlexSans';
      src: url('{font_uri('Plex-Semibold.ttf')}') format('truetype');
      font-weight: 600; font-style: normal;
    }}
    @font-face {{
      font-family: 'Lexend';
      src: url('{font_uri('Lexend.ttf')}') format('truetype');
      font-weight: 300 700; font-style: normal;
    }}

    {page_rules}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      background: #FAF6EE;
      color: #141413;
      -webkit-font-smoothing: antialiased;
    }}

    /* Lulu Press Official 8.5"x8.5" 32-page Hardcover Casewrap (19.00" x 10.25") */
    .lulu-casewrap {{
      page: coverwrap;
      width: 19.0in; height: 10.25in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
    }}
    .cw-back {{
      position: absolute;
      left: 0.625in; top: 0.75in;
      width: 8.75in; height: 8.75in;
    }}
    .cw-front {{
      position: absolute;
      left: 9.625in; top: 0.75in;
      width: 8.75in; height: 8.75in;
    }}

    /* Viewport containers */
    .reader-single {{
      page: single;
      width: 8.5in; height: 8.5in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
      break-after: page;
    }}
    .reader-single > .single-canvas {{
      position: absolute;
      left: -0.125in; top: -0.125in;
    }}

    .reader-spread {{
      page: spread;
      width: 17.0in; height: 8.5in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
      break-after: page;
    }}
    .reader-spread > .spread-canvas {{
      position: absolute;
      left: -0.125in; top: -0.125in;
    }}
    /* Subtle physical spine crease hint for screen Reader PDF */
    .reader-spread::after {{
      content: "";
      position: absolute;
      left: 8.26in; top: 0;
      width: 0.48in; height: 8.5in;
      background: linear-gradient(to right,
        rgba(35,34,32,0) 0%,
        rgba(35,34,32,0.035) 38%,
        rgba(35,34,32,0.085) 50%,
        rgba(35,34,32,0.035) 62%,
        rgba(35,34,32,0) 100%);
      pointer-events: none;
      z-index: 90;
    }}

    /* Lulu single 8.75"x8.75" full-bleed page */
    .lulu-page {{
      page: single;
      width: 8.75in; height: 8.75in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
      break-after: page;
    }}
    .lulu-page:last-child, .reader-single:last-child, .reader-spread:last-child {{
      break-after: auto;
    }}
    .lulu-left > .spread-canvas {{
      position: absolute; left: 0; top: 0;
    }}
    .lulu-right > .spread-canvas {{
      position: absolute; left: -8.50in; top: 0;
    }}

    /* Canonical full-bleed canvases */
    .single-canvas {{
      width: 8.75in; height: 8.75in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
    }}
    .spread-canvas {{
      width: 17.25in; height: 8.75in;
      position: relative; overflow: hidden;
      background: #FAF6EE;
    }}

    .bg-img {{
      position: absolute; inset: 0;
      width: 100%; height: 100%;
      display: block;
    }}

    /* Half-page containers for Spread 1 & Split Spread 10 */
    .half-left {{
      position: absolute; left: 0; top: 0;
      width: 8.625in; height: 8.75in;
      overflow: hidden;
    }}
    .half-right {{
      position: absolute; left: 8.625in; top: 0;
      width: 8.625in; height: 8.75in;
      overflow: hidden;
    }}
    .spread-split .half-left .bg-img,
    .spread-split .half-right .bg-img,
    .spread-title .half-right .bg-img {{
      width: 8.75in; height: 8.75in;
      left: 0; top: 0;
    }}
    .spread-title .half-right .bg-img,
    .spread-split .half-right .bg-img {{
      left: -0.125in;
    }}

    /* ---------------- Front Cover ---------------- */
    .cover-title-block {{
      position: absolute;
      left: 0.65in; right: 0.65in; top: 1.48in;
      text-align: center;
      z-index: 20;
    }}
    .cover-title {{
      font-family: 'Literata', Georgia, serif;
      font-weight: 700;
      font-size: 46pt;
      line-height: 1.04;
      letter-spacing: -0.02em;
      color: #141413;
    }}
    .cover-subtitle {{
      margin-top: 0.22in;
      font-family: 'Literata', Georgia, serif;
      font-style: italic;
      font-weight: 400;
      font-size: 19pt;
      color: #4A4741;
      letter-spacing: 0.005em;
    }}
    .cover-author {{
      position: absolute;
      left: 0.65in; right: 0.65in; bottom: 0.54in;
      text-align: center;
      font-family: 'Lexend', sans-serif;
      font-weight: 400;
      font-size: 9.5pt;
      letter-spacing: 0.24em;
      color: #5C5850;
      z-index: 20;
    }}

    /* ---------------- Back Cover ---------------- */
    .cover-back {{
      background: #FAF6EE;
    }}
    .bc-stack {{
      position: absolute;
      left: 0.75in; right: 0.75in; top: 1.55in;
      text-align: center;
    }}
    .bc-quote {{
      font-family: 'Literata', Georgia, serif;
      font-style: italic;
      font-size: 15.2pt;
      line-height: 1.92;
      color: #232220;
    }}
    .bc-rule {{
      width: 1.15in; height: 1.2pt;
      background: #D5CEC2;
      margin: 0.42in auto 0.36in auto;
    }}
    .bc-meta {{
      font-family: 'Literata', Georgia, serif;
      font-size: 12pt;
      color: #4A4741;
    }}
    .bc-book {{ font-weight: 700; color: #141413; }}
    .bc-sep {{ margin: 0 0.10in; color: #A69F93; }}
    .bc-author {{ font-style: italic; }}
    .bc-icon {{
      margin-top: 0.36in;
      text-align: center;
    }}

    /* ---------------- Half-Title (p. 1) & Colophon (p. 32) ---------------- */
    .ht-block {{
      position: absolute;
      left: 0.8in; right: 0.8in; top: 3.45in;
      text-align: center;
    }}
    .ht-title {{
      font-family: 'Literata', Georgia, serif;
      font-weight: 700;
      font-size: 29pt;
      letter-spacing: -0.015em;
      color: #141413;
    }}
    .ht-icon {{
      margin-top: 0.34in;
    }}

    .colophon-block {{
      position: absolute;
      left: 0.8in; right: 0.8in; top: 3.55in;
      text-align: center;
    }}
    .colophon-icon {{ margin-bottom: 0.28in; }}
    .colophon-title {{
      font-family: 'Lexend', sans-serif;
      font-weight: 500;
      font-size: 9.5pt;
      letter-spacing: 0.26em;
      color: #232220;
    }}
    .colophon-author {{
      margin-top: 0.14in;
      font-family: 'Lexend', sans-serif;
      font-weight: 300;
      font-size: 8.5pt;
      letter-spacing: 0.22em;
      color: #7A746B;
    }}

    /* ---------------- Spread 1: Dedication (p. 2) & Full Title (p. 3) ---------------- */
    .dedication-block {{
      position: absolute;
      left: 1.0in; right: 1.0in; top: 3.60in;
      text-align: center;
    }}
    .ded-line {{
      font-family: 'Literata', Georgia, serif;
      font-style: italic;
      font-size: 14.5pt;
      line-height: 1.75;
      color: #2E2C29;
    }}
    .imprint-block {{
      position: absolute;
      left: 1.0in; right: 1.0in; bottom: 0.72in;
      text-align: center;
      font-family: 'Lexend', sans-serif;
      font-weight: 300;
      font-size: 7.5pt;
      line-height: 1.75;
      letter-spacing: 0.08em;
      color: #8C867C;
    }}
    .tp-block {{
      position: absolute;
      left: 0.65in; right: 0.65in; top: 1.55in;
      text-align: center;
      z-index: 20;
    }}
    .tp-title {{
      font-family: 'Literata', Georgia, serif;
      font-weight: 700;
      font-size: 38pt;
      line-height: 1.06;
      letter-spacing: -0.02em;
      color: #141413;
    }}
    .tp-subtitle {{
      margin-top: 0.18in;
      font-family: 'Literata', Georgia, serif;
      font-style: italic;
      font-size: 16.5pt;
      color: #4A4741;
    }}
    .tp-author {{
      margin-top: 0.34in;
      font-family: 'Lexend', sans-serif;
      font-weight: 400;
      font-size: 9pt;
      letter-spacing: 0.24em;
      color: #5C5850;
    }}

    /* ---------------- Vector Speech Bubbles ---------------- */
    .bubble {{
      position: absolute;
      padding: 0.16in 0.28in 0.18in 0.28in;
      border-width: 2.2pt;
      border-style: solid;
      border-radius: 22pt;
      font-family: 'PlexSans', sans-serif;
      font-weight: 400;
      line-height: 1.28;
      color: #141413;
      z-index: 30;
    }}
    .bubble.b-bold {{ font-weight: 600; }}
    .b-text {{ position: relative; z-index: 2; white-space: pre-line; }}

    .b-tail {{
      position: absolute;
      bottom: -14.5pt;
      display: block;
      z-index: 1;
    }}
    .b-tail-dl {{ left: 22pt; }}
    .b-tail-dr {{ right: 22pt; }}
    .b-tail-dc {{ left: 50%; margin-left: -10.5pt; }}

    /* ---------------- Whisper Entry Folios & Page Numbers ---------------- */
    .entry-folio {{
      position: absolute;
      left: 0.65in; top: 0.58in;
      font-family: 'Lexend', sans-serif;
      font-weight: 400;
      font-size: 9pt;
      letter-spacing: 0.16em;
      color: #A49D92;
      z-index: 40;
    }}
    .entry-folio-dark {{ color: #6B6F75; }}
    .pg-num {{
      position: absolute;
      bottom: 0.44in;
      font-family: 'Lexend', sans-serif;
      font-weight: 300;
      font-size: 8pt;
      letter-spacing: 0.08em;
      color: #A49D92;
      z-index: 40;
    }}
    .pg-num-l {{ left: 0.65in; }}
    .pg-num-r {{ right: 0.65in; }}
    """


def build_html(mode: str) -> str:
    blocks = []
    if mode == "reader":
        blocks.append(f'<section class="reader-single">{front_cover_inner()}</section>')
        blocks.append(f'<section class="reader-single">{page_1_half_title_inner()}</section>')
        for fn in ALL_SPREADS:
            blocks.append(f'<section class="reader-spread">{fn()}</section>')
        blocks.append(f'<section class="reader-single">{page_32_colophon_inner()}</section>')
        blocks.append(f'<section class="reader-single">{back_cover_inner()}</section>')
    elif mode == "lulu":
        # Strictly 32 single pages @ 8.75"x8.75" full bleed
        blocks.append(f'<section class="lulu-page">{page_1_half_title_inner()}</section>')
        for fn in ALL_SPREADS:
            sp = fn()
            blocks.append(f'<section class="lulu-page lulu-left">{sp}</section>')
            blocks.append(f'<section class="lulu-page lulu-right">{sp}</section>')
        blocks.append(f'<section class="lulu-page">{page_32_colophon_inner()}</section>')
    elif mode == "cover":
        # Official Lulu 8.5"x8.5" 32-page Hardcover Casewrap (19.00" x 10.25", 0.625" wrap, 0.25" spine)
        blocks.append(
            f'<section class="lulu-casewrap">'
            f'<div class="cw-back">{back_cover_inner()}</div>'
            f'<div class="cw-front">{front_cover_inner()}</div>'
            f'</section>'
        )
    else:
        raise ValueError(mode)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>Polite Confessions — A human guide to AI folly</title>
  <style>{base_css(mode)}</style>
</head>
<body>
  {"".join(blocks)}
</body>
</html>"""


def main():
    for mode, out_path in [
        ("reader", READER_PDF),
        ("lulu", LULU_PDF),
        ("cover", COVER_PDF),
    ]:
        print(f"Building {os.path.basename(out_path)} ({mode})...")
        HTML(string=build_html(mode), base_url=ROOT).write_pdf(out_path)
        mb = os.path.getsize(out_path) / (1024 * 1024)
        print(f"  -> {out_path} ({mb:.2f} MB)")


if __name__ == "__main__":
    main()
