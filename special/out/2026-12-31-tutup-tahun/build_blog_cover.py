#!/usr/bin/env python3
"""Blog cover 16:9 (2048x1152) in the 2027 reference-card layout."""
import os
from PIL import Image, ImageDraw, ImageFont

PEKA = "/home/hatch/workspace/peka-content"
OUT = os.path.join(PEKA, "special/out/2026-12-31-tutup-tahun/blog-cover.png")
ASSETS = os.path.join(PEKA, "spill/animated/assets")
W, H = 2048, 1152
INK = (17, 17, 17)
ORANGE = (232, 93, 0)

def font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)

img = Image.new("RGB", (W, H), (255, 208, 48))
d = ImageDraw.Draw(img)
for gy in range(90, H, 150):
    for gx in range(90, W, 150):
        d.ellipse([gx - 14, gy - 14, gx + 14, gy + 14], fill=(242, 183, 5))
# Cream curved shape, right third, full bleed to bottom edge
d.ellipse([W - 800, 60, W + 900, H + 500], fill="#FFF6E3", outline=INK, width=4)
for gx in range(W - 420, W - 40, 110):
    for gy in range(420, H - 40, 110):
        d.ellipse([gx - 9, gy - 9, gx + 9, gy + 9], fill="#F6C453")
def sparkle(cx, cy, r):
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
               (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=ORANGE)
sparkle(120, 620, 30); sparkle(W - 120, 180, 28); sparkle(700, 130, 24)
# Character panel, bottom anchored full bleed
char = Image.open(os.path.join(PEKA, "brand/peka-anime-character-cutout.png")).convert("RGBA")
cw = 760
ch = round(cw * char.height / char.width)
char = char.resize((cw, ch), Image.LANCZOS)
img.paste(char, (W - 12 - cw, H + 12 - ch), char)
d = ImageDraw.Draw(img)
# Kicker chip
chip = "TUTUP TAHUN 2026"
f = font("Poppins-Bold.ttf", 44)
tw = d.textlength(chip, font=f)
d.rounded_rectangle([110, 92, 110 + tw + 72, 92 + 92], radius=46, fill=INK)
d.text((146, 112), chip, font=f, fill=(255, 208, 48))
# Headline left two thirds
d.text((110, 250), "2026 DALAM", font=font("Poppins-ExtraBold.ttf", 168), fill=INK)
d.text((110, 430), "ANGKA", font=font("Poppins-ExtraBold.ttf", 230), fill=ORANGE)
sub = "SPILL #70, Prompt #46, Linimasa p/97,\nPremiBot 855 pengguna."
d.multiline_text((110, 730), sub, font=font("Poppins-SemiBold.ttf", 56), fill=(74, 56, 0), spacing=14)
# Small real logo bottom left
logo = Image.open(os.path.join(PEKA, "brand/peka-avatar-1080.png")).convert("RGB").resize((96, 96), Image.LANCZOS)
mask = Image.new("L", (96, 96), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 95, 95], radius=16, fill=255)
img.paste(logo, (110, H - 140), mask)
d = ImageDraw.Draw(img)
d.rounded_rectangle([110, H - 140, 205, H - 45], radius=16, outline=INK, width=4)
d.text((232, H - 128), "Peka AI", font=font("Poppins-Bold.ttf", 52), fill=INK)
d.text((232, H - 66), "@peka.ai.id", font=font("Poppins-SemiBold.ttf", 42), fill=(74, 56, 0))
img.save(OUT)
print(OUT, img.size)
