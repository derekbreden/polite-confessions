#!/usr/bin/env python3
"""
Prepare all v2 minimalist plates for print & web:
  - Gently normalize near-paper background pixels to exact #FAF6EE (250, 246, 238)
    so illustrations float seamlessly on archival cream paper with zero box edges.
  - Compose panoramic spreads onto exact 3450x1750 px (17.25"x8.75" @ 200 DPI)
    canvases with consistent ground-line horizon, clean bleed extensions, and
    spine-safe exclusion zones (zero character/prop clipping across x=50%).
  - Compose 1:1 plates onto exact 1750x1750 px (8.75"x8.75" @ 200 DPI) canvases.
"""
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "book", "illustrations")
OUT_DIR = os.path.join(SRC_DIR, "prepared")
os.makedirs(OUT_DIR, exist_ok=True)

CREAM = (250, 246, 238)
SPREAD_W, SPREAD_H = 3450, 1750
SQUARE_S = 1750


def normalize_paper(im: Image.Image, sample_pt=(20, 20), lo=15, hi=30) -> Image.Image:
    """Snap near-paper pixels smoothly to exact #FAF6EE without touching ink or fills."""
    im = im.convert("RGB")
    w, h = im.size
    px = im.load()
    # Median of 5x5 patch around sample_pt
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
                t = (d - lo) / span  # 0 -> cream, 1 -> original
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


def sample_ground_band(im: Image.Image, gy: int, sample_x: int, half_h: int = 4) -> Image.Image:
    """Grab a 1px-wide vertical strip across the ground line to extend seamlessly."""
    return im.crop((sample_x, gy - half_h, sample_x + 1, gy + half_h + 1))


def extend_ground_line(canvas: Image.Image, gy: int, strip: Image.Image, x0: int, x1: int, half_h: int = 4):
    if x1 <= x0:
        return
    tiled = strip.resize((x1 - x0, strip.height), Image.Resampling.NEAREST)
    canvas.paste(tiled, (x0, gy - half_h))


def prep_centered_spread(
    name: str,
    target_ground_y: int = 1525,
    scale_h: int = 1600,
    extend_ground_edges: bool = False,
    ground_sample_x_ratio: float = 0.50,
    shift_x: int = 0,
):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    gy_raw = find_ground_y(raw)
    scale = scale_h / raw.height
    nw = int(round(raw.width * scale))
    nh = int(round(raw.height * scale))
    resized = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    gy_scaled = int(round(gy_raw * scale))

    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = (SPREAD_W - nw) // 2 + shift_x
    oy = target_ground_y - gy_scaled
    # Ensure bottom never clips
    if oy + nh > SPREAD_H:
        oy = SPREAD_H - nh
    canvas.paste(resized, (ox, oy))

    if extend_ground_edges:
        final_gy = oy + gy_scaled
        sx = int(round(nw * ground_sample_x_ratio))
        strip = sample_ground_band(resized, gy_scaled, sx, half_h=5)
        extend_ground_line(canvas, final_gy, strip, 0, ox + 4, half_h=5)
        extend_ground_line(canvas, final_gy, strip, ox + nw - 4, SPREAD_W, half_h=5)

    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (centered, shift_x={shift_x}, ground_y={oy + gy_scaled})")


def erase_box(im: Image.Image, box: tuple[int, int, int, int], fill=CREAM) -> Image.Image:
    out = im.copy()
    ImageDraw.Draw(out).rectangle(box, fill=fill)
    return out


