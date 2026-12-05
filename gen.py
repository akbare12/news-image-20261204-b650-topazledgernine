#!/usr/bin/env python3
"""Topaz Ledger Nine - Friday 4 December 2026 news poster (build-time renderer)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (7, 42, 48)          # deep topaz teal
PANEL = (11, 62, 70)
PANEL2 = (244, 231, 205)  # warm cream
INK = (250, 246, 235)
DARK = (16, 32, 36)
AMBER = (245, 176, 65)
CORAL = (255, 107, 84)
MINT = (110, 231, 183)
SKY = (125, 211, 252)
MUT = (190, 214, 212)

CB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
LB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
LR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
CR = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# diagonal ledger stripes in background (unique macro geometry)
for i in range(-8, 30):
    x = i * 72
    d.line([(x, H), (x + 420, 0)], fill=(9, 52, 59), width=26)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

# ---------- masthead ----------
d.rectangle([0, 0, W, 92], fill=PANEL2)
text(18, 10, "TOPAZ LEDGER NINE", F(CB, 52), (9, 74, 84))
text(20, 70, "30 verified stories  ·  two sources each  ·  English edition", F(LR, 16), DARK)
d.rounded_rectangle([700, 12, 1006, 82], 8, fill=AMBER)
text(853, 18, "Friday 4 December 2026", F(CB, 30), DARK, "ma")
text(853, 52, "DATE CHECK: pre-Friday items dated", F(LB, 15), DARK, "ma")

# ---------- KPI ticker ----------
d.rectangle([0, 92, W, 126], fill=MINT)
ticker = "BTC ~$51,100 Fri snapshot   |   BRENT ~$93   |   GOLD ~$3,735/oz   |   SENSEX 83,796.94 +0.52%   |   STOXX 600 654.91 -0.25%"
text(512, 99, ticker, F(LB, 17), DARK, "ma")

# ---------- heroes ----------
def hero(x, y, w, h, num, kicker, head, body, accent, light=False):
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=PANEL2 if light else PANEL,
                        outline=accent, width=3)
    d.ellipse([x + 10, y + 8, x + 38, y + 36], fill=accent)
    text(x + 24, y + 11, num, F(LB, 17), DARK, "ma")
    text(x + 46, y + 11, kicker, F(LB, 15), CORAL if light else AMBER)
    hy = y + 28
    for ln in wrap(head, F(CB, 46), w - 24):
        text(x + 12, hy, ln, F(CB, 46), DARK if light else INK)
        hy += 48
    for ln in wrap(body, F(CR, 16), w - 24)[:3]:
        text(x + 12, hy + 2, ln, F(CR, 16), DARK if light else MUT)
        hy += 17

hero(18, 134, 512, 240, "1", "INDONESIA · PAPUA · OFFICIAL",
     "64 DEAD IN PAPUA UNREST TOLL",
     "Police said Friday 62 died in Papua plus 2 in Kendari (64 total), "
     "69 were injured and 11,111 displaced; Wamena alone lost 39. "
     "The main rioting was 1-2 Dec.  Reuters · AP", CORAL, light=True)
for i, chip in enumerate(["62 + 2 KENDARI", "69 INJURED", "11,111 DISPLACED"]):
    cx = 30 + i * 168
    d.rounded_rectangle([cx, 332, cx + 158, 366], 8, fill=CORAL if i == 0 else AMBER)
    text(cx + 79, 338, chip, F(CB, 20), DARK, "ma")
hero(542, 134, 464, 117, "2", "UNITED STATES · JOBS · OFFICIAL",
     "PAYROLLS FALL 6,000",
     "Nov nonfarm payrolls -6,000 vs +90,000 forecast; jobless rate "
     "4.1% to 4.0%. Oct revised +144,000.  Reuters · BLS", MINT)
hero(542, 257, 464, 117, "3", "INDIA · RATES · OFFICIAL",
     "RBI RAISES TO 6.00%",
     "Repo rate up 50bp from 5.50%, MPC vote 5-1; Oct inflation "
     "6.09%, above the 6% cap.  RBI · Reuters", SKY)

# ---------- scenes (11) + world map cell ----------
scenes = [
    ("4", "RUSSIA · SAROV", "5 DEAD AT SAROV SITE",
     "Thu night 3 Dec, revealed Fri: gunpowder blast, "
     "non-nuclear; radiation normal. Reuters · AP", CORAL),
    ("5", "UKRAINE · WAR", "EXPLOSIVES PLANT HIT",
     "Kyiv: Sverdlov plant, Dzerzhinsk, hit overnight "
     "into Fri; 2 sites damaged. Reuters · Ukraine GS", AMBER),
    ("6", "GAZA · AID", "CAMPS 'DISASTER ZONES'",
     "Fri: move to higher ground; 22,500 flooded tents "
     "were announced Thu. Anadolu · ANTARA", SKY),
    ("7", "RUSSIA · UK/FRANCE", "TRANSCRIPT ROW GROWS",
     "UK envoy Casey Fri: Burnham-Macron transcript fake; "
     "Paris summoned Russian envoy. Reuters · AP", MINT),
    ("8", "MARKETS · CRYPTO", "BITCOIN TESTS $50,000",
     "Fri ~$51,100, lowest since Aug 2024; US spot ETFs "
     "lost $715.6m Thu. CoinDesk · Reuters", AMBER),
    ("9", "TECH · OPENAI", "REVENUE FLAT ~$50BN",
     "WSJ Fri: revenue to Nov ~$50bn, flat ~2 months, "
     "~20% under Q4 target. WSJ · Investopedia", SKY),
    ("10", "S. KOREA · COURTS", "YOON TERM CUT TO 23Y",
     "Seoul court Fri: Yoon 30 to 23 years, 2024 drone "
     "case; Kim also 23y. Reuters · Yonhap", MINT),
    ("11", "N. KOREA · SUBMARINE", "8,700-TON SUB NEAR DONE",
     "S. Korean intel Fri: first nuclear sub hull in final "
     "build; reactor unclear. Reuters · Yonhap", CORAL),
    ("12", "SAUDI · HOUTHI", "MISSILE INTERCEPTED",
     "Fri: Houthi cruise missile toward Riyadh downed, "
     "2nd straight night. Al Jazeera · SPA", AMBER),
    ("13", "OECD · GROWTH", "FORECAST RAISED 3.2%",
     "OECD Fri lifted 2026 world growth to 3.2%, and 3.3% for "
     "2027-2028. OECD · Reuters", MINT),
    ("14", "F1 · ABU DHABI", "VERSTAPPEN TOPS FP1",
     "Fri practice: Verstappen 1:26.381, Leclerc +0.254s, "
     "Hamilton +0.292s. BBC · F1i", SKY),
]

sx, sy, sw, sh, gap = 18, 382, 324, 82, 5
cells = [(sx + (i % 3) * (sw + gap), sy + (i // 3) * (sh + gap)) for i in range(12)]
for (num, kicker, head, body, accent), (x, y) in zip(scenes, cells):
    light = (int(num) % 2 == 0)
    d.rounded_rectangle([x, y, x + sw, y + sh], 8,
                        fill=PANEL2 if light else PANEL, outline=accent, width=2)
    d.rectangle([x, y, x + 7, y + sh], fill=accent)
    text(x + 14, y + 5, f"{num}  {kicker}", F(LB, 14), CORAL if light else AMBER)
    text(x + 14, y + 20, head, F(CB, 25), DARK if light else INK)
    by = y + 46
    for ln in wrap(body, F(CR, 16), sw - 24)[:2]:
        text(x + 14, by, ln, F(CR, 16), DARK if light else MUT)
        by += 17

# world map cell (whole world, pins)
mx, my = cells[11]
d.rounded_rectangle([mx, my, mx + sw, my + sh], 8, fill=(8, 74, 96), outline=MINT, width=2)
text(mx + 12, my + 4, "WORLD PINS · 1 PAPUA 2 US 3 INDIA", F(LB, 13), MINT)
# rough continent polygons in a 300x58 box
ox, oy, mw, mh = mx + 12, my + 22, 300, 58
continents = [
    [(0.02,0.30),(0.10,0.12),(0.22,0.10),(0.27,0.24),(0.24,0.42),(0.17,0.48),(0.12,0.40),(0.05,0.44)],
    [(0.20,0.55),(0.27,0.52),(0.30,0.68),(0.26,0.92),(0.22,0.95),(0.20,0.72)],
    [(0.44,0.22),(0.52,0.14),(0.56,0.26),(0.52,0.38),(0.46,0.36)],
    [(0.45,0.42),(0.56,0.40),(0.60,0.55),(0.55,0.85),(0.50,0.88),(0.45,0.62)],
    [(0.56,0.16),(0.78,0.08),(0.94,0.16),(0.92,0.34),(0.80,0.44),(0.70,0.52),(0.63,0.40),(0.57,0.30)],
    [(0.82,0.62),(0.94,0.60),(0.96,0.78),(0.86,0.84),(0.81,0.74)],
]
for poly in continents:
    d.polygon([(ox + px * mw, oy + py * mh) for px, py in poly], fill=(46, 160, 140))
pins = [(0.90, 0.58, "1"), (0.16, 0.30, "2"), (0.68, 0.42, "3"),
        (0.60, 0.20, "4"), (0.53, 0.24, "5"), (0.85, 0.30, "10"),
        (0.58, 0.36, "12")]
for px, py, n in pins:
    cx, cy = ox + px * mw, oy + py * mh
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=CORAL, outline=INK, width=1)
    text(cx, cy - 6, n, F(LB, 10), INK, "ma")

# ---------- ALSO 16 ----------
also = [
    "HORMUZ CLAIM: IRGC says 3 tankers mined, unverified",
    "EU duties Fri: China tyres 23.89-24.01%, thermal paper to 70.5%",
    "Mercosur leaders meet Montevideo Fri amid Milei-Lula tension",
    "Hong Kong Fri: Abby Choi ex-husband + 2 in-laws jailed for life",
    "Ethiopia Fri: amended constitution effective 8 Dec (passed 3 Dec)",
    "Paris Fri: ~40 nations target Russia 'shadow fleet' sanctions",
    "Estonia warns Fri it could close Baltic Sea to Russia if attacked",
    "Kyiv mourning Fri; power at times 700MW of 1,600MW needed",
    "4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi",
    "Trump Fri: Putin unlikely at Florida G20 14-15 Dec, envoy instead",
    "Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m",
    "Japan weighs ~70tn yen ($439bn) 5y defence budget, undecided",
    "France Fri backs EU approval of Tesla assisted driving, vote 15 Dec",
    "6 EU public banks plan 500m+ euro defence infrastructure funds",
    "Kioxia Fri files for US listing, buyback up to 25% for 2.2tn yen",
    "AirAsia Fri: carbon surcharge RM2-RM15 intl from 15 Jan",
]
ay = 736
d.rectangle([0, ay - 6, W, 984], fill=PANEL2)
d.rectangle([0, ay - 6, W, ay + 22], fill=AMBER)
text(18, ay - 3, "ALSO ON FRIDAY · 15-30", F(CB, 24), DARK)
text(1006, ay, "one line each · sources in pool notes", F(LB, 14), DARK, "ra")
colw = 492
for i, s in enumerate(also):
    cx = 18 + (i % 2) * (colw + 8)
    cy = ay + 30 + (i // 2) * 27
    if i % 2 == 0:
        d.rectangle([cx - 4, cy - 2, cx + colw, cy + 23], fill=(232, 214, 178))
    text(cx, cy, f"{15 + i}.", F(LB, 15), (176, 84, 20))
    text(cx + 34, cy, s, F(LR, 15), DARK)

# ---------- footer timeline ----------
fy = 990
d.rectangle([0, fy - 6, W, H], fill=(4, 28, 33))
text(512, fy, "UTC FRI: 08:00 STOXX -0.25%  ·  12:47 M5.3 SOLOMON IS.  ·  14:30 BOLTON SENTENCING",
     F(LB, 16), SKY, "ma")

img.save("entry.png")
print("entry.png", img.size)
