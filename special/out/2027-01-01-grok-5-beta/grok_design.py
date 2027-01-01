#!/usr/bin/env python3
"""Grok 5 beta special carousel: anime-astronaut theme, model-watch radar
signature, living character position changes per slide. 4096x4096."""
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageOps

OUT = os.path.dirname(os.path.abspath(__file__))
BRAND = "/home/hatch/workspace/peka-content/brand"
ASSETS = "/home/hatch/workspace/peka-content/spill/animated/assets"
S = 4096
BG = (7, 59, 76); BG2 = (10, 74, 94); CARD = (14, 77, 100)
TEAL = (46, 196, 182); YELLOW = (255, 214, 10); ORANGE = (255, 122, 0)
WHITE = (255, 255, 255); DIM = (168, 218, 220); CREAM = (255, 246, 227)
LIGHT = (168, 218, 220); TRACK = (18, 92, 116)

def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)
def XB(s): return F("Poppins-ExtraBold.ttf", s)
def B(s): return F("Poppins-Bold.ttf", s)
def SB(s): return F("Poppins-SemiBold.ttf", s)
def MONO(s): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", s)

CHAR = Image.open(os.path.join(BRAND, "peka-anime-character-astronaut.png")).convert("RGBA")
LOGO = Image.open(os.path.join(BRAND, "peka-avatar-1080.png")).convert("RGBA")

def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    assert all(d.textlength(l, font=font) <= max_w for l in lines), text
    return lines

def text_block(d, x, y, text, font, fill, max_w, lh=None):
    lh = lh or int(font.size * 1.28)
    for ln in wrap(d, text, font, max_w):
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def base(idx, side, char_h, flip=False):
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for yy in range(0, S, 8):  # vertical gradient
        t = yy / S
        d.line([(0, yy), (S, yy)], fill=tuple(int(BG[i] + (BG2[i]-BG[i])*t) for i in range(3)))
    rng = random.Random(20270101 + idx)
    for _ in range(140):  # stars
        x, y, r = rng.randrange(S), rng.randrange(S), rng.choice([4, 6, 8, 11])
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, rng.randrange(50, 170)))
    # radar signature, top corner away from character side
    cx = 340 if side == "right" else S - 340
    for r in (110, 200, 290):
        d.ellipse([cx-r, 300-r, cx+r, 300+r], outline=(46, 196, 182, 90), width=7)
    d.line([(cx, 300), (cx + (210 if side == "right" else -210), 130)], fill=(255, 214, 10, 160), width=9)
    d.ellipse([cx-16, 284, cx+16, 316], fill=YELLOW)
    # cream panel behind character, full to bottom edge
    cw = int(char_h * CHAR.width / CHAR.height)
    if side == "right":
        px0 = S - cw - 90
    else:
        px0 = 90
    d.rounded_rectangle([px0-70, S-char_h-150, px0+cw+70, S+200], radius=260, fill=CREAM)
    char = CHAR.resize((cw, char_h), Image.LANCZOS)
    if flip: char = ImageOps.mirror(char)
    img.paste(char, (px0, S - char_h), char)
    d = ImageDraw.Draw(img, "RGBA")
    # header kicker pill + logo + page, text side
    tx = 240 if side == "right" else S - 240
    label = "MODEL BARU: GROK 5 BETA"
    f = B(84); tw = d.textlength(label, font=f)
    x0 = 240 if side == "right" else S - 240 - tw - 120
    d.rounded_rectangle([x0, 170, x0+tw+120, 330], radius=80, fill=YELLOW)
    d.text((x0+60, 250), label, font=f, anchor="lm", fill=BG)
    logo = LOGO.resize((150, 150), Image.LANCZOS)
    lx = S - 240 - 150 if side == "right" else 240
    img.paste(logo, (lx, 165), logo)
    d = ImageDraw.Draw(img, "RGBA")
    # footer chip on text side only, never cuts character
    foot = "GABUNG: S.PEKA.AI.ID/GABUNG"
    ff = MONO(78); fw = d.textlength(foot, font=ff) + 90
    fx = 240 if side == "right" else S - 240 - fw
    d.rounded_rectangle([fx, S-250, fx+fw, S-90], radius=80, fill=(5, 42, 54), outline=TEAL, width=6)
    d.text((fx+45, S-170), foot, font=ff, anchor="lm", fill=WHITE)
    pg = f"{idx} / 6"
    d.text((fx+fw+50 if side == "right" else fx-50, S-170), pg, font=MONO(78),
           anchor="lm" if side == "right" else "rm", fill=YELLOW)
    text_x = 240 if side == "right" else 1500
    text_w = 2220
    if side == "left": text_x = S - 240 - text_w
    return img, d, text_x, text_w

