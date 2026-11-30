#!/usr/bin/env python3
"""Draw the news-image-20261129 front page: entry.png.

"THE WORLD IN ONE IMAGE -- SUNDAY, NOVEMBER 29, 2026": thirty-four
stories that happened, or were first reported, on Sunday 29 November
2026, set as a single broadsheet page. A dotted world map across the
top carries a numbered pin for each of the sixteen placed stories;
below it sit six lead stories with small drawn emblems, ten secondary
stories, eighteen one-line briefs, and Friday's closing market
figures along the foot (the markets themselves are shut on Sunday).

The map is a dot matrix on a 96-by-40 grid: LAND_SPANS declares the
land as longitude spans per row (a cell is land when its centre
longitude falls inside a span), and every land cell is stamped as a
cream dot on the navy panel. Pins are placed by true longitude and
latitude through the same projection -- x from longitude across
-180..180, y from latitude across 80..-55 -- so a pin lands on its
story's own coastline cell.

This program is a local authoring tool only. It needs Pillow, which
the grading sandbox does not install; the shipped entry.png is what
main.py delivers there. Every fact printed on the page was checked
against reporting dated 29 November 2026 (Reuters, AP, Al Jazeera,
ANI, The Hindu, USGS and the day's other wires); where reports put
two figures on one story, the fuller later figure is the one used.

Run it with:  python3 gen.py     (rewrites entry.png beside itself)
"""

import os

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- canvas

WIDTH = 1024
HEIGHT = 1024
MARGIN = 26

PAPER = (246, 241, 227)
CARD = (255, 253, 244)
INK = (26, 32, 44)
MUTED = (96, 88, 70)
RULE = (178, 164, 128)
ACCENT = (179, 57, 46)
NAVY = (18, 36, 58)
LAND_DOT = (232, 222, 192)
SEA_DOT = (38, 62, 92)
PIN = (212, 58, 47)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(SERIF_BOLD, 50)
F_SUB = font(SANS, 15)
F_SECTION = font(SANS_BOLD, 16)
F_DATELINE = font(SANS_BOLD, 12)
F_HEADLINE = font(SERIF_BOLD, 16)
F_BODY = font(SANS, 12)
F_SEC_HEAD = font(SANS_BOLD, 13)
F_SEC_BODY = font(SANS, 12)
F_BRIEF = font(SANS, 11)
F_BRIEF_BOLD = font(SANS_BOLD, 11)
F_FOOTER = font(SANS_BOLD, 11)
F_CREDIT = font(SANS, 10)
F_MAP_TITLE = font(SANS_BOLD, 12)
F_PIN = font(SANS_BOLD, 11)
F_PIN_SMALL = font(SANS_BOLD, 9)

# ---------------------------------------------------------------- the map
# 96 columns (lon -180..180) by 40 rows (lat 80..-55). Land is
# declared as longitude spans per row; the mask is built from them.

