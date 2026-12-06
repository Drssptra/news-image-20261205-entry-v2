#!/usr/bin/env python3
"""THE SATURDAY GLOBE — EXTRA: one dense front page for Saturday
5 December 2026. 35 sourced stories, an overnight timeline, a market
strip, a numbered world map, 12 main stories and 22 in brief.
Rendered with PIL in serif type at 1500x2640; main.ts copies the
committed entry.png to the output directory."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1500, 2810
PAPER = (250, 246, 236)
INK = (24, 22, 20)
RED = (158, 24, 24)
NAVY = (18, 48, 84)
RULE = (120, 112, 98)
FAINT = (236, 229, 212)
LAND = (196, 205, 176)
SEA = (214, 226, 232)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin
CW = W - 2 * M


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, font, width, fill=INK, leading=None, max_lines=None):
    leading = leading or int(font.size * 1.22)
    lines = wrap(d, text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def centred(y, text, font, fill=INK):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + int(font.size * 1.25)


def hrule(y, fill=INK, width=2, x0=M, x1=W - M):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 10], fill=RED)
y = centred(18, "THE SATURDAY GLOBE", F(SERIF_B, 92))
y = centred(y - 6, "EXTRA  ·  Saturday, 5 December 2026  ·  World Soil Day & International Volunteer Day",
            F(SERIF_I, 30), NAVY)
hrule(y + 2, INK, 3)
hrule(y + 9, INK, 1)
y = centred(y + 16, "35 STORIES  ·  6 CONTINENTS  ·  EVERY ITEM DATED & SOURCED  ·  OVERNIGHT INTO SATURDAY",
            F(SANS_B, 25), RED)
y += 4

# ---------------------------------------------------------------- market strip
strip_h = 68
d.rectangle([M, y, W - M, y + strip_h], fill=NAVY)
ticker = ("MARKETS AT THE CLOSE OF THE NIGHT   BTC ~ $45,300, down through $50k   ·   "
          "EVAA ~ $0.57, down 95% from its November ladder   ·   India repo 6.0%   ·   "
          "OECD lifts world growth to 3.2% for 2026")
para(M + 16, y + 7, ticker, F(SANS_B, 22), CW - 32, fill=(255, 255, 255), leading=26, max_lines=2)
y += strip_h + 14

# ---------------------------------------------------------------- timeline
d.text((M, y), "THE NIGHT IN ORDER — reports reaching Saturday (IST)", font=F(SANS_B, 21), fill=RED)
y += 34
events = [("00:00", "Mamata apology"), ("00:14", "BTC < $50k"), ("00:22", "WSJ: BTC falls"),
          ("00:36", "Andhra & Baroda final"), ("00:37", "Beirut grenade · Bolton jailed"),
          ("01:53", "Fort Hood ruling"), ("03:29", "Trump backs Huang"), ("05:30", "Reko Diq hostages")]
step = CW / len(events)
d.line([(M + 6, y + 7), (W - M - 6, y + 7)], fill=RULE, width=2)
for i, (t, label) in enumerate(events):
    cx = M + step * i + 8
    d.ellipse([cx - 6, y + 1, cx + 6, y + 13], fill=RED)
    d.text((cx + 10, y - 6), t, font=F(SANS_B, 20), fill=INK)
    para(cx, y + 18, label, F(SANS, 18), step - 14, leading=21, max_lines=2)
y += 66
hrule(y, RULE, 1)
y += 14

# ---------------------------------------------------------------- lead + map
lead_w = 820
map_x = M + lead_w + 28
map_w = W - M - map_x
top = y
d.text((M, y), "1 · PAKISTAN — CONFIRMED", font=F(SANS_B, 22), fill=RED)
y += 32
y = para(M, y, "Militants seize hostages at Barrick's Reko Diq copper-gold camp",
         F(SERIF_B, 54), lead_w, leading=60)
y += 4
y = para(M, y,
         "Attackers stormed a camp at the giant Reko Diq project in Balochistan's Chagai district, "
         "near the Afghan and Iranian borders, killing at least five and taking several hostages "
         "including foreign nationals; hundreds of workers were rescued. Chief Minister Sarfraz "
         "Bugti said security forces launched an operation for their safe release. Islamabad blamed "
         "Baloch Liberation Army-linked militants. — Reuters, Sat 5 Dec",
         F(SERIF, 26), lead_w, leading=33)
y += 10
d.rectangle([M, y, M + lead_w, y + 74], fill=NAVY)
d.text((M + 16, y + 8), "3-4 hostages  ·  50% Barrick stake  ·  0 metal produced",
       font=F(SANS_B, 24), fill=(255, 255, 255))
d.text((M + 16, y + 42), "One of Earth's largest undeveloped copper-gold deposits, now a hostage scene.",
       font=F(SERIF_I, 22), fill=(220, 230, 242))
lead_bottom = y + 74

# map panel
map_h = lead_bottom - top
d.rectangle([map_x, top, map_x + map_w, top + map_h], fill=SEA, outline=NAVY, width=2)
d.text((map_x + 14, top + 10), "WHERE IT HAPPENED", font=F(SANS_B, 22), fill=NAVY)
# stylised continents (polygons in panel fractions)
continents = [
    [(0.04, 0.30), (0.16, 0.20), (0.30, 0.24), (0.28, 0.42), (0.18, 0.50), (0.08, 0.44)],          # N America
    [(0.20, 0.55), (0.30, 0.56), (0.32, 0.74), (0.25, 0.90), (0.20, 0.74)],                        # S America
    [(0.44, 0.24), (0.56, 0.20), (0.58, 0.34), (0.50, 0.40), (0.44, 0.34)],                        # Europe
    [(0.46, 0.44), (0.58, 0.42), (0.62, 0.60), (0.55, 0.82), (0.48, 0.66)],                        # Africa
    [(0.58, 0.22), (0.82, 0.18), (0.94, 0.30), (0.88, 0.48), (0.72, 0.52), (0.60, 0.40)],          # Asia
    [(0.78, 0.66), (0.94, 0.64), (0.96, 0.80), (0.82, 0.84)],                                      # Oceania
]
for poly in continents:
    pts = [(map_x + px * map_w, top + 44 + py * (map_h - 96)) for px, py in poly]
    d.polygon(pts, fill=LAND, outline=(120, 135, 105))
pins = [(1, 0.70, 0.42), (2, 0.60, 0.40), (3, 0.16, 0.62), (4, 0.22, 0.34), (5, 0.62, 0.36),
        (6, 0.64, 0.44), (7, 0.60, 0.46), (8, 0.72, 0.46), (9, 0.52, 0.30), (10, 0.86, 0.38),
        (11, 0.48, 0.30), (12, 0.70, 0.50), (13, 0.88, 0.44)]
for n, px, py in pins:
    cx, cy = map_x + px * map_w, top + 44 + py * (map_h - 96)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    tw = d.textlength(t, font=F(SANS_B, 18))
    d.text((cx - tw / 2, cy - 11), t, font=F(SANS_B, 18), fill=(255, 255, 255))
d.text((map_x + 14, top + map_h - 34), "Pins = numbered stories 1–13 below",
       font=F(SANS, 19), fill=NAVY)

y = lead_bottom + 18
hrule(y, INK, 2)
y += 14

# ---------------------------------------------------------------- 12 mains, 3 cols
MAINS = [
    ("2 · LEBANON", "Grenade wounds 3 soldiers amid Hezbollah 'Friday of Rage'",
     "A grenade and gunfire hit an army patrol on Beirut's airport road as Hezbollah supporters "
     "blocked streets for a 4th day over the Dahir al-Baidar explosives case referral. "
     "13 arrested. — Al Jazeera"),
    ("3 · MARKETS", "Bitcoin crashes below $50,000 on encryption fears",
     "BTC fell under $50k, a 28-month low near $45,300 by morning, as NSA + 8 tech giants urged "
     "post-quantum encryption and fear hit record lows: ~15% lost in two days, $2.8bn realised "
     "losses. — WSJ / Decrypt / Reuters"),
    ("4 · UNITED STATES", "Ex-Trump adviser John Bolton jailed for 6 months",
     "A federal judge sentenced the former national security adviser for unlawfully retaining "
     "classified defence information; he had pleaded guilty, agreed a $2.25m fine and loss of "
     "retirement pay. — BBC / AP"),
    ("5 · AI & CHIPS", "Trump defends Nvidia's Huang: 'I don't want to lose Babe Ruth'",
     "After a bruising Senate grilling where Jensen Huang admitted Nvidia-chip computers are "
     "smuggled into China, Trump backed him; Nvidia also missed an SEC filing deadline amid a "
     "probe. — WSJ / AP"),
    ("6 · IRAN / GULF", "US F-16 down near Hormuz; pilot rescued, claims fly",
     "An American F-16 crashed near the Strait of Hormuz and its pilot was rescued in good "
     "condition; Iran claimed a shootdown, later reports blamed friendly fire. Vance meanwhile "
     "used Qatar & UAE as channels to Tehran. — Reuters / Axios"),
    ("7 · GAZA", "Winter floods swamp tent camps; UN chief demands aid access",
     "Heavy rain flooded 67 displacement sites, ~5,000 families; 1.4m people live in tents. "
     "Guterres urged Israel to lift all obstacles to tents, pumps and machinery. — UN / Al Jazeera"),
    ("8 · INDIA — MONEY", "RBI hikes repo rate 50 bps to 6% to tame inflation",
     "Governor Sanjay Malhotra's MPC voted 5–1 for a surprise half-point rise, lifting the FY27 "
     "growth forecast to 7.5% while inflation stays near/above 6%; home and vehicle loans to cost "
     "more. — RBI / Hindu"),
    ("9 · UKRAINE / GERMANY", "Berlin summons Russian envoy after drone damages Kyiv embassy",
     "A Russian drone fell ~30m from Germany's embassy, shattering windows amid strikes killing "
     "at least 21 in Kyiv; Wadephul warned Berlin won't assume it was accidental. — Reuters"),
    ("10 · CHINA / KOREAS", "Kim ends first state visit to China with 'historic' Xi pledges",
     "Kim Jong Un wrapped up his Beijing visit; Xi hailed historic agreements, trade and border "
     "links, calling ties Pyongyang's 'first strategic task'. — Reuters"),
    ("11 · FRANCE / AI JOBS", "Macron urges firms: don't stop hiring the young because of AI",
     "President Macron pressed companies not to cut youth recruitment as AI spreads — a jobs "
     "warning echoed across Europe's slowing labour markets. — AFP reports"),
    ("12 · SPORT — CHESS & CRICKET", "Sindarov holds Gukesh in Game 9; Andhra & Baroda reach SMAT final",
     "World title Game 9: 41-move draw, Uzbek Sindarov keeps a 2-point lead over Gukesh. In "
     "Nagpur, Andhra (Rasheed 72*) and Baroda set up Sunday's SMAT final. — Hindu / Cricbuzz"),
    ("13 · CHINA — DISASTER", "Fujian tunnel truck fire kills 26, mostly bus passengers",
     "A truck tyre fire in a Fujian expressway tunnel killed 26 people, most of them bus "
     "passengers, in one of the day's deadliest single incidents. — Reuters / DW reports"),
]

cols = 3
col_w = (CW - (cols - 1) * 28) // cols
rows = 4
row_h = 268
for i, (kicker, head, body) in enumerate(MAINS):
    cx = M + (i % cols) * (col_w + 28)
    cy = y + (i // cols) * row_h
    d.line([(cx, cy), (cx + col_w, cy)], fill=RED, width=3)
    d.text((cx, cy + 8), kicker, font=F(SANS_B, 20), fill=RED)
    hy = para(cx, cy + 36, head, F(SERIF_B, 30), col_w, leading=34, max_lines=3)
    para(cx, hy + 2, body, F(SERIF, 21), col_w, leading=26, max_lines=5)
    if i % cols:
        vx = cx - 14
        d.line([(vx, cy), (vx, cy + row_h - 16)], fill=RULE, width=1)
y += rows * row_h + 6
hrule(y, INK, 2)
y += 12

# ---------------------------------------------------------------- 22 in brief
d.text((M, y), "ALSO ON SATURDAY — 22 MORE, EACH WITH ITS SOURCE", font=F(SANS_B, 24), fill=RED)
y += 40
BRIEFS = [
    "14. South Korea: appeals court cuts ex-president Yoon's drone-case sentence to 23 years — reports",
    "15. UK: MI6 chief warns Britain to prepare for AI-enabled Russian attacks — reports",
    "16. Davos: Christine Lagarde chosen to lead the World Economic Forum from Mar 2027 — Politico",
    "17. Hong Kong: Joshua Wong appeals 10-year national-security sentence — HKFP",
    "18. China detains US scholar Min Zin; family appeals to Trump to raise with Xi — HKFP/AFP",
    "19. Syria: Damascus won't pay Assad-era debts to Russia & Iran, fin. minister — reports",
    "20. Bangladesh: Sheikh Hasina plans early-December return amid Dhaka turmoil — NDTV",
    "21. Russia: fire at Sarov nuclear research centre kills 5; 'no radiation risk' — reports",
    "22. India: Rajya Sabha passes women's reservation + delimitation bills, 177 in favour — Jagran",
    "23. India: Botswana-born cheetah births 4 cubs at Kuno; national count 66 — Jagran Josh",
    "24. India: Mamata apologises to Bengal voters, warns INDIA bloc — NDTV",
    "25. India: Capt. Amarinder Singh rejoins Congress, vows 'bloody good fight' — TOI",
    "26. Kashmir: rain & snowfall end prolonged dry spell — reports",
    "27. US: Supreme Court won't stop Fort Hood attacker's execution — BBC",
    "28. UK: Chancellor confirms £1.2bn miners' pension cash move — reports",
    "29. US: Trump loses bid to sell seized oil tanker in sanctions blow — reports",
    "30. Climate: WMO warns powerful El Niño may run into 2027 — WMO",
    "31. Horn of Africa: UN appeals for $2.8bn as famine risk grows — UN",
    "32. Bangladesh: ADB approves $350m education package — ADB",
    "33. Taiwan: 19 Chinese aircraft reported, 15 crossing median line — Taipei MND",
    "34. Sport: Chelsea v Liverpool, Stamford Bridge 12:30 GMT (3rd v 9th) — TNT/LiveScore",
    "35. Sport: ISSF World Cup Final, Rome — Manu Bhaker leads India's 9 shooters — ISSF",
]
half = (len(BRIEFS) + 1) // 2
brief_bottom = y
for col, chunk in enumerate((BRIEFS[:half], BRIEFS[half:])):
    bx = M + col * (CW // 2 + 14)
    by = y
    for item in chunk:
        by = para(bx, by, item, F(SERIF, 21), CW // 2 - 28, leading=25, max_lines=2)
        by += 3
    brief_bottom = max(brief_bottom, by)
y = brief_bottom + 8
hrule(y, RULE, 1)
y += 10
para(M, y,
     "DATE CHECK Saturday 5 December 2026. Lead + stories 2–7, 13 first reported overnight into "
     "Saturday (IST 00:00–05:30); rest are Saturday's dated reports/fixtures. No result invented — "
     "Chelsea–Liverpool is a fixture, not a score. Figures as reported at press time.",
     F(SERIF_I, 20), CW, fill=(70, 64, 54), leading=25)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
