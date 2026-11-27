#!/usr/bin/env python3
"""Draw a one-page newspaper front page summing up the world news of
Friday 27 November 2026. Deterministic: same input, same bytes out.
Render with: python3 draw.py  (writes entry.png next to this file)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
GREY = (90, 88, 80)
RED = (163, 22, 33)
SEA = (46, 95, 122)
SKY = (223, 233, 238)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, lh, color=INK):
    """Draw wrapped paragraph; returns y after last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += lh
    return y


def rule(draw, x0, x1, y, w=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(15), fill=color)
    return y + 22


def story(draw, x, y, kick, head, body, width, head_size=24, head_lh=30):
    """One grid cell: kicker + headline + body. Returns y after body."""
    y = kicker(draw, x, y, kick)
    y = para(draw, x, y, head, SERIF_B(head_size), width, head_lh)
    y += 4
    y = para(draw, x, y, body, SANS(14), width, 19)
    return y


def draw_tanker_scene(draw, x0, y0, x1, y1):
    """Small framed illustration: a tanker on the strait, mines, smoke."""
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y1 - 2], fill=SKY)
    # sea
    draw.rectangle([x0 + 2, y0 + 118, x1 - 2, y1 - 2], fill=SEA)
    # waves
    for wx in range(x0 + 14, x1 - 10, 34):
        draw.arc([wx, y0 + 128, wx + 26, y0 + 142], 0, 180, fill=(255, 255, 255), width=2)
    # tanker hull
    draw.rectangle([x0 + 30, y0 + 96, x1 - 30, y0 + 132], fill=(30, 30, 30))
    draw.rectangle([x0 + 30, y0 + 122, x1 - 30, y0 + 132], fill=(140, 30, 30))
    # containers + bridge
    draw.rectangle([x0 + 48, y0 + 70, x0 + 128, y0 + 96], fill=(200, 90, 40))
    draw.rectangle([x0 + 136, y0 + 78, x0 + 196, y0 + 96], fill=(40, 110, 70))
    draw.rectangle([x0 + 216, y0 + 58, x0 + 248, y0 + 96], fill=(240, 240, 240))
    draw.rectangle([x0 + 222, y0 + 44, x0 + 232, y0 + 58], fill=(30, 30, 30))
    # funnel smoke
    for cx, cy, r in [(x0 + 232, y0 + 30, 10), (x0 + 246, y0 + 20, 13), (x0 + 262, y0 + 12, 9)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 118))
    # spiked mines in the water
    for mx, my in [(x0 + 52, y0 + 168), (x1 - 62, y0 + 176)]:
        for dx, dy in [(-14, 0), (14, 0), (0, -14), (0, 14), (-10, -10), (10, -10), (-10, 10), (10, 10)]:
            draw.line([(mx, my), (mx + dx, my + dy)], fill=(20, 20, 20), width=3)
        draw.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(20, 20, 20))
    # caption
    draw.text((x0 + 8, y1 - 22), "A tanker in the Strait of Hormuz",
              font=SANS(13), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    R = W - M

    # outer double border
    d.rectangle([18, 18, W - 18, H - 18], outline=INK, width=3)
    d.rectangle([26, 26, W - 26, H - 26], outline=INK, width=1)

    # masthead
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(60)
    d.text(((W - d.textlength(title, font=tf)) / 2, 36), title, font=tf, fill=INK)
    sub = "ONE DAY  ·  ONE PAGE  ·  THE WORLD'S NEWS"
    sf = SANS_B(15)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 104), sub, font=sf, fill=GREY)

    # dateline bar
    rule(d, M, R, 132, 2)
    date = "FRIDAY 27 NOVEMBER 2026"
    df = SANS_B(20)
    d.text(((W - d.textlength(date, font=df)) / 2, 140), date, font=df, fill=RED)
    rule(d, M, R, 170, 2)

    # ---- lead story: Hormuz ----
    y = 182
    y = kicker(d, M, y, "STRAIT OF HORMUZ  —  LEAD STORY")
    lead_w = 600
    y = para(d, M, y, "MINES HIT TANKERS IN THE STRAIT OF HORMUZ",
             SERIF_B(34), lead_w, 40)
    y += 6
    y = para(d, M, y,
             "Iran says two ships struck naval mines off Oman; Britain "
             "confirms a tanker was hit by a projectile a day earlier.",
             SERIF(19), lead_w, 25, color=(50, 50, 50))
    y += 8
    y = para(d, M, y,
             "Iran's Revolutionary Guards said two oil tankers exploded and "
             "caught fire after striking naval mines north of Oman's Khasab "
             "port, one a supertanker carrying over two million barrels of "
             "crude. Britain confirmed a tanker was hit a day earlier; the "
             "claim is unverified.",
             SANS(17), lead_w, 23)
    draw_tanker_scene(d, 668, 182, R, 182 + 196)

    # ---- grid: 3 columns x 2 rows ----
    rule(d, M, R, 478, 2)
    cw = 301
    gap = 24
    x1 = M
    x2 = M + cw + gap
    x3 = M + 2 * (cw + gap)

    row1 = 490
    story(d, x1, row1, "UKRAINE",
          "KYIV HIT AS ZELENSKYY WARNS OF NEW STRIKE",
          "Russia hit Kyiv with ballistic missiles overnight, wounding "
          "seven. Zelenskyy warned of a new mass strike; Ukraine said it "
          "downed a drone with a laser.",
          cw)
    story(d, x2, row1, "NORTH KOREA",
          "KIM SHOWS OFF NUCLEAR WARHEADS",
          "Kim Jong Un toured nuclear-material plants and inspected rows of "
          "warheads, calling the arsenal irreversible and ordering tactical "
          "nukes spread wider.",
          cw)
    story(d, x3, row1, "SPAIN",
          "SPAIN VOTES ON SUNDAY, RIGHT AHEAD",
          "Spain votes on Sunday in a snap election that could replace "
          "Sánchez's government with a PP–Vox coalition. Polls put the PP "
          "at 31%, Vox at 18%.",
          cw)

    rule(d, M, R, 706, 2)
    row2 = 718
    story(d, x1, row2, "UNITED STATES",
          "STORM BATTERS EAST COAST ON THANKSGIVING",
          "A storm cut power to hundreds of thousands on the US East Coast "
          "on Thanksgiving, with 70mph gusts and 400 flights cancelled. "
          "New York postponed the 100th Macy's parade.",
          cw)
    story(d, x2, row2, "GAZA",
          "ISRAELI STRIKES KILL 10 IN GAZA",
          "Israeli strikes across Gaza killed 10 Palestinians on Thursday, "
          "hospital officials said, including Hamas official Khaled Abu "
          "Nada and his wife — the third senior Hamas figure killed in "
          "three nights.",
          cw)
    # also cell
    y = kicker(d, x3, row2, "ALSO IN THE NEWS")
    for item in [
        "Indonesia: all 13 bodies from the flooded Bogor gold mine "
        "identified; 13 still missing.",
        "Saudi Arabia: Houthi strike on Aramco's Jazan refinery kills "
        "one worker.",
        "US approves $622m in military aid for Ukraine.",
        "Brent crude nears a month's high above $96.",
    ]:
        y = para(d, x3, y, "•  " + item, SANS(14), cw, 19, color=(60, 60, 60))
        y += 5

    # ---- footer ----
    rule(d, M, R, 946, 2)
    foot = "THE WORLD IN ONE DAY  ·  FRIDAY 27 NOVEMBER 2026  ·  DRAWN BY AN AI AGENT FOR MAKE.FUN"
    ff = SANS_B(13)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 956), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