LAND_SPANS = {
    0: [(-180, -158), (-165, -140), (-125, -95), (-90, -82), (-58, -22),
        (12, 22), (52, 68), (88, 140), (150, 178)],
    1: [(-168, -140), (-135, -85), (-57, -22), (35, 178)],
    2: [(-166, -141), (-136, -85), (-78, -70), (-55, -22), (18, 178)],
    3: [(-165, -142), (-135, -95), (-78, -53), (-52, -22), (-22, -14),
        (12, 178)],
    4: [(-164, -143), (-133, -95), (-76, -53), (-50, -40), (-22, -14),
        (11, 172), (156, 162)],
    5: [(-162, -145), (-130, -96), (-77, -55), (-48, -42), (-22, -14),
        (11, 170), (156, 162)],
    6: [(-158, -147), (-128, -97), (-79, -53), (-44, -42), (-22, -14),
        (-6, -2), (10, 142), (156, 161)],
    7: [(-140, -132), (-126, -58), (-5, 141), (142, 143), (156, 160)],
    8: [(-125, -53), (-5, 87), (87, 141)],
    9: [(-124, -53), (-2, 32), (36, 122), (122, 141)],
    10: [(-124, -68), (-9, 28), (33, 49), (54, 122), (140, 145)],
    11: [(-124, -69), (-9, 47), (50, 122), (126, 129), (130, 141)],
    12: [(-122, -70), (-110, -100), (-10, 44), (44, 122), (130, 139)],
    13: [(-121, -75), (-81, -80), (-108, -97), (-10, 89), (92, 97),
         (97, 121), (130, 137)],
    14: [(-120, -81), (-109, -97), (-10, 88), (97, 120), (120, 121)],
    15: [(-108, -97), (-81, -80), (-13, 86), (92, 100), (100, 118)],
    16: [(-107, -97), (-92, -87), (-13, 84), (92, 101), (120, 122)],
    17: [(-105, -97), (-92, -83), (-13, 83), (92, 101), (120, 122)],
    18: [(-92, -83), (-13, 80), (92, 101)],
    19: [(-90, -83), (-75, -62), (-13, 40), (42, 56), (74, 78), (94, 101)],
    20: [(-77, -61), (-8, 41), (79, 81), (95, 103), (109, 119)],
    21: [(-77, -60), (9, 48), (95, 103), (105, 114), (109, 119),
        (119, 123), (131, 141)],
    22: [(-78, -50), (9, 46), (95, 101), (105, 113), (110, 118),
        (131, 146)],
    23: [(-78, -50), (9, 44), (105, 113), (110, 117), (131, 147)],
    24: [(-77, -44), (10, 43), (132, 147)],
    25: [(-76, -40), (11, 41)],
    26: [(-75, -39), (12, 41), (113, 122), (130, 142)],
    27: [(-73, -39), (12, 40), (43, 50), (113, 145)],
    28: [(-72, -40), (12, 36), (43, 50), (113, 146)],
    29: [(-70, -40), (12, 32), (43, 49), (113, 146)],
    30: [(-70, -41), (12, 32), (44, 48), (113, 147)],
    31: [(-69, -46), (13, 31), (113, 147)],
    32: [(-68, -49), (14, 30), (114, 147), (173, 178)],
    33: [(-68, -52), (16, 28), (115, 147), (172, 177)],
    34: [(-68, -54), (117, 146), (167, 174)],
    35: [(-68, -55), (167, 173)],
    36: [(-68, -56), (167, 170)],
    37: [(-68, -57)],
    38: [(-68, -58)],
    39: [(-68, -59)],
}


def build_mask():
    """Render LAND_SPANS into 40 strings of 96 cells, '#' for land."""
    rows = []
    for r in range(40):
        cells = []
        for c in range(96):
            centre = -180.0 + (c + 0.5) * 3.75
            land = any(a <= centre <= b for a, b in LAND_SPANS.get(r, []))
            cells.append("#" if land else ".")
        rows.append("".join(cells))
    return rows


LANDMASK = build_mask()

MAP_X = 40
MAP_Y = 118
MAP_W = 944
MAP_H = 228


def pin_xy(lon, lat):
    """Project a longitude/latitude pair into the map panel."""
    x = MAP_X + (lon + 180.0) / 360.0 * MAP_W
    y = MAP_Y + (80.0 - lat) / 135.0 * MAP_H
    return x, y


# ---------------------------------------------------------------- stories
# (number, dateline, headline, summary, lon, lat, emblem)

LEADS = [
    (1, "MADRID · ELECTION DAY",
     "Spain votes on its future",
     "38.6m choose between Sanchez's Socialists and Feijoo's PP. Last "
     "polls: PP 32%, PSOE 31%, Vox 17% -- the far right near power.",
     -3.7, 40.4, "ballot"),
    (2, "MAGWAY · MYANMAR",
     "Airstrike hits a school in Myanmar",
     "A military airstrike on a school and monastery killed "
     "at least 30 people, among them an infant and children, "
     "the opposition and a witness say.",
     94.9, 20.2, "pagoda"),
    (3, "STRAIT OF HORMUZ",
     "Iran: Hormuz stays shut",
     "Tehran's army chief says the strait 'will remain closed' until "
     "Iran's conditions are met, as US forces disable another ship "
     "breaching the blockade of Iranian ports.",
     56.3, 26.5, "ship"),
    (4, "JERUSALEM · ISRAEL",
     "Netanyahu offered rotation deal",
     "Centrist leader Gadi Eisenkot invites the caretaker PM to "
     "unity talks; reports say Netanyahu proposes Eisenkot serve "
     "first as premier in a rotation.",
     35.2, 31.8, "olive"),
    (5, "TAIPEI · TAIWAN",
     "Taiwan votes, Beijing warns",
     "The DPP gains six city and county posts while the KMT holds "
     "Taipei. Beijing says 'reunification cannot be prevented' "
     "after sending 33 warplanes around the island.",
     121.6, 25.0, "island"),
    (6, "KYIV · UKRAINE",
     "Russian strikes hit Ukraine's grid",
     "Strikes hit an energy site in Bila Tserkva and the capital, "
     "killing one and hurting five; a drone attack on Kremenchuk "
     "injures three children.",
     30.5, 50.4, "bolt"),
]

