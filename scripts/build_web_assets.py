#!/opt/homebrew/bin/python3
"""
Generate optimized WebP reader assets (19 panoramic/cover spread views,
34 trimmed 8.5"x8.5" square single-page views for mobile & solo reading,
19 thumbnail previews) and a 1200x630 Open Graph social share card from
the canonical PDFs in docs/downloads/.

Usage:
    /opt/homebrew/bin/python3 scripts/build_web_assets.py
"""
import os
import shutil
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(REPO_ROOT, "docs")
DOWNLOADS = os.path.join(DOCS, "downloads")
BOOK_FONTS = os.path.join(REPO_ROOT, "book", "fonts")

READER_PDF = os.path.join(DOWNLOADS, "Polite_Confessions_Reader_Spreads.pdf")
LULU_PDF = os.path.join(DOWNLOADS, "Polite_Confessions_Lulu_Interior.pdf")

SPREADS_DIR = os.path.join(DOCS, "assets", "book", "spreads")
PAGES_DIR = os.path.join(DOCS, "assets", "book", "pages")
THUMBS_DIR = os.path.join(DOCS, "assets", "book", "thumbs")
OG_PATH = os.path.join(DOCS, "assets", "og-card.jpg")


def find_pdftoppm() -> str:
    for candidate in ("/opt/homebrew/bin/pdftoppm", shutil.which("pdftoppm")):
        if candidate and os.path.exists(candidate):
            return candidate
    raise FileNotFoundError("pdftoppm not found (install poppler)")


def build_spreads_and_thumbs(pdftoppm: str, tmpdir: str) -> None:
    for d in (SPREADS_DIR, THUMBS_DIR):
        if os.path.exists(d):
            shutil.rmtree(d)
        os.makedirs(d, exist_ok=True)
    prefix = os.path.join(tmpdir, "spread")
    subprocess.run([pdftoppm, "-png", "-r", "180", READER_PDF, prefix], check=True)

    rendered = sorted(
        f for f in os.listdir(tmpdir) if f.startswith("spread-") and f.endswith(".png")
    )
    if len(rendered) != 18:
        raise RuntimeError(f"Expected 18 reader spread pages, got {len(rendered)}")

    for idx, fname in enumerate(rendered):
        im = Image.open(os.path.join(tmpdir, fname)).convert("RGB")
        w, h = im.size
        is_panoramic = w > h * 1.4
        target_w = 2400 if is_panoramic else 1200
        scale = target_w / w
        target_h = int(round(h * scale))
        resized = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        out_spread = os.path.join(SPREADS_DIR, f"s{idx:02d}.webp")
        resized.save(out_spread, "WEBP", quality=88, method=6)

        thumb_h = 128
        thumb_w = int(round(w * (thumb_h / h)))
        thumb = im.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        out_thumb = os.path.join(THUMBS_DIR, f"t{idx:02d}.webp")
        thumb.save(out_thumb, "WEBP", quality=82, method=6)

    print(f"Built {len(rendered)} spread images + thumbnails.")


def build_single_pages(pdftoppm: str, tmpdir: str) -> None:
    if os.path.exists(PAGES_DIR):
        shutil.rmtree(PAGES_DIR)
    os.makedirs(PAGES_DIR, exist_ok=True)

    cover_front = Image.open(os.path.join(tmpdir, "spread-01.png")).convert("RGB")
    cover_front.resize((1080, 1080), Image.Resampling.LANCZOS).save(
        os.path.join(PAGES_DIR, "p00.webp"), "WEBP", quality=88, method=6
    )

    cover_back = Image.open(os.path.join(tmpdir, "spread-18.png")).convert("RGB")
    cover_back.resize((1080, 1080), Image.Resampling.LANCZOS).save(
        os.path.join(PAGES_DIR, "p31.webp"), "WEBP", quality=88, method=6
    )

    prefix = os.path.join(tmpdir, "lulu")
    subprocess.run([pdftoppm, "-png", "-r", "150", LULU_PDF, prefix], check=True)
    lulu_files = sorted(
        f for f in os.listdir(tmpdir) if f.startswith("lulu-") and f.endswith(".png")
    )
    if len(lulu_files) != 30:
        raise RuntimeError(f"Expected 30 Lulu interior pages, got {len(lulu_files)}")

    for page_num, fname in enumerate(lulu_files, start=1):
        im = Image.open(os.path.join(tmpdir, fname)).convert("RGB")
        w, h = im.size
        bleed_x = int(round(w * (0.125 / 8.75)))
        bleed_y = int(round(h * (0.125 / 8.75)))
        trimmed = im.crop((bleed_x, bleed_y, w - bleed_x, h - bleed_y))
        resized = trimmed.resize((1080, 1080), Image.Resampling.LANCZOS)
        resized.save(
            os.path.join(PAGES_DIR, f"p{page_num:02d}.webp"),
            "WEBP",
            quality=88,
            method=6,
        )

    print("Built 32 trimmed 8.5x8.5 square single-page images (Cover + pp. 1–30 + Back).")


