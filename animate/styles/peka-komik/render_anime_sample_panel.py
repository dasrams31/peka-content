#!/usr/bin/env python3
"""Render the Komik Peka anime sample panel, reference card layout 2027.

Locked 31 December 2026 (ANIME-DESIGN-SYSTEM.md, Reference card layout):
large anime character panel on a cream curved shape in the right third,
headline, orange keyword, and speech bubble narrowed to the left two
thirds, small real logo tile bottom left. Replaces the old centred
character box. Output: anime-sample-panel.png next to this script.
"""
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
LEFT_W = 520

FONTS = "/home/hatch/workspace/sertiku-poster/fonts"
FB = f"{FONTS}/Poppins-Bold.ttf"
FX = f"{FONTS}/Poppins-ExtraBold.ttf"
FS = f"{FONTS}/Poppins-SemiBold.ttf"
BRAND = "/home/hatch/workspace/peka-content/brand"
LOGO = f"{BRAND}/peka-avatar-1080.png"
CHARACTER = f"{BRAND}/peka-anime-character.png"


def sparkle(d, sx, sy, r, fill=ORANGE_DARK):
    d.polygon([(sx, sy - r), (sx + r * 0.22, sy - r * 0.22),
               (sx + r, sy), (sx + r * 0.22, sy + r * 0.22),
               (sx, sy + r), (sx - r * 0.22, sy + r * 0.22),
               (sx - r, sy), (sx - r * 0.22, sy - r * 0.22)], fill=fill)


def character_panel(width=430, height=1080):
    """Right-third panel: elliptical left edge over the cream shape,
    fading top and bottom so no straight cut line shows."""
    src = Image.open(CHARACTER).convert("RGB")
    slice_w = int(src.height * width / height)
    x0 = max(0, min(src.width - slice_w, 800 - slice_w // 2))
    panel = src.crop((x0, 0, x0 + slice_w, src.height)).resize(
        (width, height), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (width, height), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 2 * width - 1, height - 1], fill=255)
    fade = Image.new("L", (1, height), 0)
    for y in range(height):
        p = y / height
        a = 255
        if p < 0.07:
            a = int(255 * p / 0.07)
        elif p > 0.88:
            a = int(255 * (1 - p) / 0.12)
        fade.putpixel((0, y), a)
    fade = fade.resize((width, height))
    mask = Image.composite(mask, Image.new("L", (width, height), 0), fade)
    panel.putalpha(mask)
    return panel


img = Image.new("RGB", (W, H), YELLOW)
d = ImageDraw.Draw(img)
for gy in range(36, H, 72):
    for gx in range(36, W, 72):
        d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=(242, 178, 40))
sparkle(d, 560, 200, 26)
sparkle(d, 120, 1560, 22)

# cream curved shape + large character panel, right third
d.ellipse([580, 380, 1400, 1560], fill=CREAM)
panel = character_panel()
img.paste(panel, (W - panel.width + 40, 330), panel)
d = ImageDraw.Draw(img)

# ---- left two thirds: pill, headline, orange keyword, bubble ----
d.rounded_rectangle([LEFT_X, 110, LEFT_X + 330, 190], radius=40, fill=BLACK)
d.text((LEFT_X + 36, 128), "KOMIK PEKA",
       font=ImageFont.truetype(FX, 42), fill=YELLOW)
y = 250
for line in ("AI", "GRATISNYA", "BENERAN"):
    d.text((LEFT_X, y), line, font=ImageFont.truetype(FX, 80), fill=BLACK)
    y += 92
d.text((LEFT_X + 6, y + 6), "KEPAKAI!",
       font=ImageFont.truetype(FX, 96), fill=BLACK)
d.text((LEFT_X, y), "KEPAKAI!", font=ImageFont.truetype(FX, 96), fill=ORANGE)
y += 170

# speech bubble, left column only, tail toward the character
bubble = [LEFT_X, y, LEFT_X + LEFT_W, y + 230]
d.polygon([(LEFT_X + LEFT_W - 90, y + 10), (LEFT_X + LEFT_W + 70, y - 70),
           (LEFT_X + LEFT_W - 30, y + 60)], fill=(255, 255, 255),
          outline=BLACK, width=6)
d.rounded_rectangle(bubble, radius=44, fill=(255, 255, 255),
                    outline=BLACK, width=6)
d.text((LEFT_X + 44, y + 42), "Loh, ini gratis",
       font=ImageFont.truetype(FB, 48), fill=BLACK)
d.text((LEFT_X + 44, y + 112), "beneran?",
       font=ImageFont.truetype(FB, 48), fill=BLACK)
y += 310
d.text((LEFT_X, y), "Follow @peka.ai.id,",
       font=ImageFont.truetype(FB, 40), fill=BLACK)
d.text((LEFT_X, y + 56), "save dan share ya.",
       font=ImageFont.truetype(FS, 40), fill=BLACK)

# small real logo tile bottom left
logo = Image.open(LOGO).convert("RGB").resize((64, 64), Image.LANCZOS)
lmask = Image.new("L", (64, 64), 0)
ImageDraw.Draw(lmask).rounded_rectangle([0, 0, 63, 63], radius=15, fill=255)
tile = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
tile.paste(logo, (0, 0))
tile.putalpha(lmask)
img.paste(tile, (LEFT_X, H - 190), tile)
d = ImageDraw.Draw(img)
d.text((LEFT_X + 80, H - 178), "Peka AI | @peka.ai.id",
       font=ImageFont.truetype(FB, 30), fill=BLACK)

# thick comic panel frame over everything
d.rounded_rectangle([36, 36, W - 37, H - 37], radius=44,
                    outline=BLACK, width=10)

out = os.path.join(HERE, "anime-sample-panel.png")
img.save(out)
print(f"saved {out} {img.size}")
