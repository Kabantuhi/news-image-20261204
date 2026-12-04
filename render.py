"""Render the 4 December 2026 world-news front page (1024x1024, deterministic).

Fresh build for news-image-20261204. No network, no random, no timestamps
in the image: the same input data always produces identical PNG bytes.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))

PAPER = (246, 241, 231)
INK = (25, 25, 25)
NAVY = (20, 36, 61)
NAVY2 = (28, 52, 88)
RED = (179, 35, 27)
GOLD = (201, 162, 39)
TEAL = (15, 95, 92)
GREY = (110, 108, 100)
LINE = (200, 192, 175)

REGION_COLORS = {
    "Ukraine": (179, 35, 27), "Middle East": (146, 74, 10),
    "East Asia": (150, 30, 80), "Southeast Asia": (15, 95, 92),
    "South Asia": (90, 60, 160), "North America": (20, 36, 61),
    "Europe": (40, 90, 140), "Africa": (120, 90, 20),
    "Climate": (20, 120, 90), "Technology": (90, 40, 120),
    "Sport": (30, 120, 60), "US Politics": (179, 35, 27),
    "Latin America": (180, 110, 20), "Culture": (140, 60, 90),
}


def font(name, size):
    paths = {
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "sansb": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    }
    return ImageFont.truetype(paths[name], size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(draw, text, fnt, max_w, suffix="…"):
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + suffix, font=fnt) > max_w:
        text = text[:-1]
    return text + suffix


def load_data():
    with open(os.path.join(BASE, "news.json"), encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    """Large lead scene: Kyiv mall at dusk, flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 66))
    # dusk sky bands
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(58, 52, 84))
    d.rectangle([x, y + h * 0.45, x + w, y + h * 0.62], fill=(140, 70, 60))
    # distant skyline
    for i, (bx, bw, bh) in enumerate([(0, 60, 46), (70, 44, 62), (124, 70, 38),
                                      (210, 52, 58), (272, 60, 42), (344, 48, 66),
                                      (404, 74, 40), (488, 56, 54), (552, 48, 44)]):
        d.rectangle([x + bx, y + h * 0.62 - bh, x + bx + bw, y + h * 0.62],
                    fill=(30, 34, 52))
    # ground
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(24, 24, 28))
    # mall building (centre-left)
    mx, my, mw, mh = x + w * 0.30, y + h * 0.34, w * 0.44, h * 0.30
    d.rectangle([mx, my, mx + mw, my + mh], fill=(74, 70, 66))
    d.rectangle([mx, my, mx + mw, my + 8], fill=(52, 48, 46))
    for r in range(3):
        for c in range(8):
            wx = mx + 10 + c * (mw - 20) / 8
            wy = my + 14 + r * (mh - 22) / 3
            lit = (r + c) % 3 != 0
            d.rectangle([wx, wy, wx + (mw - 20) / 8 - 6, wy + 10],
                        fill=(240, 190, 90) if lit else (40, 40, 44))
    # flames from the roof
    for fx, fh in [(0.34, 34), (0.42, 48), (0.50, 40), (0.58, 30), (0.66, 22)]:
        px = x + w * fx
        d.polygon([(px - 12, my), (px, my - fh), (px + 12, my)],
                  fill=(230, 120, 30))
        d.polygon([(px - 6, my), (px, my - fh * 0.55), (px + 6, my)],
                  fill=(250, 200, 60))
    # smoke curls
    for sx, sy, sr in [(0.40, 0.16, 16), (0.48, 0.10, 20), (0.56, 0.14, 14),
                       (0.64, 0.08, 17)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr,
                   y + h * sy + sr], fill=(120, 118, 112))
    # street + ambulance lights
    d.rectangle([x, y + h * 0.80, x + w, y + h * 0.84], fill=(90, 88, 84))
    d.rectangle([x + w * 0.72, y + h * 0.72, x + w * 0.84, y + h * 0.80],
                fill=(220, 220, 215))
    d.rectangle([x + w * 0.72, y + h * 0.72, x + w * 0.78, y + h * 0.80],
                fill=(200, 40, 30))
    d.ellipse([x + w * 0.86, y + h * 0.735, x + w * 0.88, y + h * 0.755],
              fill=(250, 200, 60))
    d.ellipse([x + w * 0.90, y + h * 0.735, x + w * 0.92, y + h * 0.755],
              fill=(60, 120, 220))
    # caption strip
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(0, 0, 0))
    d.text((x + 8, y + h - 19), "KYIV — OBOLON MALL, THURSDAY",
           font=font("sansb", 11), fill=(255, 255, 255))


