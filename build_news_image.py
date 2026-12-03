"""Build news-image-20261203 — 'Sum up 3 December world news in one image'.
Standard: 29-35 stories, 2 columns, map >=35% width, date-check panel,
color chips, 300px test mandatory. Output: news-image-20261203.png
"""
import math
from PIL import Image, ImageDraw, ImageFont
from worldmap import draw_map, lonlat_to_xy

OUT = "/home/hatch/workspace/makefun/news-image-20261203/news-image-20261203.png"
FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_BLACK = FONT_DIR + "NotoSans-Black.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"

# ---- categories (color chips) ----
CATS = {
    "Politics":      ((29, 78, 216),  "Politics"),
    "War":           ((185, 28, 28),  "War & Security"),
    "Tech":          ((109, 40, 217), "Tech & AI"),
    "Business":      ((4, 120, 87),   "Business"),
    "Culture":       ((180, 83, 9),   "Culture"),
    "Disaster":      ((15, 118, 110), "Disaster"),
}

# ---- stories: n, headline (<=46 chars), category, date, lon, lat ----
STORIES = [
 (1,  "Tributes pour in for Buffett, 96", "Business", "1 Dec", -96.0, 41.0),
 (2,  "Caine, 93, mourned by film world", "Culture", "1 Dec", -0.1, 51.5),
 (3,  "Kim heads home as China visit ends", "Politics", "3 Dec", 116.4, 39.9),
 (4,  "Putin, US envoys hold 5-hour Ukraine talks", "War", "3 Dec", 37.6, 55.8),
 (5,  "Russian strikes kill 25; Kyiv embassy hit", "War", "3 Dec", 30.5, 50.5),
 (6,  "Rubio warns of 'unimaginable' spillover", "War", "3 Dec", -77.0, 38.9),
 (7,  "NATO allies split on shooting down missiles", "War", "3 Dec", 4.35, 50.85),
 (8,  "Germany plans €6.7bn space defence package", "War", "3 Dec", 13.4, 52.5),
 (9,  "Estonia shuts Russia border indefinitely", "War", "3 Dec", 24.75, 59.44),
 (10, "Israel razes 6 settler outposts in West Bank", "War", "3 Dec", 35.2, 32.0),
 (11, "UN: grounds to believe war crimes in Lebanon", "War", "3 Dec", 35.5, 33.9),
 (12, "Trump clears Syria for US military aid", "Politics", "3 Dec", 36.3, 33.5),
 (13, "Hezbollah protests in Beirut, 2nd night", "Politics", "3 Dec", 35.5, 33.9),
 (14, "Trump: strike nations smuggling drugs to US", "Politics", "2 Dec", -77.0, 38.9),
 (15, "US war-powers vote looms over Venezuela", "Politics", "3 Dec", -66.9, 10.5),
 (16, "Senate passes Epstein files bill unanimously", "Politics", "3 Dec", -77.0, 38.9),
 (17, "Judge OKs $35m Epstein estate settlement", "Politics", "3 Dec", -74.0, 40.7),
 (18, "Schumer survives challenge, re-elected 38–12", "Politics", "2 Dec", -77.0, 38.9),
 (19, "US funding expires 11 Dec; shutdown talks", "Politics", "3 Dec", -77.0, 38.9),
 (20, "Pentagon: China tested a space weapon", "Tech", "2 Dec", 116.4, 39.9),
 (21, "Nvidia chips reached China; Huang grilled", "Tech", "3 Dec", -77.0, 38.9),
 (22, "Lutnick to testify after subpoena threat", "Tech", "3 Dec", -77.0, 38.9),
 (23, "Dutch PM: ASML curbs 'extremely unwise'", "Tech", "3 Dec", 4.3, 52.1),
 (24, "India passes Delimitation Bill; 850 seats", "Politics", "3 Dec", 77.2, 28.6),
 (25, "India's GDP grows 7.9% in Q2", "Business", "3 Dec", 77.2, 28.6),
 (26, "Brent tops $96 on Hormuz shipping fears", "Business", "3 Dec", 56.5, 26.5),
 (27, "Yen breaks 160/$ — weakest since July", "Business", "2 Dec", 139.7, 35.7),
 (28, "224+ dead in Mauritania boat disaster", "Disaster", "3 Dec", -17.0, 19.0),
 (29, "Storm floods 20,000 Gaza tents", "Disaster", "2 Dec", 34.5, 31.5),
 (30, "Europa Clipper flies by Earth tonight", "Tech", "3 Dec", 0.0, 0.0),
 (31, "PNG rejects Bougainville independence bid", "Politics", "3 Dec", 147.15, -9.5),
 (32, "Peru candidate survives shooting in car", "Politics", "3 Dec", -77.0, -12.0),
 (33, "S. Korea upholds Kim Keon Hee 5-year term", "Politics", "3 Dec", 126.97, 37.55),
 (34, "Oxford names 'slopaganda' Word of the Year", "Culture", "3 Dec", -1.25, 51.75),
]

