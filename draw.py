#!/usr/bin/env python3
"""Draw the front page for news-image-20261203 (Thursday 3 December 2026).

Programmatic newspaper front page: masthead + 6 verified stories from
3 December 2026 + a briefs strip. No network, no photos, no AI image
generation: every pixel is drawn here with PIL from the story list below.

Stories (all reported 3 Dec 2026; sources in STATUS.md):
  1. Kim Jong Un in Beijing - Xi welcomes Kim on first state visit (Reuters/BBC)
  2. Warren Buffett dies at 96 (Berkshire Hathaway, announced 1 Dec; tributes 3 Dec)
  3. Epstein files bill heads to Trump's desk after Senate passage
  4. Russian strikes on Kyiv damage German embassy, 24 killed across Ukraine (BBC)
  5. UN probe: reasonable grounds Israel may have committed war crimes in Lebanon
  6. Germany plans EUR 6.7bn space defence package (Reuters)
Briefs: Witkoff & Kushner brief Senate on Ukraine talks; Estonia closes its
Russia border; storm threatens Southern California; Gukesh draws Game 7 of the
World Chess Championship.

Deterministic: fixed geometry, fixed colours, no randomness, no timestamps.
Run:  python3 draw.py  -> writes entry.png (1024x1024, < 1 MiB)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (18, 18, 18)
RED = (139, 26, 26)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
LIGHT = (232, 226, 210)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting `width` px."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, text, size=17):
    f = font(SANS_B, size)
    draw.text((x, y), text, font=f, fill=RED)
    return y + int(size * 1.5)


def rule(draw, x0, x1, y, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def panel(img, x, y, w, h, fn):
    """Draw art function fn onto a temp image of exactly (w, h) and paste it,
    so no art geometry can ever spill over neighbouring text."""
    tmp = Image.new("RGB", (w, h), PAPER)
    fn(ImageDraw.Draw(tmp), 0, 0, w, h)
    img.paste(tmp, (x, y))


# ---------------------------------------------------------------- art panels
def art_beijing(draw, x, y, w, h):
    """Stylised Great Hall silhouette with Chinese and North Korean flags
    under a red-gold sky. All geometry, no photos. Fits inside (w, h)."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 52, 40))
    # sun disc, top right
    cx, cy, r = x + w - 64, y + 30, 22
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(244, 196, 92))
    base = y + h - 10
    hh = 56
    draw.rectangle([x, base, x + w, y + h], fill=(120, 24, 18))
    hx, hw = x + 110, w - 220
    draw.rectangle([hx, base - hh, hx + hw, base], fill=(74, 14, 10))
    draw.polygon([(hx - 20, base - hh), (hx + hw + 20, base - hh),
                  (hx + hw - 4, base - hh - 14), (hx + 4, base - hh - 14)],
                 fill=(52, 8, 6))
    draw.polygon([(hx + 16, base - hh - 14), (hx + hw - 16, base - hh - 14),
                  (hx + hw - 36, base - hh - 26), (hx + 36, base - hh - 26)],
                 fill=(244, 196, 92))
    for i in range(7):
        cxp = hx + 20 + i * ((hw - 40) / 6)
        draw.rectangle([cxp - 3, base - hh + 6, cxp + 3, base - 4], fill=(244, 196, 92))
    # flags on two poles flanking the hall (poles stay inside the panel)
    for fx, flag in ((x + 30, "cn"), (x + w - 46, "kp")):
        top = y + 8
        draw.line([(fx, top), (fx, base)], fill=(248, 244, 233), width=3)
        if flag == "cn":
            draw.rectangle([fx, top, fx + 40, top + 22], fill=(222, 41, 16))
            for sx, sy in ((fx + 8, top + 7), (fx + 17, top + 5),
                           (fx + 20, top + 11), (fx + 17, top + 16),
                           (fx + 8, top + 13)):
                draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 222, 0))
        else:
            draw.rectangle([fx - 40, top, fx, top + 22], fill=(255, 255, 255))
            draw.rectangle([fx - 40, top + 4, fx, top + 18], fill=(210, 30, 30))
            draw.ellipse([fx - 27, top + 3, fx - 13, top + 19], fill=(255, 255, 255))
            draw.ellipse([fx - 23, top + 7, fx - 17, top + 15], fill=(210, 30, 30))