def scene_hormuz(d, x, y, w, h):
    """Tanker on a strait, spiky mine below, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 205))
    d.ellipse([x + w - 34, y + 6, x + w - 8, y + 32], fill=(250, 200, 90))
    # sea
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 90, 130))
    for wy in (0.60, 0.72, 0.84):
        for wx in range(0, w, 26):
            d.arc([x + wx, y + h * wy, x + wx + 24, y + h * wy + 12],
                  180, 360, fill=(200, 225, 235), width=2)
    # tanker
    d.rectangle([x + 14, y + h * 0.34, x + w - 60, y + h * 0.56],
                fill=(120, 40, 35))
    d.rectangle([x + 14, y + h * 0.34, x + w - 60, y + h * 0.40],
                fill=(200, 60, 45))
    d.rectangle([x + w - 78, y + h * 0.22, x + w - 62, y + h * 0.34],
                fill=(240, 240, 235))
    for cx in range(4):
        d.rectangle([x + 22 + cx * 34, y + h * 0.24, x + 48 + cx * 34,
                     y + h * 0.34], fill=(240, 200, 60) if cx % 2 else (60, 120, 90))
    # mine
    mx, my, mr = x + w * 0.82, y + h * 0.78, 12
    for ang in range(0, 360, 45):
        import math
        dx = math.cos(math.radians(ang)) * (mr + 7)
        dy = math.sin(math.radians(ang)) * (mr + 7)
        d.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=3)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(30, 30, 30))


def scene_riyadh(d, x, y, w, h):
    """Skyline tower, intercept burst, falling debris."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 58))
    for bx, bw, bh in [(0, 34, 60), (40, 26, 78), (72, 30, 52),
                        (108, 24, 66), (138, 34, 44), (178, 26, 58)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(52, 58, 84))
        for wy in range(6, bh - 6, 12):
            d.rectangle([x + bx + 5, y + h - bh + wy, x + bx + 10,
                         y + h - bh + wy + 5], fill=(240, 200, 100))
    # missile trail (diagonal)
    d.line([x + 20, y + h * 0.85, x + w * 0.62, y + h * 0.18],
           fill=(255, 255, 255), width=3)
    d.line([x + 20, y + h * 0.85, x + w * 0.62, y + h * 0.18],
           fill=(255, 180, 60), width=1)
    # intercept burst
    bx, by = x + w * 0.62, y + h * 0.18
    for dx, dy in [(-16, 0), (16, 0), (0, -14), (0, 14), (-11, -11), (11, -11),
                   (-11, 11), (11, 11)]:
        d.line([bx, by, bx + dx, by + dy], fill=(255, 210, 80), width=3)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 240, 160))
    # debris dots
    for px, py in [(0.70, 0.45), (0.76, 0.58), (0.66, 0.62), (0.82, 0.40)]:
        d.ellipse([x + w * px - 2, y + h * py - 2, x + w * px + 2,
                   y + h * py + 2], fill=(255, 120, 40))


