#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026.

A broadsheet: masthead, navy date band, one full-width lead story, a
two-by-two grid of four stories, a wide closing strip, and a footer.
Every story on the page happened, or was first reported, on 27 November
2026. The drawing is deterministic: same bytes on every run.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 250, 245)
INK = (17, 17, 17)
NAVY = (16, 36, 62)
RED = (160, 30, 34)
GREY = (90, 90, 90)
RULE = (180, 180, 172)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width pixels, word by word."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def ballot(draw, x, y, s, col):
    # A ballot box with a tick: the New Zealand count.
    draw.rectangle([x, y + s * 0.35, x + s, y + s], outline=col, width=4)
    draw.line([x + s * 0.15, y + s * 0.35, x + s * 0.85, y + s * 0.35],
              fill=col, width=4)
    draw.line([x + s * 0.25, y + s * 0.62, x + s * 0.45, y + s * 0.82,
               x + s * 0.78, y + s * 0.42], fill=col, width=5)


def burst(draw, x, y, s, col):
    # A blast star: the Gaza strikes.
    cx, cy = x + s / 2, y + s / 2
    for k in range(8):
        ang = k * 3.14159 / 4
        r1, r2 = s * 0.18, s * 0.5
        x1 = cx + r1 * math.cos(ang)
        y1 = cy + r1 * math.sin(ang)
        x2 = cx + r2 * math.cos(ang)
        y2 = cy + r2 * math.sin(ang)
        draw.line([x1, y1, x2, y2], fill=col, width=5)
    draw.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16],
                 fill=col)


def barred(draw, x, y, s, col):
    # A barred gate: entry denied in Costa Rica.
    draw.ellipse([x, y, x + s, y + s], outline=col, width=5)
    draw.line([x + s * 0.18, y + s * 0.82, x + s * 0.82, y + s * 0.18],
              fill=col, width=5)


def scales(draw, x, y, s, col):
    # Scales of justice: the Australian sanctions.
    draw.line([x + s / 2, y + s * 0.1, x + s / 2, y + s * 0.85], fill=col,
              width=4)
    draw.line([x + s * 0.1, y + s * 0.25, x + s * 0.9, y + s * 0.25],
              fill=col, width=4)
    for cx in (x + s * 0.14, x + s * 0.86):
        draw.line([cx, y + s * 0.25, cx, y + s * 0.5], fill=col, width=3)
        draw.polygon([(cx - s * 0.16, y + s * 0.5), (cx + s * 0.16, y + s * 0.5),
                      (cx, y + s * 0.68)], outline=col, width=3)
    draw.line([x + s * 0.3, y + s * 0.85, x + s * 0.7, y + s * 0.85],
              fill=col, width=4)


def house(draw, x, y, s, col):
    # A house under fire: Taiz.
    draw.polygon([(x + s * 0.08, y + s * 0.55), (x + s * 0.5, y + s * 0.2),
                  (x + s * 0.92, y + s * 0.55)], outline=col, width=4)
    draw.rectangle([x + s * 0.18, y + s * 0.55, x + s * 0.82, y + s * 0.92],
                   outline=col, width=4)
    pts = [(x + s * 0.38, y + s * 0.16), (x + s * 0.5, y),
           (x + s * 0.58, y + s * 0.14), (x + s * 0.68, y + s * 0.02),
           (x + s * 0.62, y + s * 0.2)]
    draw.line(pts, fill=col, width=4, joint="curve")


def ship(draw, x, y, s, col):
    # A tanker on waves: the Strait of Hormuz.
    draw.polygon([(x + s * 0.05, y + s * 0.45), (x + s * 0.95, y + s * 0.45),
                  (x + s * 0.8, y + s * 0.72), (x + s * 0.2, y + s * 0.72)],
                 outline=col, width=4)
    draw.rectangle([x + s * 0.25, y + s * 0.18, x + s * 0.45, y + s * 0.45],
                   outline=col, width=3)
    draw.rectangle([x + s * 0.55, y + s * 0.28, x + s * 0.72, y + s * 0.45],
                   outline=col, width=3)
    for i, wy in enumerate((0.82, 0.9)):
        xx = x + (s * 0.18 if i == 0 else 0)
        draw.arc([xx, y + s * wy, xx + s * 0.4, y + s * wy + s * 0.12],
                 180, 360, fill=col, width=3)


ICONS = {"ballot": ballot, "burst": burst, "barred": barred,
         "scales": scales, "house": house, "ship": ship}

LEAD = {
    "kicker": "WELLINGTON",
    "headline": "Hung parliament in New Zealand",
    "body": ("Luxon's coalition falls one seat short at 65 of 130. "
             "Opportunity's seven seats hold the balance."),
    "icon": "ballot",
}

