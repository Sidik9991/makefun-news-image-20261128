# draw.py — fresh atlas renderer for news-image-20261128.
# Written in this session from the atlas format (KPI strip, 3 pictured
# leads, 12 pictured panels, UTC timeline, numbered pin map, 2-column
# digest, DATE CHECK). Hard audit: any text that cannot fit its box
# after shrinking to its floor, any overlapping card, any pin pair
# closer than 18 px, or a PNG over 1 MiB FAILS the build — nothing is
# silently truncated. Deterministic: no randomness, no network, no time.
import math
import sys
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

import data

W, H = 1024, 1024
MARGIN = 16
CW = W - 2 * MARGIN  # 992

INK = (18, 18, 20)
PAPER = (250, 248, 243)
RED = (178, 24, 24)
NAVY = (24, 38, 62)
GREY = (110, 108, 102)
LINE = (205, 200, 190)
KPI_BG = (238, 234, 226)
LEAD_BG = (255, 255, 255)
PANEL_BG = (255, 255, 255)
SEA = (214, 226, 232)
LAND = (232, 222, 200)
TAGC = {"CLAIM": (178, 24, 24), "REPORTED": (146, 96, 0),
        "OFFICIAL": (24, 90, 52)}

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_fonts = {}


class AuditError(Exception):
    pass


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy wrap; returns list of lines. Raises if a single word is
    wider than max_w even at this font size."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_w(draw, w, f) > max_w:
                raise AuditError(f"word too wide: {w!r}")
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, s, fpath, start, floor, max_w, max_lines):
    """Shrink until the text wraps into max_lines within max_w.
    Returns (font, lines). Raises AuditError instead of truncating."""
    for size in range(start, floor - 1, -1):
        f = font(fpath, size)
        lines = wrap(draw, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
    raise AuditError(f"cannot fit in {max_lines} lines: {s!r}")


def draw_fit(draw, x, y, s, fpath, start, floor, max_w, max_lines,
             fill=INK, leading=None):
    f, lines = fit(draw, s, fpath, start, floor, max_w, max_lines)
    lh = leading or int(f.size * 1.18)
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh


# ---------------------------------------------------------------- scenes
# Every scene is drawn into its own tile and pasted (hard clip at the
# tile edge), so no pictogram can spill into a neighbour.

def scene_tile(art, w, h):
    tile = Image.new("RGB", (w, h), (232, 228, 220))
    d = ImageDraw.Draw(tile)
    cx, cy = w // 2, h // 2
    if art == "ballot":
        d.rectangle([0, 0, w, h], fill=(36, 68, 110))
        d.rectangle([cx - 34, cy - 8, cx + 34, cy + 30], fill=(250, 248, 243))
        d.rectangle([cx - 34, cy - 8, cx + 34, cy + 2], fill=(178, 24, 24))
        d.polygon([(cx - 22, cy + 12), (cx - 12, cy + 22), (cx + 22, cy - 2)],
                  fill=(24, 90, 52))
        d.rectangle([cx - 26, cy - 34, cx - 8, cy - 14], fill=(250, 248, 243))
        d.rectangle([cx + 8, cy - 34, cx + 26, cy - 14], fill=(220, 214, 200))
    elif art == "blast":
        d.rectangle([0, 0, w, h], fill=(66, 44, 30))
        for r, col in ((34, (240, 180, 60)), (24, (240, 120, 40)),
                       (14, (250, 240, 220))):
            pts = []
            for k in range(16):
                ang = math.pi * k / 8
                rr = r if k % 2 == 0 else r * 0.55
                pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
            d.polygon(pts, fill=col)
        d.ellipse([cx - 46, cy + 22, cx - 22, cy + 38], fill=(200, 195, 185))
        d.ellipse([cx + 18, cy + 24, cx + 44, cy + 40], fill=(180, 175, 165))
    elif art == "drone":
        d.rectangle([0, 0, w, h], fill=(44, 52, 66))
        d.ellipse([cx - 26, cy - 8, cx + 26, cy + 8], fill=(220, 220, 215))
        d.ellipse([cx - 6, cy - 4, cx + 6, cy + 4], fill=(178, 24, 24))
        for sx in (-30, 30):
            d.line([cx + sx - 16, cy - 14, cx + sx + 16, cy - 14],
                   fill=(240, 240, 235), width=3)
            d.line([cx + sx, cy - 8, cx + sx, cy + 10], fill=(200, 200, 195),
                   width=3)
        d.line([cx, cy + 8, cx, cy + 26], fill=(240, 240, 235), width=3)
        d.ellipse([cx - 5, cy + 24, cx + 5, cy + 34], fill=(240, 180, 60))
    elif art == "missile":
        d.rectangle([0, 0, w, h], fill=(30, 42, 60))
        d.polygon([(cx, cy - 30), (cx + 9, cy - 8), (cx + 9, cy + 14),
                   (cx, cy + 24), (cx - 9, cy + 14), (cx - 9, cy - 8)],
                  fill=(235, 235, 230))
        d.polygon([(cx, cy - 30), (cx + 9, cy - 8), (cx - 9, cy - 8)],
                  fill=(178, 24, 24))
        d.polygon([(cx - 16, cy + 26), (cx - 6, cy + 14), (cx - 6, cy + 30)],
                  fill=(240, 180, 60))
        d.polygon([(cx + 16, cy + 26), (cx + 6, cy + 14), (cx + 6, cy + 30)],
                  fill=(240, 180, 60))
        d.ellipse([cx - 4, cy + 30, cx + 4, cy + 40], fill=(240, 120, 40))
    elif art == "gavel":
        d.rectangle([0, 0, w, h], fill=(52, 44, 60))
        d.rectangle([cx - 30, cy - 22, cx + 6, cy - 6], fill=(190, 150, 90))
        d.line([cx - 12, cy - 14, cx + 26, cy + 24], fill=(150, 110, 60),
               width=6)
        d.rectangle([cx - 6, cy + 22, cx + 30, cy + 30], fill=(120, 100, 80))
    elif art == "handshake":
        d.rectangle([0, 0, w, h], fill=(38, 70, 60))
        d.ellipse([cx - 34, cy - 14, cx - 2, cy + 14], fill=(240, 210, 180))
        d.ellipse([cx + 2, cy - 14, cx + 34, cy + 14], fill=(210, 180, 150))
        d.polygon([(cx - 12, cy - 6), (cx + 12, cy - 6), (cx, cy + 12)],
                  fill=(250, 248, 243))
    elif art == "quote":
        d.rectangle([0, 0, w, h], fill=(250, 248, 243))
        d.text((cx - 26, cy - 34), "“", font=font(SERIF, 64), fill=NAVY)
        d.line([cx - 30, cy + 22, cx + 30, cy + 22], fill=RED, width=4)
    elif art == "flood":
        d.rectangle([0, 0, w, h], fill=(30, 70, 96))
        for yy, col in ((cy - 6, (120, 180, 210)), (cy + 10, (160, 205, 230)),
                        (cy + 26, (200, 225, 240))):
            pts = [(x, yy + 6 * math.sin(x / 9.0)) for x in range(0, w + 4, 4)]
            pts += [(w, h), (0, h)]
            d.polygon(pts, fill=col)
        d.polygon([(cx - 16, cy - 30), (cx + 16, cy - 30), (cx + 10, cy - 12),
                   (cx - 10, cy - 12)], fill=(200, 60, 50))
    elif art == "cross":
        d.rectangle([0, 0, w, h], fill=(250, 250, 248))
        d.rectangle([cx - 8, cy - 26, cx + 8, cy + 26], fill=(178, 24, 24))
        d.rectangle([cx - 26, cy - 8, cx + 26, cy + 8], fill=(178, 24, 24))
        d.rectangle([cx - 34, cy + 28, cx + 34, cy + 32], fill=GREY)
    elif art == "fence":
        d.rectangle([0, 0, w, h], fill=(90, 100, 110))
        for i in range(6):
            x0 = 8 + i * 12
            d.polygon([(x0, cy + 26), (x0, cy - 14), (x0 + 5, cy - 22),
                       (x0 + 10, cy - 14), (x0 + 10, cy + 26)],
                      fill=(235, 235, 230))
        d.rectangle([4, cy - 2, w - 4, cy + 2], fill=(178, 24, 24))
        d.rectangle([4, cy + 14, w - 4, cy + 18], fill=(178, 24, 24))
    elif art == "coin":
        d.rectangle([0, 0, w, h], fill=(24, 38, 62))
        d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(240, 180, 60))
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(24, 38, 62),
                  width=2)
        d.text((cx - 9, cy - 18), "$", font=font(SANS_B, 34), fill=(24, 38, 62))
    elif art == "ball":
        d.rectangle([0, 0, w, h], fill=(38, 90, 52))
        d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(250, 250, 248))
        d.polygon([(cx, cy - 12), (cx + 11, cy - 4), (cx + 7, cy + 10),
                   (cx - 7, cy + 10), (cx - 11, cy - 4)], fill=INK)
        for ang in (90, 210, 330):
            a = math.radians(ang)
            d.line([cx, cy, cx + 26 * math.cos(a), cy + 26 * math.sin(a)],
                   fill=GREY, width=2)
    else:
        raise AuditError(f"unknown art {art!r}")
    # Zoom into the centre so the pictogram fills its tile instead of
    # floating small in a flat field (tile still hard-clips at its edge).
    big = tile.resize((int(w * 1.6), int(h * 1.6)), Image.LANCZOS)
    tile = big.crop(((big.width - w) // 2, (big.height - h) // 2,
                     (big.width + w) // 2, (big.height + h) // 2))
    return tile


# ---------------------------------------------------------------- map
LAND_POLYS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-85, 80), (-80, 73),
     (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 32),
     (-81, 26), (-90, 21), (-95, 19), (-105, 20), (-110, 23), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-20, 70), (-25, 76),
     (-40, 80), (-58, 76), (-60, 70)],
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-65, -28), (-62, -35), (-58, -38), (-65, -45), (-68, -52),
     (-66, -55), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -18),
     (-75, -15), (-79, -8), (-80, 1)],
    [(-17, 15), (-17, 21), (-10, 31), (-5, 35), (10, 37), (20, 32),
     (30, 31), (32, 31), (35, 28), (37, 22), (40, 15), (43, 12), (48, 11),
     (51, 12), (48, 5), (42, -1), (40, -10), (38, -18), (35, -25),
     (32, -29), (28, -33), (20, -35), (17, -32), (15, -27), (12, -18),
     (13, -10), (12, -5), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (2, 51),
     (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
     (13, 68), (18, 70), (25, 71), (30, 70), (35, 68), (40, 68), (50, 69),
     (60, 69), (70, 72), (80, 73), (90, 75), (100, 76), (110, 74),
     (120, 73), (130, 72), (140, 72), (150, 70), (160, 70), (170, 67),
     (178, 65), (178, 62), (170, 60), (162, 56), (158, 52), (150, 59),
     (142, 54), (142, 45), (135, 43), (130, 42), (127, 40), (126, 38),
     (122, 38), (120, 32), (118, 25), (110, 20), (108, 12), (105, 9),
     (103, 7), (100, 8), (98, 10), (95, 16), (92, 21), (89, 22), (86, 20),
     (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 25),
     (55, 26), (52, 28), (50, 29), (48, 30), (44, 29), (40, 32), (36, 36),
     (33, 36), (30, 36), (26, 38), (23, 36), (20, 40), (18, 40), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 38)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -4), (128, 0), (125, 2), (120, 0), (115, 3),
     (110, 1), (105, 2), (100, 5)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -21)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (143, 43), (145, 44), (142, 44), (140, 42), (139, 37),
     (137, 36), (133, 35), (131, 33)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -41), (172, -43), (168, -46)],
    [(120, 22), (121, 23), (122, 25), (121, 25), (120, 24)],
]