def scene_kim(d, x, y, w, h):
    """Green train crossing mountains, red flag."""
    d.rectangle([x, y, x + w, y + h], fill=(190, 215, 225))
    # mountains
    d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.25), (x + w * 0.5, y + h)],
              fill=(90, 120, 110))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.7, y + h * 0.15),
               (x + w, y + h)], fill=(70, 100, 95))
    d.polygon([(x + w * 0.20, y + h * 0.32), (x + w * 0.25, y + h * 0.25),
               (x + w * 0.30, y + h * 0.32)], fill=(255, 255, 255))
    # ground + tracks
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(120, 110, 95))
    d.line([x, y + h * 0.86, x + w, y + h * 0.86], fill=(60, 60, 60), width=3)
    for tx in range(0, w, 18):
        d.line([x + tx, y + h * 0.82, x + tx, y + h * 0.90],
               fill=(60, 60, 60), width=2)
    # train
    ty = y + h * 0.46
    d.rectangle([x + 18, ty, x + w - 18, ty + h * 0.26], fill=(30, 110, 60))
    d.rectangle([x + 18, ty, x + w - 18, ty + 6], fill=(220, 220, 210))
    for cx in range(6):
        d.rectangle([x + 26 + cx * 32, ty + 12, x + 48 + cx * 32, ty + 26],
                    fill=(220, 240, 250))
    d.ellipse([x + 34, ty + h * 0.26 - 6, x + 44, ty + h * 0.26 + 4],
              fill=(20, 20, 20))
    d.ellipse([x + w - 46, ty + h * 0.26 - 6, x + w - 36, ty + h * 0.26 + 4],
              fill=(20, 20, 20))
    # flag on the lead car
    d.line([x + w - 30, ty - 18, x + w - 30, ty], fill=(60, 60, 60), width=2)
    d.polygon([(x + w - 30, ty - 18), (x + w - 12, ty - 13),
               (x + w - 30, ty - 8)], fill=(200, 30, 30))