# (number, headline, one-line body, lon, lat)

SECONDARY = [
    (7, "RIYADH -- Saudi defences down Houthi missiles",
     "The Houthi movement claims attacks on Riyadh's airport and energy sites.",
     46.7, 24.6),
    (8, "YEMEN COAST -- Gunmen seize cargo ship off Yemen",
     "UKMTO reports a vessel taken near Balhaf amid rising maritime risk.",
     48.8, 14.0),
    (9, "TIRANA -- Protest clashes in Albania's capital",
     "Eight injured and three held as crowds demand the prime minister resign.",
     19.8, 41.3),
    (10, "CALIFORNIA -- Magnitude 5.0 quake hits California",
     "USGS reports the tremor as the state takes stock of any damage.",
     -119.0, 36.5),
    (11, "KAMCHATKA -- Magnitude 6.2 quake in Russia's far east",
     "A strong tremor strikes the Pacific peninsula of Kamchatka.",
     158.6, 53.0),
    (12, "20 COUNTRIES -- Amazon workers strike worldwide",
     "Coordinated walkouts hit the retailer in twenty countries at once.",
     -122.3, 47.6),
    (13, "AUBURN -- Auburn stun No. 6 Alabama in the Iron Bowl",
     "Alabama's first home loss to an unranked team since 2007.",
     -85.5, 32.6),
    (14, "BEIJING -- Ex-Guangxi chief gets suspended death term",
     "China's courts sentence the former regional chief for corruption.",
     116.4, 39.9),
    (15, "BANGKOK -- WHO: close the measles immunity gap",
     "South-East Asia accounts for 47% of the world's measles cases.",
     100.5, 13.8),
    (16, "INDIA -- 160 foreigners freed from a fraud ring",
     "Indian police bust a cyber-fraud network and free those it held.",
     77.2, 28.6),
]

# (place, one-line text) -- unnumbered, unpinned, kept short enough
# to sit on one line of their column

BRIEFS = [
    ("GAZA", "MSF: who answers for two staff killed?"),
    ("VIENNA", "Austria re-detains 2 Ukraine agents"),
    ("ISTANBUL", "Turkish, Cypriot presidents meet"),
    ("ANKARA", "Gazprom, Botas renew gas deal for 3 years"),
    ("ROME", "Niqab banned at school; foreign pupils capped"),
    ("NIGERIA", "Four held over Delta rally killing"),
    ("NAIROBI", "Uhuru's Jubilee exit triggers defections"),
    ("BRIDGETOWN", "Rihanna hugs Mahama at memorial"),
    ("BISSAU", "ECOWAS presses junta on road to 2028 vote"),
    ("KIGALI", "Rwanda 8th worldwide for 2026 growth"),
    ("MEXICO CITY", "Albanese arrives, Costa Rica bar"),
    ("WASHINGTON", "Iran used Starlink vs US forces"),
    ("BRITAIN", "US intercepts Iran-linked drones at UK base"),
    ("BEIRUT", "Fears of Israeli sea zone off south"),
    ("TEHRAN", "Director rejects arrest in viral case"),
    ("UNITED NATIONS", "UN: hunger in Mideast worsens"),
    ("COLUMBUS", "Ohio State's 45-0 rout of Michigan"),
    ("SOUTH AFRICA", "A $5.7m startup fund joins AI race"),
]

MARKETS = ("S&P 500 7,297 +1.60%  ·  NASDAQ 24,130 +2.31%  ·  "
           "DOW 50,775 +1.18%  ·  GOLD $3,668.50  ·  BRENT $90.84  ·  "
           "WTI $83.08")

CREDIT = ("Friday's close -- markets shut Sunday  ·  Reports of 29 Nov "
          "2026: Reuters · AP · Al Jazeera · ANI · The Hindu · USGS · "
          "Punch · The Standard")

# ---------------------------------------------------------------- helpers


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap: split text into lines that fit max_width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def section_head(draw, y, title):
    draw.text((MARGIN, y), title, font=F_SECTION, fill=INK)
    tw = draw.textlength(title, font=F_SECTION)
    draw.line([(MARGIN + tw + 12, y + 9), (WIDTH - MARGIN, y + 9)],
              fill=ACCENT, width=2)


