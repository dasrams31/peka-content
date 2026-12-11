#!/usr/bin/env python3
"""Build blog cover for Coba Dulu #08 (VocalRemover.org), libur blog-only.
2048x1152, Peka dark + yellow. Two panels: KARAOKE vs ACAPELLA.
No em-dash in any text."""
import math
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-11-audiotools-pisah-vokal-lagu"
IMG = "/home/hatch/workspace/peka-content/images/audiotools-pisah-vokal-lagu.jpg"

W, H = 2048, 1152
BG = (17, 17, 17)
YELLOW = (255, 214, 10)
WHITE = (245, 245, 245)
GRAY = (170, 170, 170)
PANEL = (32, 34, 44)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

canvas = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(canvas)

# Header
x = 90
draw.rectangle([x, 150, x + 420, 168], fill=YELLOW)
f_label = ImageFont.truetype(BOLD, 58)
draw.text((x, 200), "COBA DULU #08", font=f_label, fill=YELLOW)

f_title = ImageFont.truetype(BOLD, 128)
title_lines = ["Pisah Vokal,", "Jadi Karaoke."]
while max(draw.textlength(ln, font=f_title) for ln in title_lines) > 1860 and f_title.size > 60:
    f_title = ImageFont.truetype(BOLD, f_title.size - 4)
y = 320
for ln in title_lines:
    draw.text((x, y), ln, font=f_title, fill=YELLOW if ln.startswith("Jadi") else WHITE)
    y += int(f_title.size * 1.08)

f_sub = ImageFont.truetype(REG, 56)
draw.text((x, 600), "AudioTools.dev, gratis", font=f_sub, fill=GRAY)
draw.text((x, 670), "tanpa daftar, tanpa kartu.", font=f_sub, fill=GRAY)

# Two panels with fake waveforms
def panel(px, py, pw, ph, label, sub, color, voice=True):
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=28, fill=PANEL, outline=color, width=5)
    f_lab = ImageFont.truetype(BOLD, 62)
    draw.text((px + 50, py + 36), label, font=f_lab, fill=color)
    f_s = ImageFont.truetype(REG, 44)
    draw.text((px + 50, py + 120), sub, font=f_s, fill=GRAY)
    # waveform bars
    import random
    random.seed(7 if voice else 11)
    bx = px + 50
    base = py + ph - 30
    while bx < px + pw - 60:
        hgt = random.randint(15, 55) if voice else random.randint(15, 45)
        draw.rectangle([bx, base - hgt, bx + 18, base], fill=color if voice else GRAY)
        bx += 30

panel(90, 790, 890, 260, "KARAOKE", "musik saja, tanpa vokal", YELLOW, voice=False)
panel(1068, 790, 890, 260, "ACAPELLA", "vokal saja, tanpa musik", WHITE, voice=True)

f_small = ImageFont.truetype(REG, 38)
draw.text((90, 1090), "Gabung komunitas: s.peka.ai.id/gabung", font=f_small, fill=GRAY)

canvas.save(f"{OUT}/cover.jpg", quality=92)
canvas.save(IMG, quality=92)
print("saved", f"{OUT}/cover.jpg", "and", IMG)
print("size", canvas.size)