def bars(d, x, y, w, title, rows, maxv):
    d.text((x, y), title, font=B(96), fill=YELLOW); y += 150
    for label, val, disp, color, tag in rows:
        d.text((x, y), label, font=B(92), fill=WHITE)
        if tag:
            lx = x + d.textlength(label, font=B(92)) + 40
            d.rounded_rectangle([lx, y+4, lx+430, y+104], radius=50, fill=YELLOW)
            d.text((lx+215, y+54), tag, font=B(62), anchor="mm", fill=BG)
        y += 128
        bw = int(w * val / maxv)
        d.rounded_rectangle([x, y, x+w, y+104], radius=52, fill=TRACK)
        if bw > 104:
            d.rounded_rectangle([x, y, x+bw, y+104], radius=52, fill=color)
        vf = MONO(96)
        vx = x + bw + 34
        if vx + d.textlength(disp, font=vf) > x + w:  # value inside bar end
            d.text((x+bw-34, y+52), disp, font=vf, anchor="rm", fill=BG if color == ORANGE else BG)
        else:
            d.text((vx, y+52), disp, font=vf, anchor="lm", fill=color)
        y += 190
    return y

def chip_row(d, x, y, chips):
    for big, small in chips:
        w = 720
        d.rounded_rectangle([x, y, x+w, y+510], radius=70, fill=CARD, outline=TEAL, width=7)
        d.text((x+55, y+45), big, font=XB(190), fill=YELLOW)
        text_block(d, x+55, y+270, small, SB(72), DIM, w-110, 92)
        x += w + 60
    return y + 510

slides = []

# 1 hook, character right hero
img, d, x, w = base(1, "right", 2850)
y = 560
y = text_block(d, x, y, "GROK 5 BETA", XB(360), WHITE, w, 400)
y = text_block(d, x, y+30, "Skor 60, naik 25 poin. Tapi belum nomor satu, dan belum buat semua orang.", SB(118), DIM, w, 152)
chip_row(d, x, y+110, [("60", "AA Intelligence Index"), ("+25", "poin dari Grok 4.7"), ("BETA", "belum rilis umum")])
d.text((x, 3350), "GESER BUAT BACA  >>", font=MONO(92), fill=YELLOW)
slides.append(img)

# 2 AA index, character left
img, d, x, w = base(2, "left", 2250, flip=True)
y = 520
y = text_block(d, x, y, "Kalah jujur, tapi dekat", XB(210), WHITE, w, 250)
y = text_block(d, x, y+10, "Artificial Analysis, indeks v5.1.1. Grok 5 di bawah tiga rivalnya.", SB(104), DIM, w, 136)
bars(d, x, y+90, w, "AA INTELLIGENCE INDEX", [
    ("Claude Opus 5.6", 65, "65", LIGHT, "TERTINGGI"),
    ("Claude Fable 5.2", 62, "62", (120, 190, 200), None),
    ("GPT-6.3 Astra", 61, "61", (95, 170, 185), None),
    ("Grok 5 beta", 60, "60", ORANGE, None),
    ("Gemini 4 Neon", 59, "59", TEAL, None)], 65)
