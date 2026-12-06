#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Flat-illustration newspaper: masthead with date check, one lead story,
three secondary stories, a world map with story dots, a UTC timeline,
ten region boxes, a sport strip and a sources footer. Rendered at 2x
and downscaled for clean edges. Deterministic: no clock, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (247, 243, 232))
d = ImageDraw.Draw(img)

INK = (26, 26, 26)
PAPER = (247, 243, 232)
RED = (176, 42, 33)
NAVY = (29, 58, 95)
GOLD = (201, 150, 46)
TEAL = (31, 111, 107)
GREY = (90, 86, 78)
LINE = (196, 188, 168)
SKY1 = (214, 231, 240)
SKY2 = (250, 226, 190)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
                outline=outline, width=max(1, int(width * S)))


def line(x0, y0, x1, y1, fill=INK, width=1):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
           width=max(1, int(width * S)))


def poly(pts, fill=None, outline=None, width=1):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill,
              outline=outline, width=max(1, int(width * S)))


def ellipse(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
              outline=outline, width=max(1, int(width * S)))


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def text_w(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, width):
    words, rows, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(trial, font) <= width or not cur:
            cur = trial
        else:
            rows.append(cur)
            cur = w
    if cur:
        rows.append(cur)
    return rows


def block(x, y, s, font, width, leading, fill=INK, max_rows=99):
    rows = wrap(s, font, width)[:max_rows]
    for i, r in enumerate(rows):
        text(x, y + i * leading, r, font, fill)
    return y + len(rows) * leading