def art_buffett(draw, x, y, w, h):
    """Stylised flat-illustration portrait bust: dark suit, white hair,
    glasses. Abstract, not a likeness traced from any photo."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 208, 192))
    cx = x + w / 2
    draw.ellipse([cx - 82, y + 6, cx + 82, y + 170], fill=(186, 180, 164))
    # shoulders / suit
    draw.polygon([(x + 12, y + h), (cx - 82, y + 148), (cx + 82, y + 148),
                  (x + w - 12, y + h)], fill=(38, 38, 44))
    # shirt + tie
    draw.polygon([(cx - 28, y + 148), (cx + 28, y + 148), (cx, y + 196)],
                 fill=(248, 246, 240))
    draw.polygon([(cx - 10, y + 172), (cx + 10, y + 172), (cx + 7, y + h - 2),
                  (cx - 7, y + h - 2)], fill=(139, 26, 26))
    # head
    draw.ellipse([cx - 56, y + 30, cx + 56, y + 138], fill=(232, 196, 158))
    # white hair
    draw.pieslice([cx - 58, y + 22, cx + 58, y + 86], 180, 360, fill=(238, 238, 236))
    draw.ellipse([cx - 56, y + 26, cx + 56, y + 68], fill=(238, 238, 236))
    draw.ellipse([cx - 50, y + 46, cx + 50, y + 84], fill=(232, 196, 158))
    # glasses
    for gx in (cx - 29, cx + 29):
        draw.ellipse([gx - 21, y + 78, gx + 21, y + 110], outline=(30, 30, 30), width=3)
    draw.line([(cx - 8, y + 93), (cx + 8, y + 93)], fill=(30, 30, 30), width=3)
    draw.line([(cx - 50, y + 91), (cx - 56, y + 86)], fill=(30, 30, 30), width=3)
    draw.line([(cx + 50, y + 91), (cx + 56, y + 86)], fill=(30, 30, 30), width=3)
    # smile
    draw.arc([cx - 20, y + 112, cx + 20, y + 136], 15, 165, fill=(120, 70, 50), width=3)


def art_kyiv(draw, x, y, w, h):
    """Kyiv skyline strip at dusk: buildings, one golden dome, smoke puffs
    and an orange glow, all inside the (w, h) strip."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 62, 84))
    draw.ellipse([x + w - 46, y + 6, x + w - 18, y + 34], fill=(232, 220, 190))
    for sx, sy, r in ((x + 96, y + 8, 7), (x + 108, y + 4, 5), (x + 300, y + 10, 6)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(140, 142, 148))
    base = y + h
    for bx, bw, bh in ((x, 70, 26), (x + 78, 56, 34), (x + 142, 64, 28),
                       (x + 214, 50, 38), (x + 272, 60, 30), (x + 340, 76, 24)):
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(28, 32, 48))
    draw.pieslice([x + 222, base - 46, x + 256, base - 30], 180, 360,
                  fill=(214, 164, 60))
    draw.rectangle([x + 236, base - 52, x + 242, base - 46], fill=(214, 164, 60))
    for gx in (x + 96, x + 296):
        draw.ellipse([gx - 18, base - 12, gx + 18, base + 2], fill=(226, 110, 40))


