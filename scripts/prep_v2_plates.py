#!/usr/bin/env python3
"""
Prepare all Polite Confessions v3 minimalist plates for print & web:
  - Normalize near-paper background pixels smoothly to exact #FAF6EE (250, 246, 238)
    so every illustration floats seamlessly on archival cream paper with zero box edges.
  - Compose panoramic spreads onto exact 3450x1750 px (17.25"x8.75" @ 200 DPI)
    full-bleed canvases with consistent ground-line horizon, clean bleed extensions,
    and spine-safe exclusion zones.
  - Compose 1:1 plates onto exact 1750x1750 px (8.75"x8.75" @ 200 DPI) canvases.
"""
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "book", "illustrations")
OUT_DIR = os.path.join(SRC_DIR, "prepared")
os.makedirs(OUT_DIR, exist_ok=True)

CREAM = (250, 246, 238)
INK = (35, 34, 32)
SPREAD_W, SPREAD_H = 3450, 1750
SQUARE_S = 1750


def normalize_paper(im: Image.Image, sample_pt=(20, 20), lo=15, hi=30) -> Image.Image:
    """Snap near-paper pixels smoothly to exact #FAF6EE without touching ink or fills."""
    im = im.convert("RGB")
    w, h = im.size
    px = im.load()
    rs, gs, bs = [], [], []
    sx, sy = sample_pt
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            r, g, b = px[max(0, min(w - 1, sx + dx)), max(0, min(h - 1, sy + dy))]
            rs.append(r); gs.append(g); bs.append(b)
    rs.sort(); gs.sort(); bs.sort()
    br, bg, bb = rs[12], gs[12], bs[12]
    tr, tg, tb = CREAM

    out = im.copy()
    opx = out.load()
    span = float(hi - lo)
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            d = max(abs(r - br), abs(g - bg), abs(b - bb))
            if d <= lo:
                opx[x, y] = (tr, tg, tb)
            elif d < hi:
                t = (d - lo) / span
                opx[x, y] = (
                    int(round(tr * (1.0 - t) + r * t)),
                    int(round(tg * (1.0 - t) + g * t)),
                    int(round(tb * (1.0 - t) + b * t)),
                )
    return out


def find_ground_y(im: Image.Image) -> int:
    w, h = im.size
    px = im.load()
    best_y, best_c = int(h * 0.9), -1
    for y in range(int(h * 0.65), h):
        c = sum(1 for x in range(0, w, 3) if (px[x, y][0] + px[x, y][1] + px[x, y][2]) < 360)
        if c > best_c:
            best_c, best_y = c, y
    return best_y


def sample_ground_band(im: Image.Image, gy: int, sample_x: int, half_h: int = 5) -> Image.Image:
    return im.crop((sample_x, gy - half_h, sample_x + 1, gy + half_h + 1))


def extend_ground_line(canvas: Image.Image, gy: int, strip: Image.Image, x0: int, x1: int, half_h: int = 5):
    if x1 <= x0:
        return
    tiled = strip.resize((x1 - x0, strip.height), Image.Resampling.NEAREST)
    canvas.paste(tiled, (x0, gy - half_h))


def erase_box(im: Image.Image, box: tuple[int, int, int, int], fill=CREAM) -> Image.Image:
    out = im.copy()
    ImageDraw.Draw(out).rectangle(box, fill=fill)
    return out


def fix_s10_human_pupils(im: Image.Image) -> Image.Image:
    """Flip each hand-drawn eye oval horizontally so gaze locks up-left onto the golden sticky note organically."""
    out = im.copy()
    for box in [(411, 484, 449, 508), (470, 480, 504, 502)]:
        eye = out.crop(box).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        out.paste(eye, (box[0], box[1]))
    return out


def clean_vault_setup_bars(raw: Image.Image) -> Image.Image:
    """Wipe leaked gold pixels inside wheel on v2_s13 and harmonize exterior X-bars to steel-gray."""
    out = raw.copy().convert("RGB")
    px = out.load()
    w, h = out.size
    cx, cy = 278.0, 381.0
    steel = (210, 219, 224)
    bar_gray = (112, 114, 117)
    for y in range(h):
        for x in range(min(576, w)):
            r, g, b = px[x, y]
            warmth = r - b
            dist = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if dist < 127.0:
                if warmth > 3 and (r + g + b) > 340:
                    px[x, y] = steel
            elif dist > 132.0 and warmth > 12 and r > 110:
                t = min(1.0, max(0.0, (warmth - 10.0) / 72.0))
                px[x, y] = (
                    int(round(r * (1.0 - t) + bar_gray[0] * t)),
                    int(round(g * (1.0 - t) + bar_gray[1] * t)),
                    int(round(b * (1.0 - t) + bar_gray[2] * t)),
                )
    return out


