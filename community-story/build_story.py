#!/usr/bin/env python3
"""Build IG/FB story 1080x1920: ajakan gabung Komunitas Peka AI.

Reference card layout (31 Dec 2026, see ../ANIME-DESIGN-SYSTEM.md):
bright Peka yellow canvas, tall adult full-body anime character
panel (long cream skirt, hugging the P mascot, head to shoes) on
the right over a cream curved shape, headline and subtitle narrowed
to the left column, group cards above the panel, small real logo
tile plus peka.ai.id bottom left. Full bleed (user order 31 Dec
2026): the shoes are anchored at the canvas bottom edge, never cut
by a card or footer band. Same invitation copy as before.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("community-story")



W, H = 1080, 1920
OUT = Path("/home/hatch/workspace/peka-content/community-story/anime-sample-story.png")
OUT.parent.mkdir(parents=True, exist_ok=True)
LOGO = "/home/hatch/workspace/peka-content/brand/peka-avatar-1080.png"
# 5-theme rotation colours (31 Dec 2026): story/katalog follow the
# same edition theme as reel/carousel.
try:
    import sys as _sys2
    _sys2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_themes import theme as _edition_theme
    _t = _edition_theme()
    def _hex(s):
        s = s.lstrip("#")
        return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
    BASE = YELLOW = _hex(_t["bg"])
    ORANGE = _hex(_t["accent"])
    BLACK = _hex(_t["text"])
    CREAM = _hex(_t["text"]) if CREAM == (17, 17, 17) else _hex(_t["panel"])
    GREY = _hex(_t["dim"])
except Exception:
    pass
CHARACTER = ("/home/hatch/workspace/peka-content/brand/" +
             _theme_character_name())

BASE = (255, 208, 48)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 10)
BLACK = (17, 17, 17)
ORANGE = (255, 107, 0)
CREAM = (255, 246, 220)
GREY = (60, 45, 0)
GREEN = (37, 211, 102)
BLUE = (34, 158, 217)

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}.ttf", size)

F_BIG = font("DejaVuSans-Bold", 80)
F_SUB = font("DejaVuSans-Bold", 60)
F_BODY = font("DejaVuSans", 34)
F_CARD_T = font("DejaVuSans-Bold", 44)
F_CARD_L = font("DejaVuSans-Bold", 34)
F_NOTE = font("DejaVuSans", 37)
F_FOOT = font("DejaVuSans-Bold", 30)
F_PILL = font("DejaVuSans-Bold", 21)

img = Image.new("RGB", (W, H), BASE)
d = ImageDraw.Draw(img)

def text_size(text, f):
    bb = d.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]

def text_center(y, text, f, fill):
    w, h = text_size(text, f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)
    return y + h

def character_panel(img, height, left):
    """Tall adult full-body character panel on the right over a cream
    curved shape, like the Selamat Menyambut 2027 reference card.
    The asset is already transparent; the shoes are anchored at the
    canvas bottom edge (full bleed), head clear below the cards."""
    fig = Image.open(CHARACTER).convert("RGBA")
    fig = fig.crop(fig.getchannel("A").getbbox())
    fw = int(fig.width * height / fig.height)
    fig = fig.resize((fw, height), Image.LANCZOS)
    top = H + 6 - height
    d = ImageDraw.Draw(img)
    d.ellipse([left - 60, top + height * 0.32, W + 320, H + 300],
              fill=CREAM)
    img.paste(fig, (left, top), fig)
    return ImageDraw.Draw(img)

# halftone dots and sparkles on the text side
for gx in range(30, W, 64):
    for gy in range(30, H, 64):
        d.ellipse([gx - 3, gy - 3, gx + 3, gy + 3], fill=(255, 190, 20))
for sx, sy, r in [(90, 90, 22), (640, 110, 18), (80, 900, 18),
                  (120, 1620, 20), (960, 1620, 22)]:
    d.polygon([(sx, sy - r), (sx + r // 4, sy - r // 4), (sx + r, sy),
               (sx + r // 4, sy + r // 4), (sx, sy + r),
               (sx - r // 4, sy + r // 4), (sx - r, sy),
               (sx - r // 4, sy - r // 4)], fill=ORANGE)
d.ellipse([-300, 1680, 260, 2200], fill=CREAM)

# tall adult full-body character panel, right side, shoes at the
# bottom edge, head clear below the group cards
d = character_panel(img, 990, left=685)

# top pill: KOMUNITAS PEKA AI, small branding, top left
pill_text = "KOMUNITAS PEKA AI"
pw, ph = text_size(pill_text, F_PILL)
px0, py0 = 70, 110
d.rounded_rectangle([px0, py0, px0 + pw + 44, py0 + ph + 20],
                    radius=(ph + 20) // 2, fill=BLACK)
d.text((px0 + 22, py0 + 9), pill_text, font=F_PILL, fill=YELLOW)

# headline, left column, clear of the character
d.text((70, 185), "GABUNG", font=F_BIG, fill=BLACK)
d.text((70, 295), "Komunitas", font=F_SUB, fill=BLACK)
d.text((70, 368), "Peka AI", font=F_SUB, fill=ORANGE)

# subtitle, left column
d.text((70, 472), "Info AI terbaru,", font=F_BODY, fill=GREY)
d.text((70, 516), "bansos dan diskusi.", font=F_BODY, fill=GREY)

# divider
d.rectangle([70, 578, 160, 584], fill=ORANGE)

# group cards (slim, uniform), full width above the panel head
def wa_icon(cx, cy, r, color):
    import math
    d.arc([cx - r, cy - r, cx + r, cy + r], start=195, end=345, fill=color, width=12)
    for ang in (195, 345):
        a = math.radians(ang)
        ex = cx + (r - 2) * math.cos(a)
        ey = cy + (r - 2) * math.sin(a)
        d.ellipse([ex - 10, ey - 10, ex + 10, ey + 10], fill=color)

def tg_icon(cx, cy, s, color):
    pts = [(cx - s, cy - s * 0.15), (cx + s, cy - s * 0.55), (cx + s * 0.15, cy + s * 0.75), (cx - s * 0.12, cy + s * 0.28)]
    d.polygon(pts, fill=color)
    d.line([(cx + s, cy - s * 0.55), (cx - s * 0.12, cy + s * 0.28)], fill=WHITE, width=4)

def card(y0, h, bg, title, link, icon_fn, icon_color):
    x0, x1 = 80, 1000
    d.rounded_rectangle([x0, y0, x1, y0 + h], radius=26, fill=bg)
    icx, icy, ir = x0 + 100, y0 + h // 2, 52
    d.ellipse([icx - ir, icy - ir, icx + ir, icy + ir], fill=WHITE)
    icon_fn(icx, icy, 30, icon_color)
    tx = x0 + 195
    d.text((tx, y0 + 24), title, font=F_CARD_T, fill=WHITE)
    d.text((tx, y0 + 82), link, font=F_CARD_L, fill=WHITE)

card(608, 140, GREEN, "Gabung Grup WhatsApp", "s.peka.ai.id/k4iKBr", wa_icon, GREEN)
card(768, 140, BLUE, "Gabung Grup Telegram", "s.peka.ai.id/pP4SHD", tg_icon, BLUE)

# footer in the clean bottom-left column, clear of the figure torso:
# note, then small logo tile plus peka.ai.id
d.text((70, 1680), "Gratis, tanpa daftar.", font=font("DejaVuSans", 32), fill=GREY)
logo = Image.open(LOGO).convert("RGB").resize((52, 52), Image.LANCZOS)
logo_mask = Image.new("L", (52, 52), 0)
ImageDraw.Draw(logo_mask).rounded_rectangle([0, 0, 51, 51], radius=16, fill=255)
img.paste(logo, (70, 1760), logo_mask)
d = ImageDraw.Draw(img)
d.text((138, 1770), "peka.ai.id", font=F_FOOT, fill=BLACK)

img.save(OUT, "PNG")
print(f"saved {OUT} {img.size}")
