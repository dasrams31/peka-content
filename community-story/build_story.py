#!/usr/bin/env python3
"""Build IG/FB story 1080x1920: ajakan gabung Komunitas Peka AI.

Reference card layout (31 Dec 2026, see ../ANIME-DESIGN-SYSTEM.md):
bright Peka yellow canvas, large anime character panel on the right
over a cream curved shape, headline and subtitle narrowed to the left
column, group cards above the panel, small real logo tile plus
peka.ai.id bottom left. Full bleed (user order 31 Dec 2026): the
figure bottom is anchored to the canvas bottom edge, never cut by a
card or footer band. Same invitation copy as before.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
OUT = Path("/home/hatch/workspace/peka-content/community-story/anime-sample-story.png")
OUT.parent.mkdir(parents=True, exist_ok=True)
LOGO = "/home/hatch/workspace/peka-content/brand/peka-avatar-1080.png"
CHARACTER = "/home/hatch/workspace/peka-content/brand/peka-anime-character-hug-logo.png"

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

def keyed_character(path):
    """Character figure cut out of its yellow background by flood-fill
    keying from the borders, so the asset yellow blends into the canvas
    and the enclosed yellow P mascot body survives."""
    im = Image.open(path).convert("RGB")
    r, g, b = im.split()
    mask = r.point(lambda v: 255 if v > 225 else 0)
    mask = ImageChops.darker(mask, g.point(lambda v: 255 if v > 185 else 0))
    mask = ImageChops.darker(mask, b.point(lambda v: 255 if v < 125 else 0))
    mask = ImageChops.darker(
        mask, ImageChops.subtract(r, b).point(lambda v: 255 if v > 125 else 0))
    w, h = im.size
    for xy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
               (w // 2, 0), (0, h // 2), (w - 1, h // 2), (w // 2, h - 1)]:
        if mask.getpixel(xy) == 255:
            ImageDraw.floodfill(mask, xy, 128)
    alpha = mask.point(lambda v: 0 if v == 128 else 255)
    alpha = alpha.filter(ImageFilter.MinFilter(7)).filter(
        ImageFilter.GaussianBlur(1.0))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    return out.crop(out.getchannel("A").getbbox())

def character_panel(img, height, overflow=30):
    """Large character panel on the right over a cream curved shape,
    like the Selamat Menyambut 2027 reference card. The figure bottom
    is anchored to the canvas bottom edge (full bleed)."""
    top = H - height
    fig = keyed_character(CHARACTER)
    fw = int(fig.width * height / fig.height)
    fig = fig.resize((fw, height), Image.LANCZOS)
    x = W - fw + overflow
    d = ImageDraw.Draw(img)
    d.ellipse([x + fw * 0.28, top + height * 0.38,
               W + fw * 0.50, top + height * 1.24], fill=CREAM)
    img.paste(fig, (x, top), fig)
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

# large character panel, right side, full bleed to the bottom edge
d = character_panel(img, 980, overflow=150)

# top pill: KOMUNITAS PEKA AI, small branding, top left
pill_text = "KOMUNITAS PEKA AI"
pw, ph = text_size(pill_text, F_PILL)
px0, py0 = 70, 120
d.rounded_rectangle([px0, py0, px0 + pw + 44, py0 + ph + 20],
                    radius=(ph + 20) // 2, fill=BLACK)
d.text((px0 + 22, py0 + 9), pill_text, font=F_PILL, fill=YELLOW)

# headline, left column, clear of the character
d.text((70, 200), "GABUNG", font=F_BIG, fill=BLACK)
d.text((70, 315), "Komunitas", font=F_SUB, fill=BLACK)
d.text((70, 390), "Peka AI", font=F_SUB, fill=ORANGE)

# subtitle, left column
d.text((70, 500), "Info AI terbaru,", font=F_BODY, fill=GREY)
d.text((70, 546), "bansos dan diskusi.", font=F_BODY, fill=GREY)

# divider
d.rectangle([70, 612, 160, 618], fill=ORANGE)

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

card(640, 140, GREEN, "Gabung Grup WhatsApp", "s.peka.ai.id/k4iKBr", wa_icon, GREEN)
card(805, 140, BLUE, "Gabung Grup Telegram", "s.peka.ai.id/pP4SHD", tg_icon, BLUE)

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