def sky(x0, y0, x1, y1, top=SKY1, bottom=SKY2):
    steps = 24
    for i in range(steps):
        t = i / (steps - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        rect(x0, y0 + (y1 - y0) * i / steps, x1,
             y0 + (y1 - y0) * (i + 1) / steps + 1, fill=c)


def sun(x, y, r, fill=(244, 183, 64)):
    ellipse(x - r, y - r, x + r, y + r, fill=fill)


# ---------------------------------------------------------------- scenes
def scene_mine(x0, y0, x1, y1):
    """Desert mountains, mine headframe, burning gate."""
    sky(x0, y0, x1, y1, (252, 214, 160), (250, 236, 205))
    sun(x1 - 52, y0 + 34, 17)
    poly([(x0, y1 - 46), (x0 + 90, y0 + 44), (x0 + 190, y1 - 46)],
         fill=(166, 116, 78))
    poly([(x0 + 130, y1 - 46), (x0 + 250, y0 + 30), (x0 + 380, y1 - 46)],
         fill=(140, 94, 62))
    poly([(x0 + 320, y1 - 46), (x1 - 60, y0 + 52), (x1, y1 - 46)],
         fill=(182, 132, 88))
    rect(x0, y1 - 46, x1, y1, fill=(214, 172, 116))
    # headframe tower
    hx, hy = x0 + 150, y1 - 46
    for dx in (-26, 26):
        line(hx + dx, hy, hx, hy - 74, fill=(70, 52, 40), width=4)
    line(hx - 18, hy - 40, hx + 18, hy - 40, fill=(70, 52, 40), width=3)
    ellipse(hx - 11, hy - 86, hx + 11, hy - 64, outline=(70, 52, 40), width=4)
    rect(hx - 34, hy - 18, hx + 34, hy, fill=(96, 72, 52))
    # gate + blast (jagged star, smoke above)
    gx = x1 - 118
    rect(gx, y1 - 62, gx + 8, y1 - 46, fill=(70, 52, 40))
    rect(gx + 66, y1 - 62, gx + 74, y1 - 46, fill=(70, 52, 40))
    import math
    bx, by = gx + 37, y1 - 56
    for r_out, r_in, c in ((34, 16, (220, 92, 34)),
                           (24, 11, (244, 150, 44)),
                           (14, 7, (252, 210, 92))):
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            r = r_out if i % 2 == 0 else r_in
            pts.append((bx + r * math.cos(ang), by + r * math.sin(ang) * 0.82))
        poly(pts, fill=c)
    for dx, dy, r in ((-16, -40, 11), (2, -50, 14), (20, -42, 10)):
        ellipse(bx + dx - r, by + dy - r, bx + dx + r, by + dy + r,
                fill=(120, 112, 104))
    # truck silhouette
    rect(x0 + 44, y1 - 34, x0 + 96, y1 - 16, fill=(84, 62, 46))
    rect(x0 + 96, y1 - 28, x0 + 112, y1 - 16, fill=(84, 62, 46))
    for cx in (x0 + 58, x0 + 100):
        ellipse(cx - 7, y1 - 20, cx + 7, y1 - 6, fill=(40, 34, 28))


def scene_jet(x0, y0, x1, y1):
    """Two fighters over a strait: missile trail, parachute, drone boat."""
    sky(x0, y0, x1, y1, (196, 222, 238), (240, 232, 205))
    rect(x0, y1 - 20, x1, y1, fill=(52, 110, 140))
    for i in range(5):
        line(x0 + 8 + i * 34, y1 - 11, x0 + 26 + i * 34, y1 - 11,
             fill=(150, 196, 214), width=2)

    def jet(jx, jy, s, body, dark):
        # fuselage, nose to the right
        poly([(jx - 34 * s, jy + 3 * s), (jx + 18 * s, jy - 3 * s),
              (jx + 38 * s, jy + 1 * s), (jx + 16 * s, jy + 5 * s),
              (jx - 22 * s, jy + 7 * s)], fill=body)
        # delta wing sweeping down-back
        poly([(jx - 2 * s, jy + 5 * s), (jx - 20 * s, jy + 20 * s),
              (jx - 6 * s, jy + 21 * s), (jx + 12 * s, jy + 6 * s)],
             fill=dark)
        # tail fin
        poly([(jx - 34 * s, jy + 3 * s), (jx - 40 * s, jy - 11 * s),
              (jx - 28 * s, jy - 9 * s), (jx - 24 * s, jy + 2 * s)],
             fill=dark)
        # canopy
        ellipse(jx + 8 * s, jy - 6 * s, jx + 24 * s, jy + 1 * s,
                fill=(180, 214, 232))

    jet(x0 + 52, y0 + 18, 0.72, (120, 132, 144), (96, 108, 120))
    jet(x1 - 66, y0 + 16, 1.0, (96, 110, 124), (72, 86, 100))
    # dotted missile trail from rear jet toward the front jet
    for i in range(7):
        mx = x0 + 92 + i * 9
        my = y0 + 22 + (i % 2) * 2
        ellipse(mx - 2, my - 2, mx + 2, my + 2, fill=(200, 90, 50))
    # parachute + pilot below the front jet
    px, py = x1 - 52, y0 + 25
    poly([(px - 15, py), (px + 15, py), (px + 6, py + 9), (px - 6, py + 9)],
         fill=(244, 160, 48))
    line(px - 10, py + 5, px, py + 18, fill=INK, width=1)
    line(px + 10, py + 5, px, py + 18, fill=INK, width=1)
    ellipse(px - 3, py + 18, px + 3, py + 24, fill=INK)
    # drone boat
    bx = x0 + 96
    poly([(bx, y1 - 24), (bx + 46, y1 - 24), (bx + 37, y1 - 13),
          (bx + 7, y1 - 13)], fill=(60, 66, 72))
    rect(bx + 15, y1 - 33, bx + 30, y1 - 24, fill=(60, 66, 72))
    line(bx + 22, y1 - 33, bx + 22, y1 - 42, fill=(60, 66, 72), width=2)


def scene_btc(x0, y0, x1, y1):
    """Falling price chart with coin."""
    rect(x0, y0, x1, y1, fill=(250, 246, 236))
    for i in range(1, 4):
        gy = y0 + (y1 - y0) * i / 4
        line(x0 + 6, gy, x1 - 6, gy, fill=LINE, width=1)
    pts = [(x0 + 10, y0 + 14), (x0 + 44, y0 + 22), (x0 + 74, y0 + 18),
           (x0 + 104, y0 + 40), (x0 + 128, y0 + 58), (x1 - 16, y1 - 14)]
    for a, b in zip(pts, pts[1:]):
        line(a[0], a[1], b[0], b[1], fill=RED, width=3)
    for px, py in pts:
        ellipse(px - 3, py - 3, px + 3, py + 3, fill=RED)
    cx, cy = x0 + 34, y1 - 30
    ellipse(cx - 17, cy - 17, cx + 17, cy + 17, fill=(244, 183, 64),
            outline=(196, 138, 30), width=2)
    text(cx, cy - 11, "B", F(SANS_B, 20), fill=(150, 102, 18), anchor="ma")
    line(cx - 2, cy - 20, cx - 2, cy + 20, fill=(196, 138, 30), width=2)
    line(cx + 3, cy - 20, cx + 3, cy + 20, fill=(196, 138, 30), width=2)


def scene_dam(x0, y0, x1, y1):
    """Hydro dam across a river, missile arc overhead."""
    sky(x0, y0, x1, y1, (206, 224, 238), (244, 234, 210))
    rect(x0, y1 - 22, x1, y1, fill=(70, 128, 160))
    dx0, dx1 = x0 + 26, x1 - 26
    poly([(dx0, y1 - 22), (dx0 + 14, y0 + 42), (dx1 - 14, y0 + 42),
          (dx1, y1 - 22)], fill=(150, 152, 148))
    rect(dx0 + 8, y0 + 34, dx1 - 8, y0 + 44, fill=(110, 112, 108))
    for i in range(4):
        ax = dx0 + 26 + i * ((dx1 - dx0 - 52) / 3)
        poly([(ax - 8, y1 - 22), (ax, y0 + 52), (ax + 8, y1 - 22)],
             fill=(96, 140, 168))
    # missile arc
    import math
    prev = None
    for i in range(21):
        t = i / 20
        mx = x0 + 8 + (x1 - x0 - 30) * t
        my = y0 + 34 - 30 * math.sin(math.pi * t)
        if prev:
            line(prev[0], prev[1], mx, my, fill=(160, 160, 160), width=2)
        prev = (mx, my)
    poly([(x1 - 26, y0 + 30), (x1 - 8, y0 + 38), (x1 - 24, y0 + 42)],
         fill=RED)


def scene_map(x0, y0, x1, y1, dots):
    """Stylised world map: rough continent blobs + numbered story dots."""
    rect(x0, y0, x1, y1, fill=(222, 235, 240), outline=LINE, width=1)
    land = (168, 196, 158)
    w, h = x1 - x0, y1 - y0

    def blob(frac_pts):
        poly([(x0 + fx * w, y0 + fy * h) for fx, fy in frac_pts], fill=land)

    blob([(0.03, 0.30), (0.10, 0.14), (0.22, 0.10), (0.30, 0.16),
          (0.29, 0.30), (0.24, 0.42), (0.17, 0.46), (0.12, 0.40),
          (0.05, 0.42)])                                    # N America
    blob([(0.20, 0.52), (0.28, 0.50), (0.31, 0.62), (0.27, 0.84),
          (0.23, 0.90), (0.20, 0.72)])                      # S America
    blob([(0.44, 0.22), (0.50, 0.14), (0.56, 0.18), (0.55, 0.30),
          (0.48, 0.34), (0.44, 0.30)])                      # Europe
    blob([(0.45, 0.40), (0.56, 0.38), (0.60, 0.50), (0.56, 0.72),
          (0.50, 0.78), (0.46, 0.60)])                      # Africa
    blob([(0.56, 0.16), (0.72, 0.08), (0.88, 0.12), (0.90, 0.26),
          (0.80, 0.34), (0.74, 0.30), (0.70, 0.44), (0.64, 0.38),
          (0.58, 0.30)])                                    # Asia
    blob([(0.64, 0.40), (0.70, 0.40), (0.68, 0.56), (0.65, 0.50)])  # India
    blob([(0.76, 0.52), (0.84, 0.52), (0.86, 0.62), (0.78, 0.62)])  # SE Asia
    blob([(0.82, 0.68), (0.93, 0.66), (0.94, 0.80), (0.85, 0.84)])  # Oceania
    for n, (fx, fy) in enumerate(dots, 1):
        cx, cy = x0 + fx * w, y0 + fy * h
        ellipse(cx - 8, cy - 8, cx + 8, cy + 8, fill=RED,
                outline=(255, 255, 255), width=1)
        text(cx, cy - 6.5, str(n), F(SANS_B, 10),
             fill=(255, 255, 255), anchor="ma")


# ---------------------------------------------------------------- masthead
rect(0, 0, W, 6, fill=INK)
text(16, 14, "THE WORLD IN ONE DAY", F(SERIF, 40))
text(1008, 12, "SATURDAY", F(SANS_B, 17), fill=RED, anchor="ra")
text(1008, 32, "5 DECEMBER 2026", F(SERIF, 25), anchor="ra")
line(16, 66, 1008, 66, fill=INK, width=2.5)
text(16, 72, "Day 339 of 2026 · 26 days to go · Every story happened or "
             "was first reported on 5 December 2026",
     F(SANS_B, 12.5), fill=NAVY)
text(1008, 72, "39 stories + sport · 10 regions", F(SANS, 12.5),
     fill=GREY, anchor="ra")
line(16, 92, 1008, 92, fill=LINE, width=1)

# ---------------------------------------------------------------- lead
text(16, 100, "SOUTH ASIA · PAKISTAN", F(SANS_B, 12), fill=RED)
block(16, 116, "Gunmen storm Pakistan gold mine: 8 dead, about 30 held",
      F(SERIF, 30), 580, 33, max_rows=2)
scene_mine(16, 186, 596, 304)
rect(16, 186, 596, 304, outline=LINE, width=1)
block(16, 310,
      "Baloch separatists rammed an explosives-packed vehicle into "
      "Barrick's Reko Diq copper-gold camp before dawn and seized about "
      "30 hostages. Eight people were killed — an Australian, two South "
      "Africans and five Pakistanis — 14 were wounded and some 950 staff "
      "were evacuated. One of the world's largest undeveloped "
      "copper-gold deposits was shut. (CNN)",
      F(SANS, 13), 580, 16.5, max_rows=4)

# ------------------------------------------------------- secondary stories
sec = [
    ("MIDDLE EAST · STRAIT OF HORMUZ", scene_jet,
     "Friendly fire? US probes jet's fall",
     "Iran says another US F-16 downed the jet that crashed near "
     "Hormuz on Friday; Washington investigates. Pilot rescued by "
     "drone boat. (CNN/AP)"),
    ("MARKETS · CRYPTO", scene_btc,
     "Bitcoin crashes to $40,833",
     "Lowest since Jan 2024; $4.3bn of leveraged bets wiped out in a "
     "day. Closed near $43,000, two-thirds below its peak. (Reuters)"),
    ("EASTERN EUROPE · UKRAINE", scene_dam,
     "Missiles hit Kyiv and a Dnipro dam",
     "At least 12 killed overnight and Saturday; ballistic missiles "
     "struck Kyiv and the Kaniv dam amid 123 drones. (Reuters)"),
]
sy = 100
for kicker, scene, head, body in sec:
    text(616, sy, kicker, F(SANS_B, 11), fill=RED)
    block(616, sy + 15, head, F(SERIF, 19), 392, 21, max_rows=1)
    scene(616, sy + 42, 800, sy + 98)
    rect(616, sy + 42, 800, sy + 98, outline=LINE, width=1)
    block(810, sy + 42, body, F(SANS, 11.5), 198, 14.5, max_rows=4)
    sy += 102
    if sy < 402:
        line(616, sy - 4, 1008, sy - 4, fill=LINE, width=1)

# ------------------------------------------------------------ map + timeline
line(16, 408, 1008, 408, fill=INK, width=1.5)
text(16, 414, "WHERE IT HAPPENED", F(SANS_B, 12), fill=NAVY)
dots = [(0.16, 0.34), (0.24, 0.54), (0.27, 0.80), (0.47, 0.24),
        (0.545, 0.26), (0.50, 0.30), (0.575, 0.44), (0.605, 0.42),
        (0.435, 0.52), (0.525, 0.62), (0.655, 0.42), (0.80, 0.30),
        (0.815, 0.60), (0.875, 0.74)]
scene_map(16, 434, 596, 562, dots)
legend = ("1 Texas  2 Venezuela  3 Montevideo  4 Brussels  5 Kyiv  "
          "6 Zagreb  7 Doha  8 Gaza  9 Gambia  10 Zambia  11 Reko Diq  "
          "12 Beijing  13 Papua  14 Australia")
block(16, 566, legend, F(SANS, 10.5), 580, 13, fill=GREY, max_rows=2)

text(616, 414, "THE DAY IN UTC — WHEN IT WAS REPORTED",
     F(SANS_B, 12), fill=NAVY)
timeline = [
    ("04:30", "Papua unrest toll reaches 62 dead"),
    ("09:59", "Reuters: 12 killed in strikes on Ukraine"),
    ("13:09", "Bitcoin hits $40,833, a near-3-year low"),
    ("15:27", "Stones thrown at Machado's convoy"),
    ("18:13", "Doha Forum: no exit plan for Iran war"),
    ("21:05", "Lula and Milei clash at Mercosur summit"),
]
ty = 436
line(668, ty, 668, ty + 6 * 22 - 8, fill=LINE, width=2)
for hhmm, what in timeline:
    ellipse(663, ty + 2, 673, ty + 12, fill=RED)
    text(616, ty, hhmm, F(SANS_B, 12), fill=NAVY)
    text(684, ty, what, F(SANS, 12))
    ty += 22
block(616, ty + 2,
      "Date check: Saturday 5 Dec 2026 was day 339 of a 365-day year; "
      "the next day, Sunday 6 Dec, is day 340.",
      F(SANS, 11), 392, 14, fill=GREY, max_rows=2)

# ------------------------------------------------------------- region grid
regions = [
    ("NORTH AMERICA", NAVY, [
        "Fort Hood gunman Nidal Hasan executed by firing squad (AP)",
        "US payrolls fell 6,000 in November; jobless rate 4.0% (BLS)",
        "Mike Waltz named White House press secretary (AP)",
        "Ex-adviser John Bolton jailed for six months",
    ]),
    ("LATIN AMERICA", TEAL, [
        "Machado's convoy pelted with stones; she is unhurt (Reuters)",
        "Lula and Milei clash over tariffs at Mercosur summit",
        "Brazil's economy shrank 0.4%, first fall since 2021 (IBGE)",
        "Wildfire smoke drifts over Bogotá; masks advised",
    ]),
    ("WESTERN EUROPE", NAVY, [
        "Belgium's PM calls budget talks to avert coalition collapse",
        "Gilets Jaunes march in France; more set for 19 Dec",
        "Hundreds of dachshunds parade through Zagreb (AP)",
    ]),
    ("E. EUROPE & RUSSIA", RED, [
        "Blast at Sarov nuclear-weapons centre kills five",
        "MI6 chief: 1.6m Russian casualties for 0.3% of Ukraine",
        "Moscow accuses UK and France of Kaliningrad plot",
    ]),
    ("MIDDLE EAST", RED, [
        "Doha Forum: leaders see no exit from US–Iran war (AP)",
        "Iran hit 15 US-escorted ships in Hormuz in two weeks (NYT)",
        "Gaza meningitis cases quadruple, WHO warns",
        "Saudi Arabia vows tougher reply to Houthi attacks",
    ]),
    ("AFRICA", GOLD, [
        "Gambians vote by dropping marbles into drums (AP)",
        "$40-a-year HIV prevention jab reaches Zambia",
        "Uganda and Zimbabwe next for the twice-yearly shot",
    ]),
    ("EAST ASIA", TEAL, [
        "China's Tianwen-2 samples asteroid Kamoalewa",
        "Shanghai party chief probed in anti-graft sweep",
        "AI-armed hackers breached CIA and FBI networks (FT)",
        "Japan tightens skilled-worker residency rules",
    ]),
    ("SOUTHEAST ASIA", TEAL, [
        "Papua unrest: at least 62 dead, 11,111 displaced",
        "1,900 extra police sent to Papua after riots",
        "Bali forum pitches $194bn of projects to investors",
    ]),
    ("OCEANIA", NAVY, [
        "Pallister completes freestyle treble at short-course worlds",
        "Canberra: other Australians at Reko Diq are safe (CNN)",
        "Marsh century as Australia take consolation T20 win",
    ]),
    ("MARKETS & TECH", GOLD, [
        "Nvidia misses SEC deadline, cites control weaknesses",
        "Dow −0.8%, S&P −1.5%, Nasdaq −2.4% on Friday",
        "TSMC adds $100bn to Arizona chip complex",
        "Cognition raises $3bn-plus at $78bn valuation",
    ]),
]
gx0, gy0, col_w, row_h = 16, 598, 196, 136
for i, (name, colour, items) in enumerate(regions):
    cx = gx0 + (i % 5) * (col_w + 2)
    cy = gy0 + (i // 5) * (row_h + 4)
    rect(cx, cy, cx + col_w, cy + 20, fill=colour)
    text(cx + 7, cy + 4, name, F(SANS_B, 11.5), fill=(255, 255, 255))
    iy = cy + 25
    for it in items:
        ellipse(cx + 4, iy + 5, cx + 9, iy + 10, fill=colour)
        iy = block(cx + 14, iy, it, F(SANS, 11), col_w - 18, 13,
                   max_rows=2) + 1.5

# ---------------------------------------------------------------- sport
rect(16, 880, 1008, 944, fill=NAVY)
text(28, 887, "SPORT", F(SANS_B, 13), fill=GOLD)
sport = [
    "Hadjar takes first F1 pole in Abu Dhabi",
    "Chelsea 3–0 ten-man Liverpool",
    "Wembanyama 40 as Spurs beat Mavs",
    "Pretorius: youngest centuries in all formats",
    "England women seal World Cup spot, 3–0",
    "Italy win fourth straight Davis Cup",
]
for i, s in enumerate(sport):
    sx = 28 + (i % 3) * 330
    sy2 = 908 + (i // 3) * 19
    ellipse(sx, sy2 + 5, sx + 6, sy2 + 11, fill=GOLD)
    text(sx + 12, sy2, s, F(SANS, 12), fill=(255, 255, 255))

# ---------------------------------------------------------------- footer
line(16, 954, 1008, 954, fill=INK, width=1.5)
block(16, 960,
      "Sources: Reuters · AP · CNN · BLS · WHO · IBGE · FT · NYT · "
      "Estadão · wire and press reports dated 5 December 2026. "
      "Headlines and summaries written for this page; figures as "
      "reported that day.",
      F(SANS, 11), 700, 14, fill=GREY, max_rows=2)
text(1008, 960, "THE WORLD IN ONE DAY", F(SERIF, 13), fill=NAVY,
     anchor="ra")
text(1008, 978, "Saturday 5 December 2026", F(SANS, 11), fill=GREY,
     anchor="ra")

img = img.resize((W, H), Image.LANCZOS)
img = img.quantize(colors=256, method=Image.MEDIANCUT)
img.save("entry.png", optimize=True)
print("wrote entry.png")