def clean_vault_setup_bars(raw: Image.Image) -> Image.Image:
    """
    Remove leaked ochre-gold diagonal pixels strictly inside the circular wheel
    of v2_s13_vault_setup, and harmonize the exterior vault X-bars smoothly to
    match v2_s14_vault_reveal's crisp architectural steel-gray (112, 113, 115).
    """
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
                # Inside wheel: wipe any warm/gold bleed (including faint anti-alias edges) cleanly to flat steel fill
                if warmth > 3 and (r + g + b) > 340:
                    px[x, y] = steel
            elif dist > 132.0 and warmth > 12 and r > 110:
                # Exterior X-bars: map smoothly from ochre-gold to architectural steel-gray
                t = min(1.0, max(0.0, (warmth - 10.0) / 72.0))
                px[x, y] = (
                    int(round(r * (1.0 - t) + bar_gray[0] * t)),
                    int(round(g * (1.0 - t) + bar_gray[1] * t)),
                    int(round(b * (1.0 - t) + bar_gray[2] * t)),
                )
    return out


def prep_spine_widened(
    name: str,
    split_x_raw: int,
    left_target_x: int,
    right_target_x: int,
    target_ground_y: int = 1530,
    scale_h: int = 1600,
    extend_top_wall_col_raw: int | None = None,
    erase_raw_box: tuple[int, int, int, int] | None = None,
):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    if erase_raw_box is not None:
        raw = erase_box(raw, erase_raw_box, fill=CREAM)
    gy_raw = find_ground_y(raw)
    scale = scale_h / raw.height
    nw = int(round(raw.width * scale))
    nh = int(round(raw.height * scale))
    resized = raw.resize((nw, nh), Image.Resampling.LANCZOS)
    gy_scaled = int(round(gy_raw * scale))
    split_s = int(round(split_x_raw * scale))

    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    oy = target_ground_y - gy_scaled
    if oy + nh > SPREAD_H:
        oy = SPREAD_H - nh
    final_gy = oy + gy_scaled

    left_part = resized.crop((0, 0, split_s, nh))
    right_part = resized.crop((split_s, 0, nw, nh))

    canvas.paste(left_part, (left_target_x, oy))
    canvas.paste(right_part, (right_target_x, oy))

    # Sample clean ground line just left of split and extend seamlessly across gap & edges
    strip = sample_ground_band(resized, gy_scaled, max(10, split_s - 20), half_h=5)
    extend_ground_line(canvas, final_gy, strip, 0, left_target_x + 4, half_h=5)
    extend_ground_line(canvas, final_gy, strip, left_target_x + split_s - 4, right_target_x + 4, half_h=5)
    if extend_top_wall_col_raw is None:
        extend_ground_line(canvas, final_gy, strip, right_target_x + right_part.width - 4, SPREAD_W, half_h=5)
    else:
        # Extend the vertical right room wall cleanly up to y=0 if oy > 0
        if oy > 0:
            top_strip = right_part.crop((0, 2, right_part.width, 6))
            canvas.paste(top_strip.resize((right_part.width, oy + 2), Image.Resampling.NEAREST), (right_target_x, 0))

    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (spine-widened, ground_y={final_gy}, gap={left_target_x + split_s}..{right_target_x})")