slides.append(img)

# 3 terminal charts, character right
img, d, x, w = base(3, "right", 2400)
y = 520
y = text_block(d, x, y, "Lompatan terminalnya gila", XB(200), WHITE, w, 240)
y = bars(d, x, y+70, w, "TERMINAL-BENCH-SCIENCE", [
    ("Grok 5 beta", 79, "79%", ORANGE, "TERTINGGI"),
    ("Grok 4.7", 13, "13%", LIGHT, None)], 79)
bars(d, x, y+110, w, "TERMINAL-BENCH 4.1", [
    ("Grok 5 beta", 68, "68%", ORANGE, "TERTINGGI"),
    ("Grok 4.7", 25, "25%", LIGHT, None)], 68)
slides.append(img)

# 4 briefcase + mesin, character left
img, d, x, w = base(4, "left", 2500)
y = 520
d.text((x, y), "1822", font=XB(430), fill=YELLOW); y += 500
y = text_block(d, x, y, "Elo AA-Briefcase, nomor satu. Sedikit di depan Claude Sonnet 5.5.", SB(108), DIM, w, 140)
for line in ["Halusinasi cuma 6 persen di AA-Omniscience.",
             "1,8 triliun parameter, dilatih 100 triliun token.",
             "11 hari di 220.000 GPU NVIDIA, stack C++ baru.",
             "Klaim vendor: unggul di benchmark engineering SpaceX dan Tesla."]:
    d.ellipse([x, y+34, x+52, y+86], fill=ORANGE)
    y = text_block(d, x+110, y, line, B(104), WHITE, w-110, 136) + 46
slides.append(img)

# 5 harga + akses, character right
img, d, x, w = base(5, "right", 2300, flip=True)
y = 520
y = text_block(d, x, y, "Murah, tapi belum bebas", XB(205), WHITE, w, 245)
d.text((x, y+40), "$1 / $3", font=XB(340), fill=YELLOW); y += 460
y = text_block(d, x, y, "per 1 jt token masuk / keluar selama beta, diskon 50 persen. Harga list $2 / $6, cache $0,20.", SB(108), DIM, w, 140)
for line in ["API cuma tim enterprise terpilih selama beta.",
             "Belum rilis umum, belum ada tanggal resminya.",
             "Konteks 576 ribu token kata dokumen beta."]:
    d.ellipse([x, y+34, x+52, y+86], fill=ORANGE)
    y = text_block(d, x+110, y, line, B(104), WHITE, w-110, 136) + 46
slides.append(img)

# 6 close, character right hero
img, d, x, w = base(6, "right", 2850)
y = 600
y = text_block(d, x, y, "Lo tim Grok 5 atau Opus skor 65?", XB(235), WHITE, w, 280)
y = text_block(d, x, y+40, "Grok 5 murah dan kencang di terminal. Opus 5.6 masih raja skor. Pilih sesuai kerjaan lo.", SB(112), DIM, w, 146)
y += 90
d.text((x, y), "Follow @peka.ai.id", font=XB(150), fill=YELLOW); y += 220
y = text_block(d, x, y, "kalau kontennya kepakai. Gabung grup WA lewat chip di bawah.", SB(104), DIM, w, 136)
y += 70
link = "BACA: S.PEKA.AI.ID/NFIXOT"
lf = B(96); lw = d.textlength(link, font=lf) + 110
assert lw <= w, lw
d.rounded_rectangle([x, y, x+lw, y+190], radius=95, fill=YELLOW)
d.text((x+55, y+95), link, font=lf, anchor="lm", fill=BG)
slides.append(img)

for i, im in enumerate(slides, 1):
    assert im.size == (4096, 4096)
    im.save(os.path.join(OUT, f"slide-{i}.png"))
    im.resize((768, 768)).save(os.path.join(OUT, "preview", f"slide-{i}.png"))
    print(i, im.size)