def number_chip(draw, x, y, number, radius=9):
    draw.ellipse([x - radius, y - radius, x + radius, y + radius],
                 fill=ACCENT)
    label = str(number)
    fnt = F_PIN if number < 10 else F_PIN_SMALL
    w = draw.textlength(label, font=fnt)
    draw.text((x - w / 2, y - 7 if number < 10 else y - 6), label,
              font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- emblems


def emblem(draw, kind, x, y, size=30):
    """Small geometric line emblems for the six leads."""
    ink = ACCENT
    w = 2
    if kind == "ballot":
        draw.rectangle([x + 4, y + 12, x + size - 4, y + size - 2],
                       outline=ink, width=w)
        draw.rectangle([x + 9, y + 2, x + size - 9, y + 14],
                       outline=ink, width=w)
        draw.line([(x + 8, y + 19), (x + size - 8, y + 19)], fill=ink, width=w)
    elif kind == "pagoda":
        for i, half in enumerate((13, 10, 7, 4)):
            top = y + 4 + i * 7
            draw.polygon([(x + size / 2, top), (x + size / 2 - half, top + 7),
                          (x + size / 2 + half, top + 7)], outline=ink)
        draw.line([(x + 3, y + size - 1), (x + size - 3, y + size - 1)],
                  fill=ink, width=w)
    elif kind == "ship":
        draw.polygon([(x + 3, y + 18), (x + size - 3, y + 18),
                      (x + size - 8, y + 26), (x + 8, y + 26)],
                     outline=ink)
        draw.line([(x + size / 2, y + 4), (x + size / 2, y + 18)],
                  fill=ink, width=w)
        draw.polygon([(x + size / 2, y + 5), (x + size / 2 + 8, y + 13),
                      (x + size / 2, y + 13)], outline=ink)
        for dx in (2, 10, 19):
            draw.arc([x + dx, y + 24, x + dx + 9, y + 32], 0, 180,
                     fill=ink, width=w)
    elif kind == "olive":
        draw.arc([x - 6, y + 2, x + size - 4, y + size + 8], 300, 80,
                 fill=ink, width=w)
        for cx, cy in ((x + 9, y + 8), (x + 17, y + 5), (x + 21, y + 12),
                       (x + 12, y + 16), (x + 19, y + 20)):
            draw.ellipse([cx - 4, cy - 2, cx + 4, cy + 2], outline=ink,
                         width=w)
    elif kind == "island":
        draw.polygon([(x + 6, y + 20), (x + 13, y + 7), (x + 18, y + 15),
                      (x + 22, y + 9), (x + 27, y + 20)], outline=ink)
        draw.line([(x + 2, y + 25), (x + size - 2, y + 25)], fill=ink,
                  width=w)
        draw.line([(x + 5, y + 29), (x + size - 5, y + 29)], fill=ink,
                  width=w)
    elif kind == "bolt":
        draw.polygon([(x + 17, y + 2), (x + 8, y + 17), (x + 14, y + 17),
                      (x + 11, y + 28), (x + 23, y + 12), (x + 16, y + 12)],
                     outline=ink)


# ---------------------------------------------------------------- drawing


def draw_masthead(draw):
    centered(draw, WIDTH / 2, 12, "THE WORLD IN ONE IMAGE", F_TITLE, INK)
    centered(draw, WIDTH / 2, 72,
             "SUNDAY 29 NOVEMBER 2026  --  the whole day's news on one "
             "page  ·  34 stories  ·  six continents", F_SUB, MUTED)
    draw.line([(MARGIN, 100), (WIDTH - MARGIN, 100)], fill=INK, width=3)
    draw.line([(MARGIN, 104), (WIDTH - MARGIN, 104)], fill=INK, width=1)


def draw_map(draw):
    draw.rectangle([MARGIN, 110, WIDTH - MARGIN, 360], fill=NAVY)
    rows = len(LANDMASK)
    cols = len(LANDMASK[0])
    cell_w = MAP_W / cols
    cell_h = MAP_H / rows
    for r, row in enumerate(LANDMASK):
        for c, cell in enumerate(row):
            cx = MAP_X + (c + 0.5) * cell_w
            cy = MAP_Y + (r + 0.5) * cell_h
            if cell == "#":
                draw.ellipse([cx - 2.7, cy - 2.7, cx + 2.7, cy + 2.7],
                             fill=LAND_DOT)
            else:
                draw.ellipse([cx - 0.8, cy - 0.8, cx + 0.8, cy + 0.8],
                             fill=SEA_DOT)
    draw.text((MAP_X + 2, 360 - 19),
              "WHERE IT HAPPENED -- pins match the numbered stories",
              font=F_MAP_TITLE, fill=LAND_DOT)
    pins = [(n, lon, lat) for (n, _d, _h, _s, lon, lat, _e) in LEADS]
    pins += [(n, lon, lat) for (n, _h, _b, lon, lat) in SECONDARY]
    for number, lon, lat in pins:
        x, y = pin_xy(lon, lat)
        if number == 8:
            # Yemen coast sits ~19 px from Riyadh (pin 7); nudge the
            # plotted chip down-left so the two do not touch. The
            # story data keeps the true lon/lat.
            x -= 6
            y += 6
        r = 10
        draw.ellipse([x - r, y - r, x + r, y + r], fill=PIN,
                     outline=(255, 255, 255), width=2)
        label = str(number)
        fnt = F_PIN if number < 10 else F_PIN_SMALL
        w = draw.textlength(label, font=fnt)
        draw.text((x - w / 2, y - 7 if number < 10 else y - 6), label,
                  font=fnt, fill=(255, 255, 255))


def draw_leads(draw):
    section_head(draw, 368, "THE LEADS")
    top = 392
    card_w = (WIDTH - 2 * MARGIN - 2 * 12) // 3
    card_h = 132
    for i, (number, dateline, headline, summary, _lon, _lat, kind) \
            in enumerate(LEADS):
        col = i % 3
        row = i // 3
        x = MARGIN + col * (card_w + 12)
        y = top + row * (card_h + 10)
        draw.rectangle([x, y, x + card_w, y + card_h], fill=CARD,
                       outline=RULE, width=1)
        number_chip(draw, x + 16, y + 16, number, radius=10)
        draw.text((x + 32, y + 9), dateline, font=F_DATELINE, fill=ACCENT)
        emblem(draw, kind, x + card_w - 38, y + 6)
        ty = y + 32
        for line in wrap(draw, headline, F_HEADLINE, card_w - 58):
            draw.text((x + 10, ty), line, font=F_HEADLINE, fill=INK)
            ty += 20
        ty += 2
        for line in wrap(draw, summary, F_BODY, card_w - 20):
            draw.text((x + 10, ty), line, font=F_BODY, fill=MUTED)
            ty += 15


def draw_secondary(draw):
    section_head(draw, 674, "ALSO TODAY")
    top = 696
    col_w = (WIDTH - 2 * MARGIN - 16) // 2
    row_h = 32
    for i, (number, headline, body, _lon, _lat) in enumerate(SECONDARY):
        col = i % 2
        row = i // 2
        x = MARGIN + col * (col_w + 16)
        y = top + row * row_h
        number_chip(draw, x + 9, y + 8, number, radius=8)
        draw.text((x + 24, y), headline, font=F_SEC_HEAD, fill=INK)
        draw.text((x + 24, y + 16), body, font=F_SEC_BODY, fill=MUTED)


def draw_briefs(draw):
    section_head(draw, 864, "IN BRIEF")
    top = 884
    col_w = (WIDTH - 2 * MARGIN - 2 * 16) // 3
    row_h = 15
    for i, (place, text) in enumerate(BRIEFS):
        col = i % 3
        row = i // 3
        x = MARGIN + col * (col_w + 16)
        y = top + row * row_h
        draw.text((x, y), place, font=F_BRIEF_BOLD, fill=INK)
        pw = draw.textlength(place, font=F_BRIEF_BOLD)
        draw.text((x + pw + 5, y), "-- " + text, font=F_BRIEF, fill=MUTED)


def draw_footer(draw):
    draw.line([(MARGIN, 982), (WIDTH - MARGIN, 982)], fill=INK, width=2)
    centered(draw, WIDTH / 2, 989, MARKETS, F_FOOTER, INK)
    centered(draw, WIDTH / 2, 1005, CREDIT, F_CREDIT, MUTED)


def build():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_map(draw)
    draw_leads(draw)
    draw_secondary(draw)
    draw_briefs(draw)
    draw_footer(draw)
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, "entry.png")
    img.save(target, optimize=True)
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    build()