def prep_edge_bleed_bridge(name: str):
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)))
    scale = SPREAD_H / raw.height
    nw = int(round(raw.width * scale))
    resized = raw.resize((nw, SPREAD_H), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    ox = (SPREAD_W - nw) // 2
    canvas.paste(resized, (ox, 0))
    # Extend leftmost clean cliff column and rightmost clean deck/cliff column cleanly to bleed
    left_col = resized.crop((6, 0, 10, SPREAD_H))
    right_col = resized.crop((nw - 10, 0, nw - 6, SPREAD_H))
    canvas.paste(left_col.resize((ox + 6, SPREAD_H), Image.Resampling.NEAREST), (0, 0))
    canvas.paste(right_col.resize((SPREAD_W - (ox + nw) + 6, SPREAD_H), Image.Resampling.NEAREST), (ox + nw - 6, 0))
    canvas.save(os.path.join(OUT_DIR, name), quality=95, subsampling=0)
    print(f"Prepared {name} (edge-bleed bridge)")


def prep_vault_setup(name: str):
    # Sample top-right cream sky (top-left is cool steel vault!)
    raw = normalize_paper(Image.open(os.path.join(SRC_DIR, name)), sample_pt=(1350, 20), lo=14, hi=26)
    raw = clean_vault_setup_bars(raw)
    gy_raw = find_ground_y(raw)
    # Crop 100px off far-left already-cropped steel vault so Human lands cleanly on p. 26 (x ~ 41%)
    crop_l = 100
    cropped = raw.crop((crop_l, 0, raw.width, raw.height))
    scale = 1555 / gy_raw  # keeps vault bleeding cleanly from y=0 and ground_y at 1555px
    nw = int(round(cropped.width * scale))
    nh = int(round(cropped.height * scale))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (SPREAD_W, SPREAD_H), CREAM)
    canvas.paste(resized, (0, 0))
    # Extend crisp horizontal ground line cleanly to right bleed edge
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
    # 1:1 square plates
    prep_square("v2_cover_front.jpg", scale_size=1560, offset_y=75)
    prep_square("v2_p03_title.jpg", scale_size=1580, offset_y=45)
    prep_square("v2_s10a_agent_no.jpg", scale_size=1750, offset_y=0)
    prep_square("v2_s10b_human_six.jpg", scale_size=1600, offset_y=15)

    # Centered panoramic spreads (consistent calm horizon y ~ 1525..1545)
    prep_centered_spread("v2_s02_paint.jpg", target_ground_y=1470, scale_h=1600, extend_ground_edges=False)
    # Pixel-locked pair 01 (Spreads 3 & 4)
    prep_centered_spread("v2_s03_sign_left.jpg", target_ground_y=1525, scale_h=1600, extend_ground_edges=False)
    prep_centered_spread("v2_s04_sign_right.jpg", target_ground_y=1525, scale_h=1600, extend_ground_edges=False)
    # Spine-widened pair 02 (Spreads 5 & 6 — aligned ground_y=1540; clean stray nose on s05 Human)
    prep_spine_widened("v2_s05_clean_floor.jpg", split_x_raw=650, left_target_x=80, right_target_x=1960, target_ground_y=1540, scale_h=1600, erase_raw_box=(468, 497, 487, 509))
    prep_spine_widened("v2_s06_closet_chair.jpg", split_x_raw=642, left_target_x=110, right_target_x=1920, target_ground_y=1540, scale_h=1600, extend_top_wall_col_raw=1220)
    # Edge-bleed pair 03 (Spreads 7 & 8 — Bridge)
    prep_edge_bleed_bridge("v2_s07_bridge_setup.jpg")
    prep_edge_bleed_bridge("v2_s08_bridge_gap.jpg")
    # Pair 04 Setup (Spread 9 — Six Reports)
    prep_centered_spread("v2_s09_reports_setup.jpg", target_ground_y=1530, scale_h=1600, extend_ground_edges=False)
    # Pixel-locked pair 05 (Spreads 11 & 12 — Curtain Drop)
    prep_centered_spread("v2_s11_curtain_setup.jpg", target_ground_y=1535, scale_h=1600, extend_ground_edges=False)
    prep_centered_spread("v2_s12_upside_down.jpg", target_ground_y=1535, scale_h=1600, extend_ground_edges=False)
    # Pair 06 Grand Climax (Spreads 13 & 14 — Vault Fortress & Side Screen Door)
    prep_vault_setup("v2_s13_vault_setup.jpg")
    prep_centered_spread("v2_s14_vault_reveal.jpg", target_ground_y=1555, scale_h=1600, extend_ground_edges=True, ground_sample_x_ratio=0.71, shift_x=40)
    # Quiet Closing (Spread 15 — Empty Room)
    prep_centered_spread("v2_s15_empty_room.jpg", target_ground_y=1525, scale_h=1600, extend_ground_edges=False)


if __name__ == "__main__":
    main()