W, H = 1600, 2250
NAVY = (15, 23, 42)
BG = (248, 250, 252)
MAP_BG = (232, 238, 244)
LAND = (148, 163, 184)
INK = (15, 23, 42)
MUTED = (100, 116, 139)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def font(path, size):
    return ImageFont.truetype(path, size)

# ---------- header ----------
d.rectangle([0, 0, W, 168], fill=NAVY)
d.text((56, 26), "THE WORLD IN ONE IMAGE", font=font(F_BLACK, 64), fill=(255, 255, 255))
d.text((56, 104), "THURSDAY  ·  3 DECEMBER 2026", font=font(F_BOLD, 28), fill=(148, 163, 184))
# big story count, right side
d.text((1330, 18), "34", font=font(F_BLACK, 96), fill=(56, 189, 248))
d.text((1330, 118), "STORIES", font=font(F_BOLD, 26), fill=(148, 163, 184))

# ---------- map panel ----------
d.rectangle([0, 168, W, 800], fill=MAP_BG)
d.text((56, 182), "WHERE IT HAPPENED", font=font(F_BLACK, 24), fill=(71, 85, 105))
d.text((56, 212), "Numbers on the map = story numbers below", font=font(F_REG, 22), fill=MUTED)
map_x0, map_y0, map_w, map_h = 56, 246, 1488, 440
draw_map(d, map_x0, map_y0, map_w, map_h, LAND, cell_gap=1)

# markers: exact-duplicate locations go on a small circle around the anchor;
# other close pairs are pushed apart by repulsion
from collections import defaultdict
pts = []
for (n, head, cat, date, lon, lat) in STORIES:
    x, y = lonlat_to_xy(lon, lat, map_x0, map_y0, map_w, map_h)
    pts.append([x, y, n, cat, lon, lat])
groups = defaultdict(list)
for p in pts:
    groups[(p[4], p[5])].append(p)
for (lon, lat), g in groups.items():
    if len(g) > 1:
        ax, ay = g[0][0], g[0][1]
        R = 34
        for k, p in enumerate(g):
            ang = -math.pi / 2 + 2 * math.pi * k / len(g)
            p[0] = ax + R * math.cos(ang)
            p[1] = ay + R * math.sin(ang)
for _ in range(60):
    moved = False
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if (pts[i][4], pts[i][5]) == (pts[j][4], pts[j][5]):
                continue
            dx = pts[j][0] - pts[i][0]; dy = pts[j][1] - pts[i][1]
            dist = math.hypot(dx, dy)
            if dist < 34 and dist > 0.01:
                push = (34 - dist) / 2
                ux, uy = dx / dist, dy / dist
                pts[i][0] -= ux * push; pts[i][1] -= uy * push
                pts[j][0] += ux * push; pts[j][1] += uy * push
                moved = True
    if not moved:
        break
for (x, y, n, cat, lon, lat) in pts:
    # #30 Europa Clipper (0.0, 0.0) has no marker — it is a flyby, not a place
    if n == 30:
        continue
    x = max(map_x0 + 16, min(map_x0 + map_w - 16, x))
    y = max(map_y0 + 16, min(map_y0 + map_h - 16, y))
    color = CATS[cat][0]
    r = 15
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=2)
    t = str(n)
    tw = d.textlength(t, font=font(F_BOLD, 15))
    d.text((x - tw / 2, y - 10), t, font=font(F_BOLD, 15), fill=(255, 255, 255))
