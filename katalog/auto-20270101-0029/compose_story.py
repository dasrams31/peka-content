"""Compose the 9:16 Instagram Story image for the katalog edition.

Reference card layout 2027, locked 31 December 2026
(ANIME-DESIGN-SYSTEM.md): tall adult full-body anime character panel (long
cream skirt, hugging the P mascot, head to shoes) on a cream curved shape
in the right third, all text narrowed to the left column,
giant orange price, small real logo tile bottom left. This replaces the
old circle character sticker plus full-width cover slide. Story
branding stays small per the locked story sizes: logo tile 95px,
peka.ai.id 34px, KATALOG HARI INI kicker 32px. Output: story-9x16.png
next to this script. Prices and date come from ../prices.json only.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("katalog")



HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BLACK = (17, 17, 17)
YELLOW = (255, 208, 48)
ORANGE = (255, 107, 0)
ORANGE_DARK = (232, 93, 0)
CREAM = (255, 246, 224)
LEFT_X = 70
LEFT_W = 505  # left column; text never runs under the character

FONTS = "/home/hatch/workspace/sertiku-poster/fonts"
FB = f"{FONTS}/Poppins-Bold.ttf"
FX = f"{FONTS}/Poppins-ExtraBold.ttf"
FS = f"{FONTS}/Poppins-SemiBold.ttf"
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


def sparkle(d, sx, sy, r, fill=ORANGE_DARK):
    d.polygon([(sx, sy - r), (sx + r * 0.22, sy - r * 0.22),
               (sx + r, sy), (sx + r * 0.22, sy + r * 0.22),
               (sx, sy + r), (sx - r * 0.22, sy + r * 0.22),
               (sx - r, sy), (sx - r * 0.22, sy - r * 0.22)], fill=fill)


def tracked(d, text, font, fill, x, y, ls):
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill)
        cx += d.textlength(ch, font=font) + ls
    return cx


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def character_panel(height=1300):
    """Tall adult full-body character figure, already transparent, resized to
    the panel height. Full bleed (user order 31 Dec 2026): the
    caller anchors the shoes at the canvas bottom edge with no fade
    or footer band cutting the figure; the mascot bowl bleeds off
    the right edge."""
    fig = Image.open(CHARACTER).convert("RGBA")
    fig = fig.crop(fig.getchannel("A").getbbox())
    width = int(fig.width * height / fig.height)
    return fig.resize((width, height), Image.LANCZOS)


with open(os.path.join(HERE, "..", "prices.json"), encoding="utf-8") as f:
    _data = json.load(f)
_prices = _data["products"]
_cheapest = min(_prices, key=lambda p: float(p["price_num"]))
_date = _data.get("date_label", "")

img = Image.new("RGB", (W, H), YELLOW)
d = ImageDraw.Draw(img)

# halftone dots + sparkles on the text side
for gy in range(36, H, 72):
    for gx in range(36, W, 72):
        d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=(242, 178, 40))
sparkle(d, 90, 210, 30)
sparkle(d, 560, 1560, 24)
sparkle(d, 120, 1620, 20)

# cream curved shape behind the character, right third
d.ellipse([540, 380, 1400, 2140], fill=CREAM)  # cream shape past the bottom edge
d.ellipse([-260, H - 260, 260, H + 260], fill=CREAM)

# tall adult full-body character panel, right third, shoes at the
# canvas edge; figure left edge x=592, clear of the 575px text column
panel = character_panel()
img.paste(panel, (592, H + 6 - panel.height), panel)
d = ImageDraw.Draw(img)

# ---- left two thirds: kicker, headline, giant orange price, body ----
tracked(d, "KATALOG HARI INI", ImageFont.truetype(FB, 32), ORANGE_DARK,
        LEFT_X, 150, 5)
y = 240
for line in ("AKUN", "PREMIUM", "MULAI"):
    d.text((LEFT_X, y), line, font=ImageFont.truetype(FX, 104), fill=BLACK)
    y += 112
price = _cheapest["price"]
d.text((LEFT_X + 8, y + 8), price, font=ImageFont.truetype(FX, 230),
       fill=BLACK)
d.text((LEFT_X, y), price, font=ImageFont.truetype(FX, 230), fill=ORANGE)
y += 275
for text, font, fill, gap in (
        (f"{len(_prices)} akun ready hari ini.",
         ImageFont.truetype(FS, 42), BLACK, 58),
        (f"{_date}. Harga dalam ribuan rupiah.",
         ImageFont.truetype(FS, 42), (17, 17, 17), 58),
        ("DM: MAU [nama produk]",
         ImageFont.truetype(FB, 40), BLACK, 56),
        ("s.peka.ai.id/gabung",
         ImageFont.truetype(FB, 40), ORANGE_DARK, 56)):
    for line in wrap(d, text, font, LEFT_W):
        d.text((LEFT_X, y), line, font=font, fill=fill)
        y += gap
    y += 14

# ---- small real logo tile bottom left (locked story branding size) ----
logo = Image.open(LOGO).convert("RGB").resize((95, 95), Image.LANCZOS)
lmask = Image.new("L", (95, 95), 0)
ImageDraw.Draw(lmask).rounded_rectangle([0, 0, 94, 94], radius=22, fill=255)
tile = Image.new("RGBA", (95, 95), (0, 0, 0, 0))
tile.paste(logo, (0, 0))
tile.putalpha(lmask)
img.paste(tile, (LEFT_X, H - 215), tile)
d = ImageDraw.Draw(img)
d.text((LEFT_X + 112, H - 185), "peka.ai.id",
       font=ImageFont.truetype(FB, 34), fill=BLACK)
d.text((LEFT_X + 112, H - 140), "@peka.ai.id",
       font=ImageFont.truetype(FS, 30), fill=BLACK)

out = os.path.join(HERE, "story-9x16.png")
img.save(out)
print(f"saved {out} {img.size}")
