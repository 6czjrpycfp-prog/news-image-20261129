#!/usr/bin/env python3
"""Draw the 29 Nov 2026 world-news front page as a 1024x1024 PNG.

Every word is drawn from the strings below (Pillow + DejaVu fonts); no
image model and no network are involved, so the text is exactly as written.
Run: python3 render.py  ->  writes entry.png in this directory.
"""
from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
BG = (247, 243, 235)      # newsprint
INK = (24, 24, 24)
FAINT = (74, 74, 74)
ACCENT = (146, 32, 32)    # deep red for kickers and rules
NAVY = (34, 62, 98)
SEA = (178, 205, 218)
LAND = (224, 210, 182)
RULE = (190, 183, 166)
MARGIN = 38

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit in width px."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(draw, x, y, text, font, width, fill, leading):
    """Draw wrapped text; returns the y just below the last line."""
    lines = fit_lines(draw, text, font, width)
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=font, fill=fill)
    return y + len(lines) * leading


def spaced_centre(draw, cx, y, text, font, fill, gap=4):
    """Letter-spaced text centred on cx."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    x = cx - (sum(widths) + gap * (len(text) - 1)) / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + gap


def hrule(draw, y, weight=2, colour=INK):
    draw.line([(MARGIN, y), (SIDE - MARGIN, y)], fill=colour, width=weight)


page = Image.new("RGB", (SIDE, SIDE), BG)
d = ImageDraw.Draw(page)

# ---------- masthead ----------
y = 20
spaced_centre(d, SIDE // 2, y, "THE WORLD IN ONE PAGE", f(F_SANS_B, 14), ACCENT, gap=5)
y += 24
d.text((SIDE // 2, y), "WORLD NEWS", font=f(F_SERIF_B, 74), fill=INK, anchor="ma")
y += 80
d.text((SIDE // 2, y), "SUNDAY  29 NOVEMBER 2026", font=f(F_SERIF, 21), fill=INK, anchor="ma")
y += 30
hrule(d, y, 2)
hrule(d, y + 5, 1)
y += 15

# ---------- lead story ----------
LEAD_TOP = y
kicker = "LEAD STORY  ·  RED SEA"
kf = f(F_SANS_B, 13)
kw = d.textlength(kicker, font=kf) + 20
d.rectangle([MARGIN, LEAD_TOP, MARGIN + kw, LEAD_TOP + 26], fill=ACCENT)
d.text((MARGIN + 10, LEAD_TOP + 5), kicker, font=kf, fill=(255, 255, 255))
headline = ("Houthis say they struck Jeddah port as "
            "Pakistan sends troops to Saudi Arabia")
hy = LEAD_TOP + 36
for i, line in enumerate(fit_lines(d, headline, f(F_SERIF_B, 37), SIDE - 2 * MARGIN)):
    d.text((MARGIN, hy + i * 44), line, font=f(F_SERIF_B, 37), fill=INK)
MAP_TOP = hy + 2 * 44 + 12
MAP_W, MAP_H = 372, 140
MAP_X = MARGIN
MAP_Y = MAP_TOP

# --- schematic map of the Red Sea (hand-drawn anchor) ---
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=SEA,
            outline=INK, width=2)
# Africa's east coast, left edge
d.polygon([(MAP_X, MAP_Y), (MAP_X + 92, MAP_Y), (MAP_X + 66, MAP_Y + 51),
           (MAP_X + 58, MAP_Y + 98), (MAP_X + 84, MAP_Y + MAP_H),
           (MAP_X, MAP_Y + MAP_H)], fill=LAND, outline=INK)
# Arabian peninsula, right side
d.polygon([(MAP_X + 150, MAP_Y), (MAP_X + MAP_W, MAP_Y),
           (MAP_X + MAP_W, MAP_Y + 80), (MAP_X + 318, MAP_Y + 125),
           (MAP_X + 246, MAP_Y + MAP_H), (MAP_X + 176, MAP_Y + 80),
           (MAP_X + 138, MAP_Y + 43)], fill=LAND, outline=INK)
# the Red Sea between them
d.polygon([(MAP_X + 92, MAP_Y + 2), (MAP_X + 150, MAP_Y + 2),
           (MAP_X + 138, MAP_Y + 43), (MAP_X + 176, MAP_Y + 80),
           (MAP_X + 158, MAP_Y + 98), (MAP_X + 84, MAP_Y + 98),
           (MAP_X + 58, MAP_Y + 51), (MAP_X + 66, MAP_Y + 25)],
          fill=(96, 140, 170))
d.text((MAP_X + 94, MAP_Y + 42), "RED", font=f(F_SANS_B, 11), fill=(255, 255, 255))
d.text((MAP_X + 94, MAP_Y + 55), "SEA", font=f(F_SANS_B, 11), fill=(255, 255, 255))
# Jeddah, Ras Isa, Riyadh
spots = [("JEDDAH", 212, 52, ACCENT, 1), ("RAS ISA", 176, 106, ACCENT, -1),
         ("RIYADH", 306, 55, INK, 1)]
for name, sx, sy, colour, side in spots:
    d.ellipse([MAP_X + sx - 5, MAP_Y + sy - 5, MAP_X + sx + 5, MAP_Y + sy + 5],
              fill=colour, outline=(255, 255, 255), width=1)
    if side > 0:
        d.text((MAP_X + sx + 9, MAP_Y + sy - 7), name, font=f(F_SANS_B, 11), fill=INK)
    else:
        d.text((MAP_X + sx + 10, MAP_Y + sy + 6), name, font=f(F_SANS_B, 11), fill=INK)
# dashed arrow: strike direction from Yemen toward Jeddah
for t in range(0, 9):
    ax = MAP_X + 186 + t * 3
    ay = MAP_Y + 100 - t * 5
    d.line([(ax, ay), (ax + 2, ay - 3)], fill=ACCENT, width=2)
d.text((MAP_X, MAP_Y + MAP_H + 6),
       "Schematic map — Jeddah, Ras Isa and Riyadh. Not to scale.",
       font=f(F_SERIF, 12), fill=FAINT)

lead_text = ("Yemen's Houthis said on Sunday they hit Jeddah port and Saudi "
             "military targets, after accusing Riyadh of striking "
             "the Yemeni port of Ras Isa. Pakistan said it would send "
             "troops to help defend Saudi Arabia under a defence pact.")
tx = MAP_X + MAP_W + 22
tw = SIDE - MARGIN - tx
block(d, tx, MAP_Y + 2, lead_text, f(F_SERIF, 18), tw, FAINT, 26)
d.text((tx, MAP_Y + 114), "RIYADH  ·  ISLAMABAD  ·  SANA'A",
       font=f(F_SANS_B, 12), fill=ACCENT)
y = MAP_Y + MAP_H + 18
hrule(d, y, 2)
y += 12

# ---------- Kunar toll band ----------
d.text((MARGIN, y + 4), "AFGHANISTAN", font=f(F_SANS_B, 12), fill=ACCENT)
fig = "10"
fig_w = d.textlength(fig, font=f(F_SERIF_B, 54))
d.text((MARGIN + 100, y - 6), fig, font=f(F_SERIF_B, 54), fill=ACCENT)
lx = MARGIN + 100 + fig_w + 12
d.text((lx, y + 2), "killed", font=f(F_SANS_B, 13), fill=INK)
d.text((lx, y + 22), "110 wounded", font=f(F_SANS_B, 13), fill=INK)
kx = lx + 132
kunar = ("Toll rises in Kunar school blast — most of the dead and wounded "
         "are children. The blast at Shagai Middle School came from a "
         "mining explosives depot beside the school, officials said.")
block(d, kx, y - 2, kunar, f(F_SERIF, 16), SIDE - MARGIN - kx, FAINT, 23)
y += 70
hrule(d, y, 1, RULE)
y += 12

# ---------- story grid: 3 columns x 2 rows ----------
stories = [
    ("JERUSALEM  ·  ISRAEL",
     "Netanyahu–Eisenkot unity talks collapse",
     "Likud–Yashar talks broke down on Sunday, days after Netanyahu's "
     "rotation offer."),
    ("WASHINGTON  ·  UNITED STATES",
     "Iran used Starlink in attacks on US forces",
     "The Post reported Iran used Starlink in attacks on US forces; "
     "SpaceX rejected the report."),
    ("UNITED STATES  ·  CYBER",
     "Hackers breach US Air Force Cloud One",
     "Hackers breached the Air Force's flagship cloud platform, three "
     "people told Reuters."),
    ("LOS ANGELES  ·  MUSIC",
     "Mike Love of the Beach Boys dies at 85",
     "The Beach Boys co-founder, who co-wrote \u201cCalifornia Girls\u201d, "
     "died on Sunday aged 85."),
    ("BERN  ·  SWITZERLAND",
     "Switzerland votes to ease arms exports",
     "Neutral Switzerland narrowly backed easing its arms export rules "
     "in a referendum."),
    ("MYANMAR  ·  CONFLICT",
     "Strikes kill dozens in Rakhine, Kayah",
     "Myanmar military strikes killed dozens in Rakhine and Kayah, "
     "residents said."),
]
col_w = (SIDE - 2 * MARGIN - 2 * 26) // 3
row_h = 108
for idx, (place, head, summ) in enumerate(stories):
    col, row = idx % 3, idx // 3
    x0 = MARGIN + col * (col_w + 26)
    y0 = y + row * row_h
    d.text((x0, y0), place, font=f(F_SANS_B, 11), fill=ACCENT)
    hh = y0 + 19
    lines = fit_lines(d, head, f(F_SERIF_B, 21), col_w)
    for i, line in enumerate(lines[:2]):
        d.text((x0, hh + i * 25), line, font=f(F_SERIF_B, 21), fill=INK)
    sh = hh + 2 * 25 + 3
    for i, line in enumerate(fit_lines(d, summ, f(F_SERIF, 13), col_w)[:2]):
        d.text((x0, sh + i * 18), line, font=f(F_SERIF, 13), fill=FAINT)
y = y + 2 * row_h + 2
hrule(d, y, 1, RULE)
y += 12

# ---------- by the numbers: bar chart of the day's reported tolls ----------
d.text((MARGIN, y), "BY THE NUMBERS — LIVES LOST, AS REPORTED ON 29 NOVEMBER",
       font=f(F_SANS_B, 13), fill=ACCENT)
y += 24
bars = [("Fuel tanker crash near Cairo", 31),
        ("School airstrike, Myanmar", 30),
        ("Coal miners shot, Balochistan", 11),
        ("School blast, Kunar", 10)]
bar_x0 = MARGIN + 268
bar_max = SIDE - MARGIN - 44 - bar_x0
for name, value in bars:
    d.text((MARGIN, y), name, font=f(F_SERIF, 15), fill=INK)
    bw = int(bar_max * value / 31)
    d.rectangle([bar_x0, y + 1, bar_x0 + bw, y + 15], fill=NAVY)
    d.text((bar_x0 + bw + 8, y), str(value), font=f(F_SANS_B, 14), fill=INK)
    y += 20
y += 4
hrule(d, y, 2)
y += 10

# ---------- also strip + footer ----------
d.text((MARGIN, y), "ALSO ON 29 NOVEMBER:", font=f(F_SANS_B, 13), fill=ACCENT)
also = ("OPEC+ fails to agree on its 2027 oil output policy  ·  About 1,700 "
        "migrants rescued off Crete; a record ~2,000 reach the Canary Islands "
        "in a day  ·  Bangladesh rescues 317 people from a Malaysia-bound boat  ·  "
        "Bondi Beach attack hero receives Australia's highest bravery award.")
y = block(d, MARGIN, y + 20, also, f(F_SERIF, 15), SIDE - 2 * MARGIN, INK, 20)
y += 6
hrule(d, y, 2)
hrule(d, y + 5, 1)
d.text((MARGIN, y + 12), "All events reported on Sunday 29 November 2026",
       font=f(F_SERIF, 13), fill=FAINT)
d.text((SIDE - MARGIN, y + 12), "One day · one image",
       font=f(F_SERIF, 13), fill=FAINT, anchor="ra")

print("final y:", y + 30, "of", SIDE)
page.save("entry.png", optimize=True)
print("saved entry.png")