def scene_elnino(d, x, y, w, h):
    """Warming globe with heat waves and a thermometer."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 42, 74))
    cx, cy, r = x + w * 0.42, y + h * 0.52, h * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 110, 170))
    d.ellipse([cx - r * 0.55, cy - r * 0.35, cx - r * 0.05, cy + r * 0.10],
              fill=(60, 160, 90))
    d.ellipse([cx + r * 0.10, cy + r * 0.15, cx + r * 0.55, cy + r * 0.55],
              fill=(60, 160, 90))
    d.ellipse([cx - r * 0.20, cy - r * 0.75, cx + r * 0.30, cy - r * 0.45],
              fill=(230, 120, 60))
    # heat waves rising
    for wx in (0.72, 0.80, 0.88):
        px = x + w * wx
        pts = []
        for i in range(9):
            pts.append((px + (6 if i % 2 else -6), y + h * 0.15 + i * h * 0.09))
        d.line(pts, fill=(255, 120, 40), width=3)
    # thermometer
    tx = x + w * 0.08
    d.rectangle([tx, y + h * 0.18, tx + 10, y + h * 0.72], fill=(240, 240, 235))
    d.ellipse([tx - 6, y + h * 0.68, tx + 16, y + h * 0.90], fill=(220, 40, 30))
    d.rectangle([tx + 3, y + h * 0.30, tx + 7, y + h * 0.74], fill=(220, 40, 30))
    d.text((tx + 20, y + h * 0.20), "+3.7°C", font=font("sansb", 13),
           fill=(255, 120, 60))
    d.text((tx + 20, y + h * 0.42), "RECORD", font=font("sansb", 11),
           fill=(255, 255, 255))


def scene_sara(d, x, y, w, h):
    """Courtroom: bench, gavel, scales of justice."""
    d.rectangle([x, y, x + w, y + h], fill=(96, 74, 52))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(70, 52, 36))
    # bench
    d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.90, y + h * 0.58],
                fill=(60, 42, 28))
    d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.90, y + h * 0.46],
                fill=(120, 88, 58))
    # scales
    cx = x + w * 0.30
    d.line([cx, y + h * 0.10, cx, y + h * 0.38], fill=(220, 190, 90), width=3)
    d.line([cx - 22, y + h * 0.14, cx + 22, y + h * 0.14],
           fill=(220, 190, 90), width=3)
    for sx in (-22, 22):
        d.line([cx + sx, y + h * 0.14, cx + sx, y + h * 0.28],
               fill=(220, 190, 90), width=2)
        d.polygon([(cx + sx - 9, y + h * 0.28), (cx + sx + 9, y + h * 0.28),
                   (cx + sx, y + h * 0.36)], fill=(220, 190, 90))
    # gavel
    gx, gy = x + w * 0.68, y + h * 0.22
    d.rectangle([gx, gy, gx + 34, gy + 12], fill=(50, 34, 20))
    d.line([gx + 17, gy + 12, gx + 17, gy + 34], fill=(50, 34, 20), width=4)
    d.ellipse([gx - 2, gy + 34, gx + 36, gy + 40], fill=(200, 170, 110))
    # witness figure (simple)
    d.ellipse([x + w * 0.52, y + h * 0.30, x + w * 0.60, y + h * 0.42],
              fill=(240, 210, 180))
    d.polygon([(x + w * 0.48, y + h * 0.58), (x + w * 0.64, y + h * 0.58),
               (x + w * 0.56, y + h * 0.42)], fill=(40, 60, 100))


def scene_nvidia(d, x, y, w, h):
    """Chip with pins and a magnifier — smuggled chips."""
    d.rectangle([x, y, x + w, y + h], fill=(22, 26, 40))
    cx, cy, s = x + w * 0.42, y + h * 0.50, h * 0.30
    # pins
    for i in range(5):
        off = -s + i * (2 * s / 4)
        d.line([cx + off, cy - s - 8, cx + off, cy - s], fill=(200, 200, 200),
               width=2)
        d.line([cx + off, cy + s, cx + off, cy + s + 8], fill=(200, 200, 200),
               width=2)
        d.line([cx - s - 8, cy + off, cx - s, cy + off], fill=(200, 200, 200),
               width=2)
        d.line([cx + s, cy + off, cx + s + 8, cy + off], fill=(200, 200, 200),
               width=2)
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(30, 120, 70))
    d.rectangle([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55],
                fill=(16, 60, 40))
    d.text((cx - 8, cy - 10), "AI", font=font("sansb", 16), fill=(140, 230, 120))
    # magnifier
    mx, my = x + w * 0.82, y + h * 0.30
    d.ellipse([mx - 16, my - 16, mx + 16, my + 16], outline=(255, 210, 80),
              width=4)
    d.line([mx + 11, my + 11, mx + 26, my + 26], fill=(255, 210, 80), width=4)
    d.text((x + w * 0.68, y + h * 0.72), "SMUGGLED?", font=font("sansb", 11),
           fill=(255, 210, 80))


def scene_gaza(d, x, y, w, h):
    """Tents in the rain."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 125, 130))
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(80, 88, 96))
    # rain
    for rx in range(8, w, 22):
        d.line([x + rx, y + 6, x + rx - 5, y + 22], fill=(200, 210, 220),
               width=2)
        d.line([x + rx, y + h * 0.34, x + rx - 5, y + h * 0.34 + 16],
               fill=(200, 210, 220), width=2)
    # ground
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(110, 95, 75))
    # tents
    for tx, tw, col in [(0.06, 0.26, (210, 200, 170)),
                        (0.36, 0.30, (190, 180, 150)),
                        (0.68, 0.26, (210, 200, 170))]:
        bx = x + w * tx
        d.polygon([(bx, y + h * 0.72), (bx + w * tw / 2, y + h * 0.40),
                   (bx + w * tw, y + h * 0.72)], fill=col)
        d.polygon([(bx + w * tw / 2 - 8, y + h * 0.72),
                   (bx + w * tw / 2, y + h * 0.58),
                   (bx + w * tw / 2 + 8, y + h * 0.72)], fill=(60, 50, 40))
    # puddle
    d.ellipse([x + w * 0.30, y + h * 0.82, x + w * 0.62, y + h * 0.90],
              fill=(90, 120, 150))


