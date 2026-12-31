"""Compose the 9:16 Instagram Story image for the katalog edition.

Reference card layout 2027, locked 31 December 2026
(ANIME-DESIGN-SYSTEM.md): large anime character panel on a cream curved
shape in the right third, all text narrowed to the left two thirds,
giant orange price, small real logo tile bottom left. This replaces the
old circle character sticker plus full-width cover slide. Story
branding stays small per the locked story sizes: logo tile 95px,
peka.ai.id 34px, KATALOG HARI INI kicker 32px. Output: story-9x16.png
next to this script. Prices and date come from ../prices.json only.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BLACK = (17, 17, 17)
YELLOW = (255, 208, 48)
ORANGE = (255, 107, 0)
ORANGE_DARK = (232, 93, 0)
CREAM = (255, 246, 224)
LEFT_X = 70
LEFT_W = 520  # left two thirds; text never runs under the character

FONTS = "/home/hatch/workspace/sertiku-poster/fonts"
FB = f"{FONTS}/Poppins-Bold.ttf"
FX = f"{FONTS}/Poppins-ExtraBold.ttf"
FS = f"{FONTS}/Poppins-SemiBold.ttf"
LOGO = "/home/hatch/workspace/peka-content/brand/peka-avatar-1080.png"
CHARACTER = "/home/hatch/workspace/peka-content/brand/peka-anime-character.png"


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


def character_panel(width=500, height=1590):
    """Large right-third panel: vertical slice of the character asset,
    rounded on the left edge. Full bleed (user order 31 Dec 2026): the
    panel runs to the canvas bottom edge with no bottom fade or footer
    band cutting the figure; only the top fades into the cream shape."""
    src = Image.open(CHARACTER).convert("RGB")
    # Slice around the face (asset is 1600x1600, face centre near x=700).
    slice_w = int(src.height * width / height)
    x0 = max(0, min(src.width - slice_w, 700 - slice_w // 2))
    panel = src.crop((x0, 0, x0 + slice_w, src.height)).resize(
        (width, height), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (width, height), 0)
    md = ImageDraw.Draw(mask)
    # Elliptical left edge, like the cream curved shape on the card.
    md.ellipse([0, 0, 2 * width - 1, height - 1], fill=255)
    fade = Image.new("L", (1, height), 0)
    for y in range(height):
        p = y / height
        a = 255
        if p < 0.04:
            a = int(255 * p / 0.04)
        fade.putpixel((0, y), a)
    fade = fade.resize((width, height))
    mask = Image.composite(mask, Image.new("L", (width, height), 0), fade)
    panel.putalpha(mask)
    return panel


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

# large character panel, right third, bottom anchored to the canvas edge
panel = character_panel()
img.paste(panel, (W - panel.width + 40, H - panel.height), panel)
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