def prep_centered_spread(
    name: str,
    target_ground_y: int = 1530,
    scale_h: int = 1600,
    extend_ground_edges: bool = True,
    ground_sample_x_ratio: float = 0.50,
    shift_x: int = 0,
    erase_raw_box: tuple[int, int, int, int] | None = None,
    post_fn=None,
):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    if erase_raw_box is not None:
        raw = erase_box(raw, erase_raw_box, fill=CREAM)
    if post_fn is not None:
        raw = post_fn(raw)
    gy_raw = find_ground_y(raw)
    scale = scale_h / raw.height
    nw = int(round(raw.width * scale))
    nh = int(round(raw.height * scale))
    resized = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    gy_scaled = int(round(gy_raw * scale))

    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = (SPREAD_W - nw) // 2 + shift_x
    oy = target_ground_y - gy_scaled
    if oy + nh > SPREAD_H:
        oy = SPREAD_H - nh
    canvas.paste(resized, (ox, oy))

    if extend_ground_edges:
        final_gy = oy + gy_scaled
        strip_l = sample_ground_band(resized, gy_scaled, 12, half_h=10)
        strip_r = sample_ground_band(resized, gy_scaled, nw - 13, half_h=10)
        extend_ground_line(canvas, final_gy, strip_l, 0, ox + 12, half_h=10)
        extend_ground_line(canvas, final_gy, strip_r, ox + nw - 12, SPREAD_W, half_h=10)

    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (centered, shift_x={shift_x}, ground_y={oy + gy_scaled})")


def prep_right_flush(
    name: str,
    target_ground_y: int = 1530,
    scale_h: int = 1600,
    left_split_x_raw: int | None = None,
    left_shift_px: int = 0,
):
    """Align cropped-right spread flush against x=SPREAD_W so cropped barrel bleeds cleanly off right edge."""
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    gy_raw = find_ground_y(raw)
    scale = scale_h / raw.height
    nw = int(round(raw.width * scale))
    nh = int(round(raw.height * scale))
    resized = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    gy_scaled = int(round(gy_raw * scale))

    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = SPREAD_W - nw
    oy = target_ground_y - gy_scaled
    if oy + nh > SPREAD_H:
        oy = SPREAD_H - nh
    final_gy = oy + gy_scaled
    strip = sample_ground_band(resized, gy_scaled, int(round(nw * 0.50)), half_h=5)

    if left_split_x_raw is not None and left_shift_px != 0:
        sp = int(round(left_split_x_raw * scale))
        canvas.paste(resized.crop((0, 0, sp, nh)), (ox + left_shift_px, oy))
        canvas.paste(resized.crop((sp, 0, nw, nh)), (ox + sp, oy))
        extend_ground_line(canvas, final_gy, strip, 0, ox + left_shift_px + 6, half_h=5)
        extend_ground_line(canvas, final_gy, strip, ox + left_shift_px + sp - 6, ox + sp + 6, half_h=5)
    else:
        canvas.paste(resized, (ox, oy))
        extend_ground_line(canvas, final_gy, strip, 0, ox + 6, half_h=5)

    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (right-flush, ox={ox}, left_shift={left_shift_px}, ground_y={final_gy})")


def prep_top_bleed_ropes(name: str, target_ground_y: int = 1530, scale_h: int = 1600):
    """Center spread and extend the top 6px of straight vertical balloon ropes seamlessly to y=0."""
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    gy_raw = find_ground_y(raw)
    scale = scale_h / raw.height
    nw = int(round(raw.width * scale))
    nh = int(round(raw.height * scale))
    resized = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    gy_scaled = int(round(gy_raw * scale))

    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = (SPREAD_W - nw) // 2
    oy = target_ground_y - gy_scaled
    if oy + nh > SPREAD_H:
        oy = SPREAD_H - nh
    canvas.paste(resized, (ox, oy))

    # Extend vertical ropes cleanly to top bleed edge y=0
    if oy > 0:
        top_band = resized.crop((0, 4, nw, 8))
        canvas.paste(top_band.resize((nw, oy + 5), Image.Resampling.NEAREST), (ox, 0))

    final_gy = oy + gy_scaled
    strip_l = sample_ground_band(resized, gy_scaled, 12, half_h=10)
    strip_r = sample_ground_band(resized, gy_scaled, nw - 13, half_h=10)
    extend_ground_line(canvas, final_gy, strip_l, 0, ox + 12, half_h=10)
    extend_ground_line(canvas, final_gy, strip_r, ox + nw - 12, SPREAD_W, half_h=10)

    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (top-bleed ropes, oy={oy}, ground_y={final_gy})")