GRID = [
    {"kicker": "GAZA",
     "headline": "Israel orders new Gaza evacuations",
     "body": ("Troops order Gaza City's Tuffah district to flee, and strikes "
              "hit Jabalia camp and Remal, leaving casualties."),
     "icon": "burst"},
    {"kicker": "SAN JOS\u00c9",
     "headline": "Costa Rica bars UN rights expert",
     "body": ("Costa Rica denies entry to UN rapporteur Francesca Albanese "
              "over alleged \u201cterrorist links\u201d. She was due an "
              "honorary doctorate."),
     "icon": "barred"},
    {"kicker": "CANBERRA",
     "headline": "Australia sanctions two over IRGC attacks",
     "body": ("Canberra imposes terror-finance sanctions on two men accused "
              "of antisemitic arson for Iran's Revolutionary Guard."),
     "icon": "scales"},
    {"kicker": "TAIZ",
     "headline": "Nine civilians hurt in Taiz shelling",
     "body": ("Houthi shelling and sniper fire hit homes in Taiz city and "
              "nearby villages, wounding nine civilians, among them four "
              "children."),
     "icon": "house"},
]

TAIL = {
    "kicker": "HORMUZ",
    "headline": "Iran MP vows to break US blockade",
    "body": ("Tehran says it has \u201cfull control\u201d of the Strait of Hormuz "
             "and will break the US naval blockade, as Gulf shipping stays "
             "disrupted."),
    "icon": "ship",
}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    title = font(SERIF_BOLD, 62)
    d.text((W / 2, 24), "THE WORLD IN ONE DAY", font=title, fill=INK,
           anchor="ma")
    d.line([40, 100, W - 40, 100], fill=INK, width=3)
    d.line([40, 106, W - 40, 106], fill=RED, width=2)

    # Navy date band.
    d.rectangle([40, 118, W - 40, 164], fill=NAVY)
    band = font(SANS_BOLD, 32)
    d.text((W / 2, 128), "FRIDAY  \u2022  27 NOVEMBER 2026", font=band,
           fill=(255, 255, 255), anchor="ma")

    # Lead story, full width.
    y = 182
    kick = font(SANS_BOLD, 24)
    head = font(SERIF_BOLD, 38)
    body = font(SANS, 25)
    d.text((40, y), LEAD["kicker"], font=kick, fill=RED)
    y += 34
    hlines = wrap(d, LEAD["headline"], head, 780)
    y = draw_lines(d, hlines, 40, y, head, INK, 48)
    lines = wrap(d, LEAD["body"], body, 760)
    draw_lines(d, lines, 40, y + 6, body, INK, 32)
    ICONS[LEAD["icon"]](d, 850, 206, 96, NAVY)
    d.line([40, 356, W - 40, 356], fill=RULE, width=2)

    # Two-by-two grid.
    gx = (40, 524)
    gy = (376, 582)
    cw, ch = 460, 186
    gkick = font(SANS_BOLD, 20)
    ghead = font(SERIF_BOLD, 29)
    gbody = font(SANS, 21)
    for i, story in enumerate(GRID):
        x = gx[i % 2]
        y = gy[i // 2]
        d.text((x, y), story["kicker"], font=gkick, fill=RED)
        ICONS[story["icon"]](d, x + cw - 52, y - 4, 48, NAVY)
        hlines = wrap(d, story["headline"], ghead, cw - 64)
        yy = draw_lines(d, hlines, x, y + 28, ghead, INK, 35)
        blines = wrap(d, story["body"], gbody, cw)
        draw_lines(d, blines, x, yy + 6, gbody, INK, 27)
        if i % 2 == 0:
            d.line([512, y + 4, 512, y + ch - 8], fill=RULE, width=1)
        if i < 2:
            d.line([40, 572, W - 40, 572], fill=RULE, width=1)
    d.line([40, 788, W - 40, 788], fill=RULE, width=2)

    # Closing strip.
    y = 802
    d.rectangle([40, y, W - 40, y + 130], outline=NAVY, width=3)
    d.text((64, y + 12), TAIL["kicker"], font=gkick, fill=RED)
    d.text((64, y + 40), TAIL["headline"], font=ghead, fill=INK)
    tlines = wrap(d, TAIL["body"], gbody, 800)
    draw_lines(d, tlines, 64, y + 76, gbody, INK, 25)
    ICONS[TAIL["icon"]](d, 884, y + 26, 72, NAVY)

    # Footer.
    foot = font(SANS, 19)
    d.text((W / 2, 950),
           "All six stories happened or were first reported on Friday "
           "27 November 2026.", font=foot, fill=GREY, anchor="ma")
    d.text((W / 2, 976), "make.fun  \u2022  news-image-20261127",
           font=foot, fill=GREY, anchor="ma")
    return img


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img = build()
    img.save(out, "PNG")
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