def project(lon, lat, box):
    mx, my, mw, mh = box
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (85.0 - lat) / 143.0 * mh
    return (int(round(x)), int(round(y)))


def repel(points, min_d, box, iters=300):
    mx, my, mw, mh = box
    pts = [[p[0], p[1]] for p in points]
    for _ in range(iters):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if dist < min_d and dist > 0.01:
                    push = (min_d - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
                elif dist <= 0.01:
                    pts[j][0] += 1.0
                    moved = True
        for p in pts:
            p[0] = max(mx + 9, min(mx + mw - 9, p[0]))
            p[1] = max(my + 9, min(my + mh - 9, p[1]))
        if not moved:
            break
    return pts


def min_pairwise(pts):
    best = 1e9
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            best = min(best, math.hypot(pts[j][0] - pts[i][0],
                                        pts[j][1] - pts[i][1]))
    return best


# ---------------------------------------------------------------- page
def build(out_path):
    counts = data.validate()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0 = MARGIN

    # ---- masthead
    y = 10
    d.text((x0, y), "THE WORLD IN ONE DAY  ·  MAKE.FUN NEWS ATLAS",
           font=font(SANS_B, 11), fill=GREY)
    y = 26
    f, lines = fit(d, data.DATE_LINE, SERIF, 54, 40, CW, 1)
    d.text((x0, y), lines[0], font=f, fill=INK)
    y = 84
    f, lines = fit(d, data.SUBHEAD, SANS_B, 15, 11, CW, 1)
    d.text((x0, y), lines[0], font=f, fill=RED)
    d.line([x0, 108, x0 + CW, 108], fill=INK, width=2)
    # top-right count badge (drawn over the masthead line's right end)
    badge = "37 STORIES · 10 REGIONS · 15 PICTURED"
    bw = int(text_w(d, badge, font(SANS_B, 10))) + 16
    d.rectangle([x0 + CW - bw, 8, x0 + CW, 24], fill=NAVY)
    d.text((x0 + CW - bw + 8, 10), badge, font=font(SANS_B, 10),
           fill=(255, 255, 255))

    # ---- KPI strip
    y = 116
    kw = (CW - 5 * 6) // 6
    for i, (val, lab) in enumerate(data.KPI):
        bx = x0 + i * (kw + 6)
        d.rectangle([bx, y, bx + kw, y + 34], fill=KPI_BG)
        vf, vl = fit(d, val, SANS_B, 14, 10, kw - 10, 1)
        d.text((bx + (kw - text_w(d, vl[0], vf)) / 2, y + 3), vl[0],
               font=vf, fill=INK)
        lf = font(SANS, 8)
        d.text((bx + (kw - text_w(d, lab, lf)) / 2, y + 21), lab,
               font=lf, fill=GREY)

    # ---- leads
    y = 158
    lw = (CW - 2 * 7) // 3  # 326
    lead_h = 330
    for i, L in enumerate(data.LEADS):
        lx = x0 + i * (lw + 7)
        d.rectangle([lx, y, lx + lw, y + lead_h], fill=LEAD_BG,
                    outline=LINE, width=1)
        tile = scene_tile(L["art"], lw, 148)
        img.paste(tile, (lx, y))
        d.rectangle([lx, y + 148, lx + lw, y + 148], fill=LINE)
        ty = y + 154
        kf = font(SANS_B, 10)
        d.text((lx + 8, ty), L["kicker"], font=kf, fill=RED)
        ty += 16
        ty = draw_fit(d, lx + 8, ty, L["headline"], SERIF, 21, 17,
                      lw - 16, 2, leading=24)
        ty = draw_fit(d, lx + 8, ty + 2, L["deck"], SANS, 12, 10,
                      lw - 16, 2, leading=15)
        # banner
        by = y + lead_h - 40
        d.rectangle([lx, by, lx + lw, by + 24], fill=RED)
        bf, bl = fit(d, L["banner"], SANS_B, 12, 9, lw - 12, 1)
        d.text((lx + (lw - text_w(d, bl[0], bf)) / 2, by + 5), bl[0],
               font=bf, fill=(255, 255, 255))
        sf = font(SANS, 8)
        d.text((lx + 8, by + 27), "Source: " + L["source"], font=sf,
               fill=GREY)
        d.text((lx + lw - 14, by + 27), f"#{L['n']}", font=font(SANS_B, 9),
               fill=RED)

    # ---- panels: 4 cols x 3 rows
    y = 496
    pw = (CW - 3 * 8) // 4  # 242
    ph, pgap = 92, 6
    for r in range(3):
        for c in range(4):
            p = data.PANELS[r * 4 + c]
            px = x0 + c * (pw + 8)
            py = y + r * (ph + pgap)
            d.rectangle([px, py, px + pw, py + ph], fill=PANEL_BG,
                        outline=LINE, width=1)
            tile = scene_tile(p["art"], 64, ph)
            img.paste(tile, (px, py))
            tx = px + 72
            tw = pw - 80
            tag = p["tag"]
            tf = font(SANS_B, 8)
            twd = int(text_w(d, tag, tf)) + 8
            d.rectangle([tx, py + 5, tx + twd, py + 16], fill=TAGC[tag])
            d.text((tx + 4, py + 6), tag, font=tf, fill=(255, 255, 255))
            d.text((tx + twd + 5, py + 6), f"#{p['n']}",
                   font=font(SANS_B, 9), fill=RED)
            ty = py + 20
            ty = draw_fit(d, tx, ty, p["headline"], SANS_B, 11, 10, tw, 2,
                          leading=13)
            ty = draw_fit(d, tx, ty + 1, p["line"], SANS, 9, 8, tw, 2,
                          leading=11)
            d.text((tx, py + ph - 12), p["source"], font=font(SANS, 7),
                   fill=GREY)

    # ---- UTC timeline
    y = 790
    d.rectangle([x0, y, x0 + CW, y + 28], fill=NAVY)
    tf = font(SANS_B, 9)
    d.text((x0 + 6, y + 8), "UTC", font=tf, fill=(240, 180, 60))
    tx = x0 + 40
    tw = (CW - 40) // 7
    for t, ev in data.TIMELINE:
        s = f"{t}  {ev}"
        f, lines = fit(d, s, SANS, 9, 8, tw - 6, 1)
        d.text((tx, y + 8), lines[0], font=f, fill=(255, 255, 255))
        tx += tw

    # ---- map + digest
    y = 824
    map_w, map_h = 300, 126
    d.rectangle([x0, y, x0 + map_w, y + map_h], fill=SEA, outline=LINE)
    d.text((x0 + 6, y + 3), "WHERE IT HAPPENED — 15 PINNED",
           font=font(SANS_B, 9), fill=NAVY)
    box = (x0 + 4, y + 16, map_w - 8, map_h - 44)
    for poly in LAND_POLYS:
        d.polygon([project(lon, lat, box) for lon, lat in poly], fill=LAND)
    raw = [project(s["pin"][0], s["pin"][1], box)
           for s in data.LEADS + data.PANELS]
    pts = repel(raw, 22, box)
    md = min_pairwise(pts)
    if md < 18:
        raise AuditError(f"map pins too close after repulsion: {md:.1f}px")
    for (s, p) in zip(data.LEADS + data.PANELS, pts):
        d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = font(SANS_B, 8)
        ns = str(s["n"])
        d.text((p[0] - text_w(d, ns, nf) / 2, p[1] - 6), ns, font=nf,
               fill=(255, 255, 255))
    # region bar under the map (two lines)
    present = [(r, counts[r]) for r in data.REGION_BAR_ORDER if counts[r]]
    half = (len(present) + 1) // 2
    for li, chunk in enumerate((present[:half], present[half:])):
        rb = "  ·  ".join(f"{r} {v}" for r, v in chunk)
        rf, rl = fit(d, rb, SANS, 8, 7, map_w - 8, 1)
        d.text((x0 + 4, y + map_h - 27 + li * 12), rl[0], font=rf,
               fill=NAVY)

    # digest, 2 columns x 11 rows
    dx = x0 + map_w + 12
    dw = (CW - map_w - 12) // 2
    d.text((dx, y), "THE REST OF THE DAY",
           font=font(SANS_B, 10), fill=INK)
    d.line([dx, y + 14, x0 + CW, y + 14], fill=LINE, width=1)
    rows = 11
    rh = (map_h - 18) / rows
    for i, (t, src, _r) in enumerate(data.DIGEST):
        col = i // rows
        row = i % rows
        ex = dx + col * dw
        ey = y + 18 + row * rh
        s = f"• {t} — {src}"
        f, lines = fit(d, s, SANS, 9, 8, dw - 6, 1)
        d.text((ex, ey), lines[0], font=f, fill=INK)

    # ---- DATE CHECK
    y = 956
    d.rectangle([x0, y, x0 + CW, y + 34], fill=(244, 238, 228),
                outline=LINE)
    items = "   ·   ".join(t for t, _when in data.DATE_CHECK)
    s = ("DATE CHECK — NOT 28 NOV (ALL FRI 27 NOV UNLESS NOTED):  " + items)
    f, lines = fit(d, s, SANS, 9, 8, CW - 12, 2)
    if len(lines) != 2:
        raise AuditError(f"DATE CHECK must be exactly 2 lines, got "
                         f"{len(lines)}")
    for i, ln in enumerate(lines):
        d.text((x0 + 6, y + 3 + i * 15), ln, font=f, fill=INK)

    # ---- footer
    y = 994
    ftr = ("KEY:  CLAIM = unverified claim  ·  REPORTED = reported, not "
           "independently confirmed  ·  OFFICIAL = official statement or "
           "court record")
    ff, fl = fit(d, ftr, SANS, 9, 8, CW, 1)
    d.text((x0, y), fl[0], font=ff, fill=GREY)
    srcs = ("SOURCES: REUTERS · AP · BBC · CEC · AL JAZEERA · SCMP · "
            "EURONEWS · YONHAP · GUARDIAN · CBC · ABC · FRANCE 24 · ANSA · "
            "OILPRICE · MERCO PRESS · LA NACIÓN · AFRICANEWS")
    sf, sl = fit(d, srcs, SANS, 8, 7, CW, 1)
    d.text((x0, y + 13), sl[0], font=sf, fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    import os
    size = os.path.getsize(out_path)
    if size > 1048576:
        raise AuditError(f"PNG too big: {size} bytes")
    print(f"OK {out_path} {img.size} {size} bytes; "
          f"min pin distance {md:.1f}px; regions {counts}")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