def art_capitol(draw, x, y, w, h):
    """Small US Capitol dome silhouette, inside the (w, h) strip."""
    draw.rectangle([x, y, x + w, y + h], fill=(208, 220, 232))
    base = y + h - 4
    draw.rectangle([x + 10, base - 12, x + w - 10, base], fill=(248, 248, 246))
    draw.rectangle([x + w / 2 - 30, base - 22, x + w / 2 + 30, base - 12],
                   fill=(248, 248, 246))
    draw.pieslice([x + w / 2 - 24, base - 40, x + w / 2 + 24, base - 22], 180, 360,
                  fill=(248, 248, 246))
    draw.rectangle([x + w / 2 - 2, base - 44, x + w / 2 + 2, base - 40],
                   fill=(248, 248, 246))
    for cxp in (x + 40, x + w - 40):
        draw.rectangle([cxp - 7, base - 26, cxp + 7, base - 12], fill=(248, 248, 246))


def art_globe(draw, x, y, w, h):
    """UN-style globe: blue disc with meridian lines."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2 - 8
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(38, 84, 150))
    for k in range(-2, 3):
        draw.arc([cx - r + k * r / 2.4, cy - r, cx + r - k * r / 2.4, cy + r],
                 270, 90, fill=(226, 232, 240), width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=(226, 232, 240), width=2)
    draw.line([(cx, cy - r), (cx, cy + r)], fill=(226, 232, 240), width=2)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(38, 84, 150), width=2)


def art_satellite(draw, x, y, w, h):
    """Satellite over a dark sky with stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    for sx, sy in ((x + 20, y + 18), (x + 60, y + 40), (x + w - 30, y + 22),
                   (x + w - 70, y + 52), (x + 100, y + 14)):
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    cx, cy = x + w / 2, y + h / 2 + 6
    draw.rectangle([cx - 44, cy - 8, cx - 14, cy + 8], fill=(70, 110, 180))
    draw.rectangle([cx + 14, cy - 8, cx + 44, cy + 8], fill=(70, 110, 180))
    draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(200, 200, 205))
    draw.line([(cx + 8, cy - 14), (cx + 26, cy - 30)], fill=(200, 200, 205), width=2)
    draw.ellipse([cx + 22, cy - 34, cx + 30, cy - 26], fill=(244, 196, 92))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # side margin

    # ---- masthead ----
    rule(d, M, W - M, 22, 1)
    rule(d, M, W - M, 26, 3)
    mast = font(SERIF_B, 92)
    t = "THE WORLD TODAY"
    d.text(((W - d.textlength(t, font=mast)) / 2, 34), t, font=mast, fill=INK)
    sub = font(SANS_B, 23)
    t2 = "T H U R S D A Y   3   D E C E M B E R   2 0 2 6"
    d.text(((W - d.textlength(t2, font=sub)) / 2, 138), t2, font=sub, fill=INK)
    rule(d, M, W - M, 172, 1)
    tag = font(SANS, 15)
    t3 = "THE DAY IN WORLD NEWS  •  SIX STORIES FROM AROUND THE WORLD"
    d.text(((W - d.textlength(t3, font=tag)) / 2, 180), t3, font=tag, fill=GREY)
    rule(d, M, W - M, 204, 3)

    # ---- lead story: Kim in Beijing (left) ----
    lx, lw = M, 604
    y = kicker(d, lx, 218, "CHINA  •  DIPLOMACY")
    head = font(SERIF_B, 62)
    y = draw_lines(d, wrap(d, "KIM IN BEIJING", head, lw), lx, y + 2, head, leading=66)
    deck = font(SERIF_I, 30)
    y = draw_lines(d, wrap(d, "Xi welcomes Kim on first state visit, pledges closer ties", deck, lw),
                   lx, y + 6, deck, leading=36)
    body = font(SERIF, 17)
    y = draw_lines(
        d,
        wrap(d, "China's president gave North Korea's leader a warm welcome in Beijing, "
                "promising stronger economic and diplomatic ties as the two neighbours "
                "show a united front to Washington.", body, lw),
        lx, y + 8, body, leading=22)
    panel(img, lx, 466, lw, 118, art_beijing)
    cap = font(SANS, 13)
    d.text((lx, 588), "Beijing: the first state visit of Kim Jong Un's rule.  Reuters / BBC",
           font=cap, fill=GREY)

    # ---- obituary: Buffett (right) ----
    rx, rw = 668, W - M - 668
    d.rectangle([rx - 8, 214, rx + rw + 8, 596], outline=RULE, width=1)
    y = kicker(d, rx, 226, "OBITUARY  •  BUSINESS")
    panel(img, rx, y + 4, rw, 170, art_buffett)
    y = y + 4 + 170 + 10
    bh = font(SERIF_B, 30)
    y = draw_lines(d, wrap(d, "The Oracle of Omaha dies at 96", bh, rw), rx, y, bh, leading=34)
    y = draw_lines(
        d,
        wrap(d, "Warren Buffett, builder of the $1.2 trillion Berkshire Hathaway "
                "empire, died peacefully on Tuesday, aged 96.", body, rw),
        rx, y + 6, body, leading=22)
    d.text((rx, y + 4), "1930 – 2026  •  Berkshire Hathaway", font=font(SANS_B, 14), fill=RED)

    rule(d, M, W - M, 610, 2)

    # ---- middle row ----
    # Epstein bill (left) with Capitol art
    y0 = 626
    y = kicker(d, M, y0, "UNITED STATES  •  WASHINGTON")
    eh = font(SERIF_B, 30)
    y = draw_lines(d, wrap(d, "Epstein files bill heads to Trump's desk", eh, 452), M, y + 2,
                   eh, leading=34)
    y = draw_lines(
        d,
        wrap(d, "The bill to release the Epstein files passed the Senate and now awaits "
                "the president's signature.", body, 452),
        M, y + 6, body, leading=21)
    panel(img, M, 794, 452, 44, art_capitol)

    # Kyiv (right)
    kx, kw = 524, W - M - 524
    y = kicker(d, kx, y0, "UKRAINE  •  WAR")
    y = draw_lines(d, wrap(d, "Russian strikes hit Kyiv; German embassy damaged", eh, kw),
                   kx, y + 2, eh, leading=34)
    y = draw_lines(
        d,
        wrap(d, "Missile and drone attacks killed 24 people across Ukraine, officials "
                "said, damaging the German embassy in Kyiv.", body, kw),
        kx, y + 6, body, leading=21)
    panel(img, kx, 794, kw, 44, art_kyiv)

    rule(d, M, W - M, 852, 2)

    # ---- bottom row (text stories; art already above) ----
    y0 = 866
    y = kicker(d, M, y0, "MIDDLE EAST")
    sh = font(SERIF_B, 24)
    y = draw_lines(d, wrap(d, "UN probe: Israel may have committed war crimes in Lebanon",
                   sh, 452), M, y + 2, sh, leading=28)
    small = font(SERIF, 15)
    draw_lines(d, wrap(d, "Investigators cite strikes on civilians in the recent conflict.",
               small, 452), M, y + 4, small, leading=19)

    y = kicker(d, kx, y0, "EUROPE  •  DEFENCE")
    y = draw_lines(d, wrap(d, "Germany plans €6.7bn space defence package", sh, kw), kx, y + 2,
                   sh, leading=28)
    draw_lines(d, wrap(d, "Berlin to boost its forces' capabilities in space, media report.",
               small, kw), kx, y + 4, small, leading=19)

    rule(d, M, W - M, 978, 1)
    foot = font(SANS, 13)
    t4 = "ALSO TODAY:  Witkoff & Kushner brief Senate on Ukraine talks  •  Estonia shuts Russia border  •  Storm threatens Southern California  •  Gukesh draws Game 7"
    d.text((M, 986), t4, font=foot, fill=GREY)
    src = font(SANS, 11)
    d.text((M, 1004), "Sources: Reuters, BBC, Berkshire Hathaway — 3 December 2026",
           font=src, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