def build_og_card(tmpdir: str) -> None:
    os.makedirs(os.path.dirname(OG_PATH), exist_ok=True)
    W, H = 1200, 630
    bg = Image.new("RGB", (W, H), (30, 36, 43))
    draw = ImageDraw.Draw(bg)

    # Subtle architectural ink gradient
    for y in range(H):
        t = y / (H - 1)
        r = int(26 + t * 12)
        g = int(32 + t * 14)
        b = int(39 + t * 17)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # Warm brass ambient glow behind book cover
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse((710, 40, 1185, 530), fill=(200, 139, 46, 30))
    gdraw.ellipse((40, 420, 260, 610), fill=(196, 69, 43, 18))
    glow = glow.filter(ImageFilter.GaussianBlur(48))
    bg = Image.alpha_composite(bg.convert("RGBA"), glow).convert("RGB")

    # Crisp Front Cover framed on right with drop shadow
    cover = Image.open(os.path.join(tmpdir, "spread-01.png")).convert("RGB")
    book_size = 472
    cover_res = cover.resize((book_size, book_size), Image.Resampling.LANCZOS)

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    bx, by = 668, 79
    sdraw.rounded_rectangle(
        (bx + 12, by + 18, bx + book_size + 12, by + book_size + 18),
        radius=10,
        fill=(8, 10, 14, 155),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    bg = Image.alpha_composite(bg.convert("RGBA"), shadow).convert("RGB")
    bg.paste(cover_res, (bx, by))

    draw = ImageDraw.Draw(bg)
    draw.rectangle(
        (bx, by, bx + book_size - 1, by + book_size - 1),
        outline=(200, 139, 46),
        width=2,
    )

    f_eye = ImageFont.truetype(os.path.join(BOOK_FONTS, "Plex-Bold.ttf"), 16)
    f_title = ImageFont.truetype(os.path.join(BOOK_FONTS, "Literata.ttf"), 56)
    f_sub = ImageFont.truetype(os.path.join(BOOK_FONTS, "Literata-Italic.ttf"), 25)
    f_mono = ImageFont.truetype(os.path.join(BOOK_FONTS, "PlexMono-Regular.ttf"), 17)
    f_body = ImageFont.truetype(os.path.join(BOOK_FONTS, "Plex-Regular.ttf"), 20)

    lx = 68
    draw.text((lx, 104), "ILLUSTRATED COFFEE-TABLE BOOK  ·  30 PAGES", font=f_eye, fill=(217, 155, 43))
    draw.text((lx, 142), "Polite Confessions", font=f_title, fill=(250, 246, 238))
    draw.text((lx, 218), "A human guide to AI folly", font=f_sub, fill=(221, 213, 199))
    draw.line([(lx, 272), (lx + 96, 272)], fill=(184, 82, 51), width=3)

    draw.text((lx, 304), "“From what I can see…”", font=f_sub, fill=(235, 229, 218))
    draw.text((lx, 344), "“I went with a lighter alternative.”", font=f_sub, fill=(235, 229, 218))
    draw.text((lx, 384), "“The stronger test would be…”", font=f_sub, fill=(217, 155, 43))

    draw.text((lx, 476), "Read free online or download the print-ready PDF", font=f_body, fill=(203, 209, 216))
    draw.text((lx, 514), "politeconfessions.com", font=f_eye, fill=(217, 155, 43))

    bg.save(OG_PATH, "JPEG", quality=90, optimize=True)
    print(f"Built Open Graph share card: {OG_PATH}")


def main() -> None:
    pdftoppm = find_pdftoppm()
    with tempfile.TemporaryDirectory(prefix="pc_web_") as tmpdir:
        build_spreads_and_thumbs(pdftoppm, tmpdir)
        build_single_pages(pdftoppm, tmpdir)
        build_og_card(tmpdir)


if __name__ == "__main__":
    main()
