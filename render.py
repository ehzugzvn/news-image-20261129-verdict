"""render.py — draws the VERDICT front page (1024x1024) for 29 Nov 2026.

Layout (top to bottom): giant date masthead, day-in-numbers strip, UTC
timeline strip, 2x2 leads with literal drawn scenes, TONIGHT strip of
scheduled evening events (no invented results), 10 illustrated tier-2
stories, HOW SURE legend, Real-Earth map with numbered pins + 27 briefs,
DATE CHECK strip. All facts from STORIES-R2.md / STORIES.md only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (26, 26, 26)
NAVY = (20, 38, 77)
RED = (164, 30, 34)
GOLD = (201, 162, 39)
TEAL = (14, 107, 107)
GREY = (90, 90, 90)
LIGHT = (232, 226, 210)
WHITE = (255, 255, 255)
TAGCOL = {"CONFIRMED": (14, 107, 107), "OFFICIAL": (20, 38, 77),
          "REPORTED": (120, 72, 0), "FORECAST": (90, 90, 90),
          "CLAIM": (164, 30, 34)}


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


F_SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
F_SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
F_SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(d, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK):
    d.text(xy, s, font=fnt, fill=fill)


def rrect(d, box, fill=None, outline=None, width=1, radius=6):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def tag_chip(d, x, y, tag):
    """Small coloured verification tag; returns width used."""
    f = F_SANS_B(10)
    w = int(d.textlength(tag, font=f)) + 12
    rrect(d, [x, y, x + w, y + 15], fill=TAGCOL.get(tag, GREY), radius=3)
    d.text((x + 6, y + 2), tag, font=f, fill=WHITE)
    return w


# ---------------- pictograms (44x44, drawn, one per tier-2 story) ----------
def pic_quake(d, x, y, c=NAVY):
    d.line([(x + 4, y + 30), (x + 14, y + 30), (x + 19, y + 12), (x + 24, y + 36),
            (x + 29, y + 20), (x + 34, y + 30), (x + 42, y + 30)], fill=c, width=3)
    d.line([(x + 4, y + 40), (x + 42, y + 40)], fill=c, width=2)


def pic_drone(d, x, y, c=NAVY):
    d.ellipse([x + 6, y + 6, x + 16, y + 16], outline=c, width=2)
    d.ellipse([x + 28, y + 6, x + 38, y + 16], outline=c, width=2)
    d.ellipse([x + 6, y + 28, x + 16, y + 38], outline=c, width=2)
    d.ellipse([x + 28, y + 28, x + 38, y + 38], outline=c, width=2)
    d.rectangle([x + 16, y + 16, x + 28, y + 28], fill=c)


def pic_guitar(d, x, y, c=NAVY):
    d.ellipse([x + 10, y + 22, x + 30, y + 42], outline=c, width=3)
    d.ellipse([x + 18, y + 30, x + 24, y + 36], outline=c, width=2)
    d.line([(x + 28, y + 22), (x + 40, y + 6)], fill=c, width=4)
    d.line([(x + 34, y + 4), (x + 40, y + 10)], fill=c, width=2)


def pic_crowd(d, x, y, c=NAVY):
    for cx, cy, r in [(12, 16, 5), (22, 12, 5), (32, 16, 5), (17, 26, 5), (27, 26, 5)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)
        d.arc([x + cx - r - 1, y + cy + r - 1, x + cx + r + 1, y + cy + r + 10],
              0, 180, fill=c, width=3)


def pic_ballot(d, x, y, c=NAVY):
    d.rectangle([x + 8, y + 6, x + 36, y + 38], outline=c, width=2)
    d.line([(x + 12, y + 14), (x + 32, y + 14)], fill=c, width=2)
    d.line([(x + 12, y + 21), (x + 32, y + 21)], fill=c, width=2)
    d.line([(x + 12, y + 28), (x + 20, y + 36)], fill=RED, width=3)
    d.line([(x + 20, y + 36), (x + 32, y + 22)], fill=RED, width=3)


def pic_rain(d, x, y, c=NAVY):
    d.ellipse([x + 8, y + 8, x + 24, y + 22], fill=c)
    d.ellipse([x + 20, y + 8, x + 36, y + 22], fill=c)
    d.rectangle([x + 8, y + 15, x + 36, y + 22], fill=c)
    for dx in (12, 22, 32):
        d.line([(x + dx, y + 28), (x + dx - 3, y + 38)], fill=(60, 120, 180), width=3)


def pic_rocket(d, x, y, c=NAVY):
    d.polygon([(x + 22, y + 4), (x + 30, y + 18), (x + 30, y + 30), (x + 22, y + 38),
               (x + 14, y + 30), (x + 14, y + 18)], fill=c)
    d.ellipse([x + 19, y + 18, x + 25, y + 24], fill=WHITE)
    d.polygon([(x + 14, y + 30), (x + 8, y + 40), (x + 14, y + 36)], fill=RED)
    d.polygon([(x + 30, y + 30), (x + 36, y + 40), (x + 30, y + 36)], fill=RED)
    d.polygon([(x + 19, y + 38), (x + 22, y + 43), (x + 25, y + 38)], fill=GOLD)


def pic_lock(d, x, y, c=NAVY):
    d.arc([x + 14, y + 6, x + 30, y + 24], 180, 360, fill=c, width=3)
    d.rectangle([x + 10, y + 20, x + 34, y + 38], fill=c)
    d.ellipse([x + 19, y + 25, x + 25, y + 31], fill=WHITE)
    d.line([(x + 22, y + 30), (x + 22, y + 35)], fill=WHITE, width=2)


def pic_crown(d, x, y, c=NAVY):
    d.polygon([(x + 6, y + 32), (x + 6, y + 14), (x + 15, y + 24), (x + 22, y + 8),
               (x + 29, y + 24), (x + 38, y + 14), (x + 38, y + 32)], fill=GOLD,
              outline=c)
    d.rectangle([x + 6, y + 34, x + 38, y + 38], fill=c)


def pic_box(d, x, y, c=NAVY):
    d.rectangle([x + 8, y + 22, x + 36, y + 38], outline=c, width=2)
    d.polygon([(x + 6, y + 22), (x + 22, y + 10), (x + 38, y + 22)], outline=c, width=2)
    d.line([(x + 14, y + 28), (x + 20, y + 34)], fill=RED, width=3)
    d.line([(x + 20, y + 34), (x + 30, y + 22)], fill=RED, width=3)


PICS = [pic_quake, pic_drone, pic_guitar, pic_crowd, pic_ballot,
        pic_rain, pic_rocket, pic_lock, pic_crown, pic_box]


# ---------------- lead illustrations (148x131 panels, drawn scenes) ---------
def lead_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 244, 214))
    d.rectangle([x, y, x + w, y + 26], fill=RED)
    d.rectangle([x, y + 26, x + w, y + h - 26], fill=(252, 201, 0))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=RED)
    d.rectangle([x + 34, y + 52, x + w - 34, y + h - 12], fill=(70, 60, 50))
    d.rectangle([x + 44, y + 40, x + w - 44, y + 52], fill=(70, 60, 50))
    d.text((x + 52, y + 62), "VOTA", font=F_SANS_B(22), fill=WHITE)
    d.text((x + 8, y + h - 24), "350 SEATS", font=F_SANS_B(13), fill=WHITE)


def lead_swiss(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=RED)
    d.rectangle([x + w // 2 - 10, y + 14, x + w // 2 + 10, y + 66], fill=WHITE)
    d.rectangle([x + 18, y + 30, x + w - 18, y + 50], fill=WHITE)
    d.rectangle([x + 8, y + 76, x + w - 8, y + h - 8], fill=WHITE)
    d.text((x + 16, y + 80), "4 QUESTIONS", font=F_SANS_B(14), fill=RED)
    d.text((x + 16, y + 98), "YES / NO x4", font=F_SANS_B(11), fill=GREY)


def lead_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 235, 245))
    d.text((x + 10, y + 8), "FINAL COUNT", font=F_SANS_B(14), fill=NAVY)
    d.rectangle([x + 14, y + 34, x + 44, y + h - 30], fill=(0, 90, 160))
    d.rectangle([x + 54, y + 44, x + 84, y + h - 30], fill=(20, 140, 90))
    d.rectangle([x + 94, y + 78, x + 124, y + h - 30], fill=GREY)
    d.text((x + 20, y + h - 28), "11", font=F_SANS_B(15), fill=NAVY)
    d.text((x + 60, y + h - 28), "10", font=F_SANS_B(15), fill=NAVY)
    d.text((x + 100, y + h - 28), "1", font=F_SANS_B(15), fill=GREY)


def lead_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    d.ellipse([x + 28, y + 18, x + 52, y + 42], fill=NAVY)
    d.rectangle([x + 22, y + 42, x + 58, y + 78], fill=NAVY)
    d.ellipse([x + 96, y + 18, x + 120, y + 42], fill=TEAL)
    d.rectangle([x + 90, y + 42, x + 126, y + 78], fill=TEAL)
    d.rectangle([x + 58, y + 62, x + 90, y + 78], fill=(120, 90, 60))
    d.rectangle([x + 62, y + 44, x + 86, y + 60], fill=WHITE, outline=INK)
    d.text((x + 64, y + 47), "DEAL?", font=F_SANS_B(10), fill=INK)
    d.text((x + 10, y + h - 20), "KIRYA HQ, TEL AVIV", font=F_SANS_B(11), fill=INK)


LEAD_ART = [lead_spain, lead_swiss, lead_taiwan, lead_israel]


# ---------------- content (verified in STORIES-R2.md / STORIES.md) -----------
LEADS = [
    ("SPAIN VOTES", "CONFIRMED — Reuters",
     "38,616,949 vote in a snap election; 350 seats, 176 for a majority. "
     "PP ~32%, PSOE ~31%, Vox ~17%. PP+Vox projected 186–199 seats. "
     "Polls 09:00–20:00 CET; results briefing 22:30 CET."),
    ("SWITZERLAND DECIDES", "CONFIRMED — swissinfo",
     "Four referendums: VAT 8.1→8.5% to fund a 13th pension; fireworks "
     "curbs; married-couples tax; arms exports. Polls closed 12:00 CET; "
     "results due this evening."),
    ("TAIWAN COUNTS", "CONFIRMED — CEC / Focus Taiwan",
     "Final count published Sunday: KMT 11 of 22 mayor posts, DPP 10, "
     "independent 1. Taipei: Chiang 781,312 (53.7%). Nuclear referendum "
     "passes: 7,434,677 YES (62%)."),
    ("ISRAEL TALKS", "CONFIRMED — Al Jazeera / CNN",
     "Netanyahu and Eisenkot met Sunday morning at Kirya HQ, Tel Aviv. "
     "Offer: Eisenkot PM first in rotation. He gave Likud 24 hours to "
     "prove it is serious. 67 MKs back him; mandate ends 6 Dec."),
]

TONIGHT = [
    ("DAVIS CUP FINAL", "Italy v Spain, Bologna, 15:00 CET"),
    ("QATAR GP", "Lusail, 19:00 local — Russell on pole 1:21.695"),
    ("ARSENAL v MAN CITY", "Emirates, 16:30 GMT — title showdown"),
    ("SPAIN RESULT", "First results ~20:00 UTC; briefing 22:30 CET"),
]

TIER2 = [
    ("KAMCHATKA M6.7", "CONFIRMED", "USGS",
     "01:15 local Sun, 188 km deep; no damage, no tsunami"),
    ("UKRAINE DRONES", "OFFICIAL / CLAIM", "Ukrinform / AP",
     "140 launched overnight, 101 downed; Russia claims 1,017"),
    ("MIKE LOVE DIES", "CONFIRMED", "Reuters",
     "Beach Boys co-founder, 85; died Sat, announced Sun"),
    ("TBILISI RALLY", "REPORTED", "AFP / Euronews",
     "Tens of thousands Sat night, 2nd year of EU protests"),
    ("ECUADOR VOTES", "CONFIRMED", "CNE / El Universo",
     "13.8m elect 222 mayors; polls 07:00–17:00 local"),
    ("PIURA FLOODS", "REPORTED", "Euronews / Al Jazeera",
     "Record 143mm rain; 400 rescued, ~2,000 families hit"),
    ("CYGNUS LAUNCH", "OFFICIAL", "NASA",
     "Falcon 9, 15:47 UTC; ~5,000 kg cargo to the ISS"),
    ("DWP STILL OFFLINE", "CONFIRMED", "Reuters",
     "UK pensions dept down 48h+ after cyberattack"),
    ("HARRY REVEAL", "REPORTED", "Sun on Sunday / BBC",
     "Met Charles alone at Balmoral 17 Oct; revealed Sun"),
    ("VICTORIA COUNT", "CONFIRMED", "ABC",
     "Coalition landslide; Jess Wilson, 36, to be premier"),
]

BRIEFS = [
    "Spain: turnout due 14:30, 18:30 CET",
    "Spain: 2.6m abroad; 1.6m first-timers",
    "Spain: 100,727 staff; 61,033 stations",
    "PP+Vox win: far right back in power",
    "Sánchez: last centre-left leaders in EU",
    "Swiss VAT rise funds 13th pension",
    "UK: better support for terror victims",
    "UK: plea to vaccinate children vs flu",
    "UK: cold November ends; warm-up coming",
    "Tasoulas in Istanbul; Halki visit due",
    "Myanmar toll 60+ over 26–28 Nov",
    "Kunar blast: 10 killed, 110 wounded",
    "LA quake M5.0 Sat; 40+ aftershocks",
    "MSF funerals in Gaza after Fri strike",
    "Israel: 67 MKs back Eisenkot, 46 PM",
    "Eisenkot deals with YB + Democrats",
    "Golan rejects the unity proposal",
    "Likud 27 seats, Yashar 21 (27 Oct)",
    "Italy unbeaten 1,172 days; 4th title?",
    "Alcaraz chases first Davis Cup title",
    "Qatar GP: Norris P3, Piastri P4",
    "Arsenal can go nine points clear",
    "Kerala Congress tensions reach Gandhi",
    "Taiwan: DPP flips Taichung + five",
    "Taiwan councillors: KMT 341, DPP 309",
    "Ecuador: 29 polling sites moved",
    "Cygnus ISS capture Tue 1 Dec",
]
assert len(BRIEFS) == 27
assert len(LEADS) + len(TIER2) + len(BRIEFS) == 41

NUMBERS = ("38,616,949 Spain voters  ·  176 majority seats  ·  7,434,677 "
           "Taiwan YES  ·  140/101 drones  ·  M6.7 Kamchatka  ·  143mm Piura  ·  "
           "13.8m Ecuador voters")
TIMELINE = ("UTC  00:21 Taiwan count  ·  07:30 Ukraine tally  ·  08:00 Spain "
            "polls open  ·  11:00 Swiss polls close  ·  14:00 Davis Cup  ·  "
            "15:47 Cygnus  ·  16:00 Qatar GP  ·  16:30 Arsenal–City  ·  "
            "19:00 Spain polls close")

# lon/lat pins: leads (letters) + tier-2 (numbers 1-10)
PINS = [("S", -3.7, 40.4), ("CH", 7.4, 46.9), ("TW", 121.6, 25.0),
        ("IL", 34.8, 32.1),
        ("1", 158.5, 53.0), ("2", 30.5, 50.4), ("3", -118.0, 34.0),
        ("4", 44.8, 41.7), ("5", -78.5, -0.2), ("6", -80.6, -5.2),
        ("7", -80.6, 28.4), ("8", -0.1, 51.5), ("9", -3.2, 57.0),
        ("10", 145.0, -37.8)]


def draw_map(d, x, y, w, h):
    from world_land import LAND
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238),
                outline=NAVY, width=2)
    lat_top, lat_bot = 85.0, -60.0

    def proj(lon, lat):
        return (x + (lon + 180.0) / 360.0 * w,
                y + (lat_top - lat) / (lat_top - lat_bot) * h)

    for poly in LAND:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 190, 168), outline=(120, 112, 90))
    for label, lon, lat in PINS:
        px, py = proj(lon, lat)
        lead = len(label) > 1 and not label.isdigit()
        r = 10 if label in ("CH", "TW", "IL") else 9
        col = RED if lead else NAVY
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=WHITE, width=1)
        f = F_SANS_B(8 if len(label) > 1 else 10)
        tw = d.textlength(label, font=f)
        d.text((px - tw / 2, py - 6 if len(label) == 1 else py - 5),
               label, font=f, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead: date is the LARGEST element -------------------------
    d.rectangle([0, 0, W, 8], fill=RED)
    text(d, (16, 14), "SUNDAY 29 NOVEMBER 2026", F_SERIF_B(52), NAVY)
    text(d, (16, 72), "41 dated stories, 9 regions — Spain votes, Switzerland decides, "
                      "Taiwan counts, Israel talks", F_SANS_B(19), INK)
    text(d, (16, 96), "IBERIA  ·  CENTRAL EUROPE  ·  BRITISH ISLES  ·  EASTERN EUROPE  ·  "
                      "CAUCASUS  ·  MIDDLE EAST  ·  ASIA  ·  OCEANIA  ·  AMERICAS",
         F_SANS_B(11), GREY)

    # ---- day in numbers -------------------------------------------------
    d.rectangle([0, 112, W, 144], fill=NAVY)
    text(d, (16, 121), NUMBERS, F_SANS_B(13), WHITE)

    # ---- UTC timeline ---------------------------------------------------
    d.rectangle([0, 144, W, 166], fill=LIGHT)
    text(d, (16, 149), TIMELINE, F_SANS(11), INK)
    d.line([(0, 166), (W, 166)], fill=NAVY, width=2)

    # ---- leads 2x2 ------------------------------------------------------
    y0 = 168
    for i, (head, src, body) in enumerate(LEADS):
        cx = (i % 2) * 512
        cy = y0 + (i // 2) * 131
        d.rectangle([cx, cy, cx + 512, cy + 131], outline=GREY, width=1)
        LEAD_ART[i](d, cx + 6, cy + 6, 148, 119)
        tx = cx + 162
        text(d, (tx, cy + 6), head, F_SANS_B(19), RED)
        chip_w = tag_chip(d, tx, cy + 30, src.split(" — ")[0])
        src_only = src.split(" — ", 1)[1] if " — " in src else src
        text(d, (tx + chip_w + 6, cy + 31), src_only, F_SANS(10), GREY)
        lines = wrap(d, body, F_SANS(13), 512 - 162 - 10)
        yy = cy + 50
        for ln in lines[:4]:
            text(d, (tx, yy), ln, F_SANS(13), INK)
            yy += 16

    # ---- TONIGHT strip --------------------------------------------------
    ty = 430
    d.rectangle([0, ty, W, ty + 20], fill=RED)
    text(d, (16, ty + 3), "TONIGHT — STILL TO COME  ·  NO RESULTS YET",
         F_SANS_B(13), WHITE)
    for i, (head, line) in enumerate(TONIGHT):
        cx = i * 256
        d.rectangle([cx, ty + 20, cx + 256, ty + 56], outline=GREY, width=1,
                    fill=(255, 251, 240))
        text(d, (cx + 8, ty + 24), head, F_SANS_B(13), NAVY)
        for j, ln in enumerate(wrap(d, line, F_SANS(11), 240)):
            text(d, (cx + 8, ty + 40 + j * 13), ln, F_SANS(11), INK)

    # ---- tier-2: 10 illustrated ----------------------------------------
    ty2 = 486
    for i, (head, tag, src, line) in enumerate(TIER2):
        cx = (i % 2) * 512
        cy = ty2 + (i // 2) * 50
        d.rectangle([cx, cy, cx + 512, cy + 50], outline=GREY, width=1)
        d.text((cx + 6, cy + 4), str(i + 1), font=F_SANS_B(13), fill=RED)
        PICS[i](d, cx + 24, cy + 3, NAVY)
        tx = cx + 74
        text(d, (tx, cy + 4), head, F_SANS_B(14), INK)
        text(d, (tx, cy + 22), line, F_SANS(12), INK)
        text(d, (tx, cy + 36), tag + " — " + src, F_SANS_B(9), TAGCOL.get(
            tag.split(" / ")[0], GREY))

    # ---- HOW SURE legend ------------------------------------------------
    ly = 736
    d.rectangle([0, ly, W, ly + 24], fill=LIGHT)
    text(d, (16, ly + 5),
         "HOW SURE:  CONFIRMED = verified by a primary source  ·  OFFICIAL = "
         "government / agency statement  ·  REPORTED = press report  ·  "
         "CLAIM = one side's claim, unverified",
         F_SANS_B(10), INK)

    # ---- map + briefs ---------------------------------------------------
    by = 760
    text(d, (16, by + 2), "WHERE IT HAPPENED", F_SANS_B(13), NAVY)
    text(d, (324, by + 2), "MORE OF THE DAY — 27 BRIEFS", F_SANS_B(13), NAVY)
    draw_map(d, 8, by + 20, 300, 182)
    text(d, (8, by + 204), "S Spain · CH Switzerland · TW Taiwan · IL Israel",
         F_SANS(10), GREY)
    text(d, (8, by + 218), "1–10 = tier-2 stories, numbered on the page",
         F_SANS(10), GREY)
    for r in range(9):
        for c in range(3):
            idx = r * 3 + c
            bx = 324 + c * 232
            byy = by + 20 + r * 20
            d.text((bx, byy), "▪ " + BRIEFS[idx], font=F_SANS(11), fill=INK)

    # ---- DATE CHECK -----------------------------------------------------
    dy = 962
    d.rectangle([0, dy, W, H], fill=NAVY)
    text(d, (16, dy + 5), "DATE CHECK — NOT 29 NOVEMBER NEWS:",
         F_SANS_B(12), GOLD)
    text(d, (16, dy + 22),
         "Hormuz mine claims — latest Fri 27 Nov  ·  Kyiv bridges “hit” — 20 Nov  ·  "
         "Trump–Putin post — 26 Nov  ·  US Q3 GDP 4.3% — 25 Nov",
         F_SANS(11), WHITE)
    text(d, (16, dy + 39),
         "Macy’s parade — Sat 28 Nov  ·  Taiwan vote itself — Sat 28 Nov (only the "
         "COUNT is Sunday’s)  ·  Victoria vote — Sat 28 Nov  ·  Mike Love died Sat eve",
         F_SANS(11), WHITE)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
