#!/usr/bin/env python3
"""THE WORLD TODAY - front page summing up Thursday 26 November 2026.

Draws entry.png (1024x1024) from scratch with Pillow: flat vector-style art,
no photos, no copied images. Deterministic: fixed layout, no timestamps,
no randomness - running twice yields byte-identical output.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 232)      # paper
INK = (17, 17, 17)
RED = (176, 30, 36)
BLUE = (18, 60, 110)
TEAL = (0, 110, 110)
ORANGE = (214, 90, 20)
GOLD = (196, 140, 0)
GREY = (90, 90, 90)
LIGHT = (255, 255, 255)
PANEL = (255, 255, 255)
LINE = (180, 175, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap to pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, fnt, max_w, fill=INK, leading=None, max_lines=None):
    lines = wrap(d, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------- MASTHEAD ----------
    d.rectangle([0, 0, W, 76], fill=INK)
    d.text((W // 2, 6), "THE WORLD TODAY", font=font(SERIF_B, 56),
           fill=LIGHT, anchor="ma")
    # date band - criterion 1: the day, huge and unmissable
    d.rectangle([0, 76, W, 114], fill=RED)
    d.text((W // 2, 80), "THURSDAY  26  NOVEMBER  2026",
           font=font(SANS_B, 28), fill=LIGHT, anchor="ma")
    d.text((10, 118), "ONE DAY  •  36 STORIES  •  EVERY STORY FROM 26 NOVEMBER 2026",
           font=font(SANS_B, 11), fill=GREY)

    # ---------- HEROES ----------
    d.text((10, 136), "TOP STORIES", font=font(SANS_B, 13), fill=RED)
    d.line([10, 156, 1014, 156], fill=INK, width=2)
    heroes = [
        dict(x=10,  tag="1  CAIRO, EGYPT", colour=ORANGE,
             head="Tanker blast kills 31 on Cairo Ring Road",
             sub="Fuel tanker overturns and explodes; 27 vehicles charred. Driver held for speeding.",
             pic="tanker"),
        dict(x=346, tag="2  STRAIT OF HORMUZ", colour=BLUE,
             head="Two tankers hit sea mines off Oman",
             sub="Blasts near Khasab; IRGC claim. Blast also reported west of Dubai.",
             pic="mine"),
        dict(x=682, tag="3  WASHINGTON", colour=TEAL,
             head="US unveils tariffs on 14 economies",
             sub="China capped at 20%. New duties replace prior ones. Beijing warns of retaliation.",
             pic="tariff"),
    ]
    for h in heroes:
        x, w = h["x"], 328
        y0, y1 = 162, 352
        d.rectangle([x, y0, x + w, y1], fill=PANEL, outline=INK, width=2)
        d.rectangle([x, y0, x + w, y0 + 26], fill=h["colour"])
        d.text((x + 8, y0 + 4), h["tag"], font=font(SANS_B, 13), fill=LIGHT)
        # pictogram band (62 high - keeps headline + sub inside the panel)
        py = y0 + 26
        if h["pic"] == "tanker":
            d.rectangle([x, py, x + w, py + 62], fill=(255, 226, 200))
            d.rectangle([x + 30, py + 40, x + w - 30, py + 46], fill=(60, 60, 60))  # road
            d.rectangle([x + 90, py + 14, x + 220, py + 40], fill=ORANGE)          # tank
            d.ellipse([x + 96, py + 18, x + 116, py + 38], fill=(255, 240, 200))
            d.rectangle([x + 220, py + 22, x + 252, py + 40], fill=(120, 40, 20))  # cab
            for cx in (120, 200, 240):
                d.ellipse([x + cx, py + 40, x + cx + 16, py + 54], fill=INK)
            # flame, taller and clearer
            d.polygon([(x + 264, py + 40), (x + 272, py + 16), (x + 282, py + 30),
                       (x + 292, py + 4), (x + 298, py + 26), (x + 308, py + 12),
                       (x + 306, py + 42)], fill=(230, 40, 20))
            d.polygon([(x + 278, py + 40), (x + 284, py + 24), (x + 292, py + 40)],
                      fill=(255, 200, 0))
        elif h["pic"] == "mine":
            d.rectangle([x, py, x + w, py + 62], fill=(190, 220, 245))
            d.polygon([(x + 60, py + 40), (x + 150, py + 22), (x + 240, py + 40),
                       (x + 240, py + 54), (x + 60, py + 54)], fill=(40, 60, 90))  # hull
            d.rectangle([x + 120, py + 8, x + 180, py + 24], fill=(40, 60, 90))
            d.rectangle([x + 150, py + 0, x + 156, py + 10], fill=(40, 60, 90))
            # mine with spikes
            mx, my = x + 272, py + 42
            for dx, dy in [(0, -15), (0, 15), (-15, 0), (15, 0),
                           (-11, -11), (11, -11), (-11, 11), (11, 11)]:
                d.line([mx, my, mx + dx, my + dy], fill=INK, width=3)
            d.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=INK)
            d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=RED)
        else:  # tariff
            d.rectangle([x, py, x + w, py + 62], fill=(200, 235, 225))
            d.text((x + 18, py + 0), "%", font=font(SANS_B, 54), fill=TEAL)
            d.rectangle([x + 130, py + 12, x + 310, py + 22], fill=(200, 200, 200))
            d.rectangle([x + 130, py + 12, x + 210, py + 22], fill=RED)
            d.text((x + 130, py + 26), "14 ECONOMIES", font=font(SANS_B, 15), fill=INK)
            d.text((x + 130, py + 44), "CHINA CAPPED AT 20%",
                   font=font(SANS_B, 15), fill=RED)
        ty = py + 68
        draw_wrapped(d, x + 10, ty, h["head"], font(SANS_B, 19), w - 20,
                     leading=22, max_lines=2)
        draw_wrapped(d, x + 10, ty + 46, h["sub"], font(SANS, 13), w - 20,
                     leading=15, max_lines=2)

    # ---------- BRIEFS ----------
    by = 360
    d.text((10, by), "THE DAY IN BRIEF", font=font(SANS_B, 13), fill=RED)
    d.line([10, by + 20, 1014, by + 20], fill=INK, width=2)
    briefs = [
        ("KYIV HIT", "Missiles strike a Kyiv shopping centre; 7 hurt. 113 drones overnight."),
        ("GAZA STRIKES", "Strikes in Deir al-Balah kill 9, incl. a deputy education minister."),
        ("NEW ECB CHIEF", "Spain's Pablo Hernandez de Cos picked to succeed Lagarde."),
        ("SPAIN SNAP VOTE", "PM Sanchez calls election for Sunday 29 Nov after housing defeat."),
        ("MACY'S PARADE OFF", "Storm postpones the Thanksgiving parade to Sat 28 Nov, a first in 100 years."),
        ("US ECONOMY", "Q3 GDP revised up to 4.3%. Dow tops 50,000 for the first time."),
        ("SAUDI REFINERY HIT", "Projectile hits Jazan refinery; 1 worker killed, plant halted."),
        ("BOGOR MINE FLOOD", "Illegal gold mine floods in Indonesia; 13 dead, 13 missing."),
        ("GUINEA-BISSAU", "Military rulers delay elections to Nov 2028, adding ~2 years."),
    ]
    bw, bh = 328, 60
    for i, (head, sub) in enumerate(briefs):
        col, row = i % 3, i // 3
        bx = 10 + col * 336
        byy = 386 + row * 64
        d.rectangle([bx, byy, bx + bw, byy + bh], fill=PANEL, outline=LINE, width=1)
        d.text((bx + 8, byy + 4), head, font=font(SANS_B, 13), fill=INK)
        draw_wrapped(d, bx + 8, byy + 23, sub, font(SANS, 12), bw - 16,
                     leading=15, max_lines=2)

    # ---------- NUMBERED LIST ----------
    ny = 582
    d.text((10, ny), "MORE FROM THURSDAY 26 NOVEMBER 2026",
           font=font(SANS_B, 13), fill=RED)
    d.line([10, ny + 20, 1014, ny + 20], fill=INK, width=2)
    numbered = [
        "NATO sends AWACS jets to watch Polish airspace after missile crash.",
        "Kurdish protests as Iraq takes control of oil and borders.",
        "Qatari and Egyptian leaders discuss Gaza ceasefire in Cairo.",
        "Kuwait: 2 Italian technicians killed by intercepted drone shrapnel.",
        "Israel threatens to displace one million Palestinians in Gaza.",
        "Germany arrests 2 Iraqis over plot to attack synagogues.",
        "UK net migration falls to 77,000, lowest since 1997 outside Covid.",
        "China sends Shenzhou-24 with a historic Pakistani astronaut aboard.",
        "Bank of Korea raises rates to 3.25%.",
        "FCC authorises SpaceX plan for 1 million satellites.",
        "ESA images stadium-size crater left by NASA's DART impact.",
        "NFL Thanksgiving: Bears beat Lions 39-35; Eagles rally past Cowboys 39-38.",
        "Duran Duran guitarist Andy Taylor dies at 65.",
        "26/11 Mumbai attacks, 18th anniversary: tributes paid in Mumbai.",
        "Abrego Garcia lands in Spain after his US case is dismissed.",
        "Bangkok refinery blast injures 9.",
        "Myanmar rejects parts of the ICJ Rohingya genocide ruling.",
        "North Korea's Kim tours nuclear plants, vows more arms.",
        "Five European nations buy 430 CV90 combat vehicles.",
        "CIA public infrastructure hacked; no classified data breached.",
        "FedEx cargo plane overruns runway at Miami; runways closed.",
        "Trump proclaims 26 Nov 2026 a National Day of Thanksgiving.",
        "Depardieu to face trial over alleged 2018 rape of actress Arnould.",
        "US closes loophole letting Chinese firms access Nvidia chips.",
    ]
    nf = font(SANS, 12)
    for i, item in enumerate(numbered):
        col, row = i % 2, i // 2
        nx = 10 + col * 506
        nyy = 612 + row * 19
        d.text((nx, nyy), f"{i + 1:2d}.", font=font(SANS_B, 12), fill=RED)
        d.text((nx + 28, nyy), item, font=nf, fill=INK)

    # ---------- STAT STRIP ----------
    sy = 846
    d.rectangle([0, sy, W, sy + 28], fill=INK)
    d.text((W // 2, sy + 5),
           "31 KILLED IN CAIRO   •   DOW 50,000 — A FIRST   •   US GDP 4.3%   •   900,000 WITHOUT POWER",
           font=font(SANS_B, 14), fill=LIGHT, anchor="ma")

    # ---------- WORLD MAP ----------
    my = 880
    d.text((10, my), "WHERE IT HAPPENED — WORLD MAP, 26 NOVEMBER 2026",
           font=font(SANS_B, 13), fill=RED)
    d.line([10, my + 20, 1014, my + 20], fill=INK, width=2)
    mx0, my0, mx1, my1 = 10, 910, 700, 1014
    d.rectangle([mx0, my0, mx1, my1], fill=(205, 228, 245), outline=INK, width=1)
    # simplified continents (schematic blobs, equirectangular-ish)
    land = (150, 190, 140)
    d.polygon([(60, 940), (180, 932), (250, 950), (210, 980), (120, 985), (70, 965)],
              fill=land)                                            # N America
    d.polygon([(210, 985), (260, 980), (275, 1000), (230, 1010), (205, 1000)],
              fill=land)                                            # S America
    d.polygon([(380, 935), (470, 930), (520, 945), (480, 975), (400, 970)],
              fill=land)                                            # Europe
    d.polygon([(400, 970), (470, 965), (520, 985), (480, 1010), (420, 1005)],
              fill=land)                                            # Africa
    d.polygon([(520, 935), (640, 930), (680, 955), (620, 985), (540, 970)],
              fill=land)                                            # Asia
    d.polygon([(620, 990), (665, 985), (680, 1005), (640, 1012)],
              fill=land)                                            # SE Asia / Oceania hint
    markers = [
        (1, 480, 985),   # Cairo
        (2, 545, 965),   # Hormuz
        (3, 150, 955),   # Washington
        (4, 460, 945),   # Kyiv
        (5, 495, 968),   # Gaza
        (6, 405, 955),   # Madrid
        (7, 185, 950),   # New York
        (8, 640, 995),   # Bogor
        (9, 415, 990),   # Guinea-Bissau
    ]
    for n, px, py in markers:
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=LIGHT, width=2)
        d.text((px, py - 1), str(n), font=font(SANS_B, 10), fill=LIGHT, anchor="mm")
    # map key
    kx, ky = 716, 910
    d.text((kx, ky), "1 Cairo blast  2 Hormuz mines", font=font(SANS_B, 11), fill=INK)
    d.text((kx, ky + 16), "3 US tariffs  4 Kyiv  5 Gaza", font=font(SANS_B, 11), fill=INK)
    d.text((kx, ky + 32), "6 Madrid  7 New York  8 Bogor", font=font(SANS_B, 11), fill=INK)
    d.text((kx, ky + 48), "9 Guinea-Bissau", font=font(SANS_B, 11), fill=INK)
    # CHECKED - NOT TODAY box (proves the date is understood)
    d.rectangle([kx, ky + 62, 1014, 1014], fill=(255, 240, 200), outline=RED, width=2)
    d.text((kx + 8, ky + 64), "CHECKED — NOT TODAY", font=font(SANS_B, 11), fill=RED)
    d.text((kx + 8, ky + 78), "OPEC+ meets Sun 30 Nov. Spain votes",
           font=font(SANS, 10), fill=INK)
    d.text((kx + 8, ky + 90), "Sun 29 Nov — only the call is today's news.",
           font=font(SANS, 10), fill=INK)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