def prep_edge_bleed_bridge(name: str, shift_x: int = 0):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    scale = SPREAD_H / raw.height
    nw = int(round(raw.width * scale))
    resized = raw.resize((nw, SPREAD_H), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = (SPREAD_W - nw) // 2 + shift_x
    canvas.paste(resized, (ox, 0))
    left_col = resized.crop((6, 0, 10, SPREAD_H))
    right_col = resized.crop((nw - 10, 0, nw - 6, SPREAD_H))
    if ox > 0:
        canvas.paste(left_col.resize((ox + 6, SPREAD_H), Image.Resampling.NEAREST), (0, 0))
    rem_r = SPREAD_W - (ox + nw)
    if rem_r > 0:
        canvas.paste(right_col.resize((rem_r + 6, SPREAD_H), Image.Resampling.NEAREST), (ox + nw - 6, 0))
    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (edge-bleed bridge, shift_x={shift_x})")


def prep_vault_setup(name: str):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)), sample_pt=(1350, 20), lo=14, hi=26)
    raw = clean_vault_setup_bars(raw)
    gy_raw = find_ground_y(raw)
    crop_l = 100
    cropped = raw.crop((crop_l, 0, raw.width, raw.height))
    scale = 1555 / gy_raw
    nw = int(round(cropped.width * scale))
    nh = int(round(cropped.height * scale))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    canvas.paste(resized, (0, 0))
    strip = sample_ground_band(resized, 1555, nw - 40, half_h=5)
    extend_ground_line(canvas, 1555, strip, nw - 8, SPREAD_W, half_h=5)
    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (vault cropped-left flush top-left, ground_y=1555)")


def prep_square(name: str, scale_size: int = 1750, offset_y: int = 0):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    resized = raw.resize((scale_size, scale_size), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (SQUARE_S, SQUARE_S), CREAM)
    ox = (SQUARE_S - scale_size) // 2
    canvas.paste(resized, (ox, offset_y))
    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (square {scale_size}px, oy={offset_y})")


def main():
    # Preserved 1:1 square plates
    prep_square("v2_cover_front.jpg", scale_size=1560, offset_y=75)
    prep_square("v2_p03_title.jpg", scale_size=1580, offset_y=45)

    # Preserved Overture (Spread 2)
    prep_centered_spread("v2_s02_paint.jpg", target_ground_y=1470, scale_h=1600, extend_ground_edges=False)

    # Entry 01 (Spreads 3–4 — Telescope & Ochre-Gold Lens Cap)
    prep_right_flush("v3_s03_telescope_setup.jpg", target_ground_y=1530, scale_h=1600, left_split_x_raw=680, left_shift_px=-240)
    prep_centered_spread("v3_s04_telescope_cap.jpg", target_ground_y=1530, scale_h=1600, extend_ground_edges=True)

    # Entry 02 (Spreads 5–6 — Hot-Air Balloon Basket & Tiny Party Balloon)
    prep_top_bleed_ropes("v3_s05_balloon_setup.jpg", target_ground_y=1535, scale_h=1600)
    prep_centered_spread(
        "v3_s06_balloon_reveal.jpg",
        target_ground_y=1535,
        scale_h=1600,
        extend_ground_edges=True,
        erase_raw_box=(414, 485, 428, 498),
    )

    # Entry 03 (Spreads 7–8 — Hollow 2D Cottage Facade)
    prep_centered_spread(
        "v3_s07_cottage_front.jpg",
        target_ground_y=1535,
        scale_h=1600,
        extend_ground_edges=False,
        shift_x=-85,
        erase_raw_box=(508, 498, 524, 512),
    )
    prep_centered_spread("v3_s08_cottage_cutout.jpg", target_ground_y=1535, scale_h=1600, extend_ground_edges=False)

    # Entry 04 (Spreads 9–10 — Classical Marble Bust & Sticky Note)
    prep_centered_spread("v3_s09_bust_back.jpg", target_ground_y=1535, scale_h=1600, extend_ground_edges=False)
    prep_centered_spread(
        "v3_s10_bust_front.jpg",
        target_ground_y=1535,
        scale_h=1600,
        extend_ground_edges=False,
        post_fn=fix_s10_human_pupils,
    )

    # Entry 05 (Spreads 11–12 — Canyon Bridge Cutoff & Tiny Offered Plank)
    prep_edge_bleed_bridge("v3_s11_bridge_setup.jpg", shift_x=0)
    prep_edge_bleed_bridge("v3_s12_bridge_reveal.jpg", shift_x=42)

    # Entry 06 Climax (Spreads 13–14 — Bank Vault & Side Screen Door w/ Planted Tennis Ball)
    prep_vault_setup("v2_s13_vault_setup.jpg")
    prep_centered_spread("v4_s14_vault_reveal.jpg", target_ground_y=1555, scale_h=1600, extend_ground_edges=True, ground_sample_x_ratio=0.71, shift_x=40)

    # Coda (Spread 15 — Walkout & Dog-Ball Standoff)
    prep_centered_spread("v4_s15_dog_ball_coda.jpg", target_ground_y=1530, scale_h=1380, extend_ground_edges=True)


if __name__ == "__main__":
    main()
