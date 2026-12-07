#!/usr/bin/env python3
"""
Generate optimized WebP reader assets (18 panoramic/cover spread views,
32 trimmed 8.5"x8.5" square single-page views covering Cover + pp. 1–30 + Back,
18 thumbnail previews) and a 1200x630 Open Graph social share card from
the canonical PDFs in docs/downloads/.

Usage:
    press-python scripts/build_web_assets.py
"""
import os
import subprocess
import tempfile

from harness_press import (
    OgGlow,
    OgRule,
    OgTextItem,
    WebAssetConfig,
    build_book_web_assets,
    build_og_card,
    find_poppler_tool,
)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO_ROOT, "docs")
DOWNLOADS = os.path.join(DOCS, "downloads")
BOOK_FONTS = os.path.join(REPO_ROOT, "book", "fonts")

READER_PDF = os.path.join(DOWNLOADS, "Polite_Confessions_Reader_Spreads.pdf")
LULU_PDF = os.path.join(DOWNLOADS, "Polite_Confessions_Lulu_Interior.pdf")
OUT_BASE = os.path.join(DOCS, "assets", "book")
OG_PATH = os.path.join(DOCS, "assets", "og-card.jpg")

WEB_CONFIG = WebAssetConfig(
    reader_dpi=180,
    lulu_dpi=150,
    panoramic_width=2400,
    single_spread_width=1200,
    spread_quality=88,
    thumb_height=128,
    thumb_quality=82,
    page_size=(1080, 1080),
    page_quality=88,
    webp_method=6,
)


def _render_og(pdftoppm: str) -> None:
    """Render the 1200x630 Open Graph card from the 180 DPI front cover PNG."""
    with tempfile.TemporaryDirectory(prefix="pc_og_") as tmpdir:
        prefix = os.path.join(tmpdir, "cover")
        subprocess.run(
            [pdftoppm, "-png", "-r", str(WEB_CONFIG.reader_dpi), "-f", "1", "-l", "1", READER_PDF, prefix],
            check=True,
        )
        cover_png = os.path.join(
            tmpdir, next(f for f in os.listdir(tmpdir) if f.startswith("cover-") and f.endswith(".png"))
        )
        lx = 68
        build_og_card(
            cover_png,
            OG_PATH,
            gradient_top=(26, 32, 39),
            gradient_bottom=(38, 46, 56),
            glows=(
                OgGlow((710, 40, 1185, 530), (200, 139, 46, 30)),
                OgGlow((40, 420, 260, 610), (196, 69, 43, 18)),
            ),
            glow_blur=48.0,
            book_size=472,
            book_xy=(668, 79),
            shadow_offset=(12, 18),
            shadow_radius=10,
            shadow_blur=22.0,
            shadow_color=(8, 10, 14, 155),
            border_color=(200, 139, 46),
            border_width=2,
            rule=OgRule((lx, 272), (lx + 96, 272), (184, 82, 51), width=3),
            text_items=(
                OgTextItem((lx, 104), "ILLUSTRATED COFFEE-TABLE BOOK  ·  30 PAGES", os.path.join(BOOK_FONTS, "Plex-Bold.ttf"), 16, (217, 155, 43)),
                OgTextItem((lx, 142), "Polite Confessions", os.path.join(BOOK_FONTS, "Literata.ttf"), 56, (250, 246, 238)),
                OgTextItem((lx, 218), "A human guide to AI folly", os.path.join(BOOK_FONTS, "Literata-Italic.ttf"), 25, (221, 213, 199)),
                OgTextItem((lx, 304), "“From what I can see…”", os.path.join(BOOK_FONTS, "Literata-Italic.ttf"), 25, (235, 229, 218)),
                OgTextItem((lx, 344), "“I went with a lighter alternative.”", os.path.join(BOOK_FONTS, "Literata-Italic.ttf"), 25, (235, 229, 218)),
                OgTextItem((lx, 384), "“The stronger test would be…”", os.path.join(BOOK_FONTS, "Literata-Italic.ttf"), 25, (217, 155, 43)),
                OgTextItem((lx, 476), "Read free online or download the print-ready PDF", os.path.join(BOOK_FONTS, "Plex-Regular.ttf"), 20, (203, 209, 216)),
                OgTextItem((lx, 514), "politeconfessions.com", os.path.join(BOOK_FONTS, "Plex-Bold.ttf"), 16, (217, 155, 43)),
            ),
            jpeg_quality=90,
        )
    print(f"Built Open Graph share card: {OG_PATH}")


def main() -> None:
    pdftoppm = find_poppler_tool("pdftoppm")
    summary = build_book_web_assets(
        READER_PDF,
        LULU_PDF,
        OUT_BASE,
        expected_spreads=18,
        expected_interior=30,
        config=WEB_CONFIG,
        pdftoppm=pdftoppm,
    )
    print(
        f"Built {summary['spreads']} spreads/thumbs + "
        f"{summary['pages']} trimmed 8.5x8.5 square single-page images (Cover + pp. 1–30 + Back)."
    )
    _render_og(pdftoppm)


if __name__ == "__main__":
    main()