d.text((1080, 692), "Markers placed by location; close markers nudged apart", font=font(F_REG, 18), fill=MUTED)
# ---------- numbers strip (fix #3, optional) ----------
strip_cells = ["25 killed across Ukraine", "224 dead off Mauritania", "$96 Brent a barrel",
               "850 India house seats", "160 yen per dollar"]
cell_w = (W - 112) / 5
for i, cell in enumerate(strip_cells):
    cx0 = 56 + i * cell_w
    if i > 0:
        d.line([(cx0, 712), (cx0, 780)], fill=(203, 213, 225), width=2)
    f_cell = font(F_BOLD, 20)
    tw = d.textlength(cell, font=f_cell)
    d.text((cx0 + (cell_w - tw) / 2, 736), cell, font=f_cell, fill=INK)

# ---------- legend / color chips ----------
ly = 822
x = 56
for key, (color, label) in CATS.items():
    count = sum(1 for s in STORIES if s[2] == key)
    d.rounded_rectangle([x, ly, x + 24, ly + 24], radius=5, fill=color)
    txt = f"{label}  {count}"
    d.text((x + 32, ly - 1), txt, font=font(F_BOLD, 22), fill=INK)
    x += 32 + d.textlength(txt, font=font(F_BOLD, 22)) + 28

# ---------- stories, 2 columns ----------
def fit_font(text, max_w, start=26):
    size = start
    while size > 18:
        f = font(F_BOLD, size)
        if d.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(F_BOLD, 18)

col_x = [56, 834]
col_w = 710
row_y0, row_h = 886, 72
overflow = []
for idx, (n, head, cat, date, lon, lat) in enumerate(STORIES):
    col = 0 if idx < 17 else 1
    row = idx if idx < 17 else idx - 17
    y = row_y0 + row * row_h
    cx = col_x[col]
    color = CATS[cat][0]
    r = 17
    cy = y + 22
    d.ellipse([cx, cy - r, cx + 2 * r, cy + r], fill=color)
    t = str(n)
    tw = d.textlength(t, font=font(F_BOLD, 16))
    d.text((cx + r - tw / 2, cy - 11), t, font=font(F_BOLD, 16), fill=(255, 255, 255))
    f = fit_font(head, col_w - 48)
    if d.textlength(head, font=f) > col_w - 48:
        overflow.append((n, head))
    d.text((cx + 48, y + 8), head, font=f, fill=INK)

# ---------- date-check panel (footer) ----------
d.rectangle([0, 2100, W, H], fill=NAVY)
# drawn checkmark (the U+2713 glyph is missing from Noto Sans)
d.line([(56, 2136), (66, 2146), (84, 2124)], fill=(74, 222, 128), width=5)
d.text((94, 2122), "DATE CHECK", font=font(F_BLACK, 26), fill=(74, 222, 128))
n3 = sum(1 for s in STORIES if s[3] == "3 Dec")
n12 = len(STORIES) - n3
d.text((56, 2156),
       f"{n3} stories dated 3 Dec 2026  ·  {n12} dated 1–2 Dec — Buffett + Caine died 1 Dec (today: tributes); Kim's visit ends 3 Dec (today: heads home)",
       font=font(F_REG, 23), fill=(226, 232, 240))
d.text((56, 2190),
       "Sources: Reuters · AP · BBC · USA TODAY · Financial Times  —  news-image-20261203",
       font=font(F_REG, 23), fill=(148, 163, 184))

img.save(OUT)
print("saved", OUT)
print("stories:", len(STORIES), "| 3 Dec:",
      sum(1 for s in STORIES if s[3] == "3 Dec"), "| 1-2 Dec:",
      sum(1 for s in STORIES if s[3] != "3 Dec"))
print("categories:", {k: sum(1 for s in STORIES if s[2] == k) for k in CATS})
print("headline overflow:", overflow if overflow else "none")
# 300px test render
small = img.resize((300, int(H * 300 / W)), Image.LANCZOS)
small.save("/home/hatch/workspace/makefun/news-image-20261203/news-image-20261203_300px.png")
print("saved 300px test render")