def scene_tree(d, x, y, w, h):
    """Rockefeller Christmas tree at night."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 56))
    # buildings
    for bx, bw, bh in [(0, 30, 44), (36, 24, 58), (196, 28, 48)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h],
                    fill=(40, 46, 70))
        for wy in range(6, bh - 6, 12):
            d.rectangle([x + bx + 5, y + h - bh + wy, x + bx + 10,
                         y + h - bh + wy + 5], fill=(240, 200, 100))
    cx = x + w * 0.50
    # tree tiers
    for i, (tw, ty, th) in enumerate([(0.62, 0.34, 0.20), (0.48, 0.22, 0.18),
                                      (0.34, 0.12, 0.16)]):
        d.polygon([(cx - w * tw / 2, y + h * ty + h * th),
                   (cx, y + h * ty),
                   (cx + w * tw / 2, y + h * ty + h * th)],
                  fill=(20 + i * 12, 110 + i * 10, 50))
    d.rectangle([cx - 6, y + h * 0.54, cx + 6, y + h * 0.66], fill=(90, 60, 30))
    # star
    sx, sy = cx, y + h * 0.08
    d.polygon([(sx, sy - 8), (sx + 3, sy - 2), (sx + 9, sy), (sx + 3, sy + 2),
               (sx + 5, sy + 8), (sx, sy + 4), (sx - 5, sy + 8),
               (sx - 3, sy + 2), (sx - 9, sy), (sx - 3, sy - 2)],
              fill=(255, 220, 80))
    # lights
    for lx, ly, col in [(0.42, 0.40, (255, 80, 80)), (0.58, 0.36, (255, 220, 80)),
                        (0.46, 0.28, (120, 200, 255)),
                        (0.54, 0.24, (255, 80, 80)),
                        (0.50, 0.46, (255, 220, 80))]:
        d.ellipse([x + w * lx - 2, y + h * ly - 2, x + w * lx + 2,
                   y + h * ly + 2], fill=col)


# ------------------------------------------------------- spot illustrations
def spot_parliament(d, x, y, s):
    d.rectangle([x, y + s * 0.55, x + s, y + s], fill=(90, 60, 160))
    d.ellipse([x + s * 0.28, y + s * 0.10, x + s * 0.72, y + s * 0.58],
              fill=(120, 85, 190))
    d.rectangle([x + s * 0.46, y, x + s * 0.54, y + s * 0.16], fill=(120, 85, 190))
    for cx in range(3):
        d.rectangle([x + s * 0.18 + cx * s * 0.28, y + s * 0.68,
                     x + s * 0.26 + cx * s * 0.28, y + s * 0.90],
                    fill=(246, 241, 231))


def spot_nobel(d, x, y, s):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=(201, 162, 39))
    d.ellipse([x + 6, y + 6, x + s - 6, y + s - 6], outline=(140, 105, 20),
              width=2)
    d.text((x + s * 0.32, y + s * 0.24), "N", font=font("serif", 16),
           fill=(90, 65, 10))


def spot_quake(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(40, 90, 140))
    pts = [(x + 2, y + s * 0.55), (x + s * 0.25, y + s * 0.55),
           (x + s * 0.35, y + s * 0.20), (x + s * 0.45, y + s * 0.85),
           (x + s * 0.55, y + s * 0.40), (x + s * 0.65, y + s * 0.70),
           (x + s * 0.75, y + s * 0.55), (x + s - 2, y + s * 0.55)]
    d.line(pts, fill=(255, 255, 255), width=2)


def spot_football(d, x, y, s):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=(255, 255, 255),
              outline=(25, 25, 25), width=2)
    d.polygon([(x + s * 0.42, y + s * 0.34), (x + s * 0.58, y + s * 0.34),
               (x + s * 0.62, y + s * 0.52), (x + s * 0.50, y + s * 0.62),
               (x + s * 0.38, y + s * 0.52)], fill=(25, 25, 25))


SCENES = {"kyiv": scene_kyiv, "hormuz": scene_hormuz, "riyadh": scene_riyadh,
          "kim": scene_kim, "elnino": scene_elnino, "sara": scene_sara,
          "nvidia": scene_nvidia, "gaza": scene_gaza, "tree": scene_tree}
SPOTS = {"parliament": spot_parliament, "nobel": spot_nobel,
         "quake": spot_quake, "football": spot_football}


def scene_card(d, story, x, y, w, img_h, cap_h=20, line_h=16):
    """One scene card: picture + headline caption + one-line summary."""
    SCENES[story["scene"]](d, x, y, w, img_h)
    d.rectangle([x, y + img_h, x + w, y + img_h + cap_h], fill=NAVY)
    d.text((x + 6, y + img_h + 4),
           trunc(d, story["headline"], font("sansb", 11), w - 12),
           font=font("sansb", 11), fill=(255, 255, 255))
    d.text((x + 2, y + img_h + cap_h + 2),
           trunc(d, story["line"], font("sans", 10), w - 4),
           font=font("sans", 10), fill=INK)


# ------------------------------------------------------------------- layout
def build():
    data = load_data()
    stories = data["stories"]
    by_id = {s["id"]: s for s in stories}
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead (0–84)
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.rectangle([0, 84, W, 87], fill=GOLD)
    d.text((16, 8), "T H E   W O R L D   I N   O N E   P I C T U R E",
           font=font("sansb", 13), fill=GOLD)
    d.text((16, 30), "FRIDAY, 4 DECEMBER 2026", font=font("serif", 34),
           fill=(255, 255, 255))
    right = "33 STORIES  ·  14 REGIONS  ·  13 SCENES"
    d.text((W - 16 - d.textlength(right, font=font("sansb", 14)), 14), right,
           font=font("sansb", 14), fill=GOLD)
    d.text((W - 16 - d.textlength("FRONT PAGE — WORLD NEWS",
                                  font=font("sans", 11)), 40),
           "FRONT PAGE — WORLD NEWS", font=font("sans", 11),
           fill=(200, 205, 215))

    # ---- ticker (87–107)
    d.rectangle([0, 87, W, 107], fill=RED)
    d.text((16, 90),
           "KYIV MOURNS  •  HORMUZ ON EDGE  •  RIYADH INTERCEPTS  •  "
           "KIM HEADS HOME  •  SARA TAKES THE STAND",
           font=font("sansb", 13), fill=(255, 255, 255))

    # ---- lead (107–307)
    lead = by_id[1]
    lx, ly, lw, lh = 16, 115, 600, 192
    scene_kyiv(d, lx, ly, lw, lh)
    rx = 632
    d.text((rx, 118), "LEAD — UKRAINE", font=font("sansb", 12), fill=RED)
    d.line([rx, 136, 1008, 136], fill=LINE, width=1)
    for i, ln in enumerate(wrap(d, lead["headline"], font("serif", 25), 376)):
        d.text((rx, 144 + i * 30), ln, font=font("serif", 25), fill=INK)
    body = ("A Russian missile struck the Obolon shopping centre on "
            "Thursday, killing four and wounding twelve. Five died "
            "across Kyiv in a day — 33 civilians in three days. "
            "Germany is sending more IRIS-T missiles.")
    for i, ln in enumerate(wrap(d, body, font("sans", 13), 376)):
        d.text((rx, 212 + i * 16), ln, font=font("sans", 13), fill=(60, 58, 52))
    # stat chips (two-line: number over label)
    chips = [("4", "DEAD"), ("12", "HURT"), ("33", "IN 3 DAYS"),
             ("IRIS-T", "COMING")]
    cx = rx
    for num, lab in chips:
        cw = 89
        d.rounded_rectangle([cx, 282, cx + cw, 310], radius=4, fill=NAVY)
        d.text((cx + 8, 284), num, font=font("sansb", 12),
               fill=(255, 255, 255))
        d.text((cx + 8, 298), lab, font=font("sansb", 8), fill=GOLD)
        cx += cw + 6

    # ---- scene row 1 (315–435): stories 2, 3, 4, 9
    row1 = [by_id[i] for i in (2, 3, 4, 9)]
    cw = 240
    for i, st in enumerate(row1):
        scene_card(d, st, 16 + i * (cw + 10), 315, cw, 78)

    # ---- story grid (443–823): 12 rows x 2 cols = 24 stories
    grid_ids = [7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
                23, 24, 25, 26, 28, 29, 30, 31, 32, 33]
    gy0, row_h, col_w = 443, 31, 490
    d.text((16, gy0 - 2), "THE REST OF THE DAY",
           font=font("sansb", 11), fill=GREY)
    d.line([150, gy0 + 8, 1008, gy0 + 8], fill=LINE, width=1)
    for idx, sid in enumerate(grid_ids):
        st = by_id[sid]
        row, col = divmod(idx, 2)
        x0 = 16 + col * (col_w + 12)
        y0 = gy0 + 14 + row * row_h
        tx = x0
        if st.get("spot"):
            SPOTS[st["spot"]](d, x0, y0 + 2, 26)
            tx = x0 + 32
        tag = st["region"].upper()
        colr = REGION_COLORS.get(st["region"], INK)
        d.text((tx, y0), tag, font=font("sansb", 10), fill=colr)
        head_w = col_w - (tx - x0) - d.textlength(tag + "  ", font=font("sansb", 10))
        d.text((tx + d.textlength(tag + "  ", font=font("sansb", 10)), y0),
               trunc(d, st["headline"], font("sansb", 12), head_w),
               font=font("sansb", 12), fill=INK)
        d.text((tx, y0 + 14),
               trunc(d, st["line"], font("sans", 11),
                     col_w - (tx - x0)), font=font("sans", 11),
               fill=(70, 68, 62))

    # ---- scene row 2 (831–931): stories 5, 6, 8, 27
    row2 = [by_id[i] for i in (5, 6, 8, 27)]
    for i, st in enumerate(row2):
        scene_card(d, st, 16 + i * (cw + 10), 831, cw, 62)

    # ---- timeline (937–996): "THE DAY IN ORDER"
    d.text((16, 937), "THE DAY IN ORDER", font=font("sansb", 11), fill=GREY)
    d.line([150, 947, 1008, 947], fill=LINE, width=1)
    tl = data["timeline"]
    slot = (W - 32) / len(tl)
    d.line([16 + slot / 2, 966, W - 16 - slot / 2, 966], fill=NAVY, width=2)
    for i, ev in enumerate(tl):
        cx = 16 + slot * i + slot / 2
        d.ellipse([cx - 5, 961, cx + 5, 971], fill=RED)
        t = ev["time"]
        d.text((cx - d.textlength(t, font=font("sansb", 10)) / 2, 950), t,
               font=font("sansb", 10), fill=NAVY)
        for j, ln in enumerate(wrap(d, ev["text"], font("sans", 9), slot - 8)):
            d.text((cx - (slot - 8) / 2, 974 + j * 11), ln,
                   font=font("sans", 9), fill=(70, 68, 62))

    # ---- footer (1000–1024): why it matters + sources
    d.rectangle([0, 1000, W, 1024], fill=NAVY)
    d.text((16, 1002), "WHY IT MATTERS:  " + data["why_it_matters"],
           font=font("sansb", 11), fill=(255, 255, 255))
    d.text((16, 1015), "Sources: " + data["sources"],
           font=font("sans", 8), fill=(170, 175, 185))
    return img


if __name__ == "__main__":
    build()
