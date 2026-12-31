#!/usr/bin/env python3
"""Info card v2: Peka content status, 8 Nov 2026, 20:00 WIB.

Redesigned 2026-12-31 to the anime x AI system (ANIME-DESIGN-SYSTEM.md):
yellow canvas #FFD030, halftone dots, orange sparkles/keyword #E85D00,
big black type, white rounded cards, circular character sticker,
real logo tile pasted separately. Data and layout unchanged.
"""
from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("info-card")



W, H = 1080, 1480
BG = (255, 208, 48)      # #FFD030
ORANGE = (232, 93, 0)    # #E85D00
INK = (22, 22, 22)
GREY = (107, 85, 16)
GREEN = (16, 185, 129)
CARD = (255, 255, 255)
DOT = (242, 176, 0)
BRAND = "/home/hatch/workspace/peka-content/brand"

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# halftone corner dots + orange sparkles
step = W // 30
for cx, cy in ((0, 0), (W, H)):
    for gy in range(0, H // 3, step):
        for gx in range(0, W // 3, step):
            dist = (gx * gx + gy * gy) ** 0.5
            r = step * 0.30 * max(0.0, 1 - dist / (W / 3))
            if r < 2:
                continue
            x = cx + gx if cx == 0 else cx - gx
            y = cy + gy if cy == 0 else cy - gy
            d.ellipse([x - r, y - r, x + r, y + r], fill=DOT)
for fx, fy, fr in ((0.045, 0.30, 0.020), (0.965, 0.42, 0.016),
                   (0.055, 0.72, 0.014)):
    cx, cy, r = W * fx, H * fy, W * fr
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy),
               (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k),
               (cx - r, cy), (cx - k, cy - k)], fill=ORANGE)

d.rectangle([0, 0, W, 12], fill=INK)

d.text((70, 60), "KONTEN PEKA", font=font(FB, 72), fill=INK)
d.text((70, 150), "8 November 2026 - 20:00", font=font(FR, 36), fill=GREY)
d.line([(70, 215), (740, 215)], fill=ORANGE, width=4)

# circular character sticker, top-right corner clear of the title:
# tall adult full-body figure whole inside the circle on yellow
_src = Image.open(
    BRAND + "/" + _theme_character_name()).convert("RGBA")
_char = _src.crop(_src.getchannel("A").getbbox())
_d = 240
_big = Image.new("RGB", (_d * 4, _d * 4), (255, 208, 48))
_fh = int(_d * 4 * 0.94)
_fw = int(_char.width * _fh / _char.height)
_fig = _char.resize((_fw, _fh), Image.LANCZOS)
_big.paste(_fig, ((_d * 4 - _fw) // 2, _d * 4 - _fh), _fig)
_mask = Image.new("L", (_d * 4, _d * 4), 0)
ImageDraw.Draw(_mask).ellipse([0, 0, _d * 4 - 1, _d * 4 - 1], fill=255)
_sticker = Image.new("RGBA", (_d * 4, _d * 4), (0, 0, 0, 0))
_sticker.paste(_big, (0, 0), _mask)
ImageDraw.Draw(_sticker).ellipse(
    [12, 12, _d * 4 - 12, _d * 4 - 12],
    outline=(22, 22, 22, 255), width=int(_d * 0.022) * 4)
_sticker = _sticker.resize((_d, _d), Image.LANCZOS)
img.paste(_sticker, (770, 36), _sticker)
d = ImageDraw.Draw(img)


def section(y, label):
    d.text((70, y), label, font=font(FB, 40), fill=ORANGE)
    return y + 70


def row(y, title, detail, mark, mark_color):
    d.rounded_rectangle([70, y, W - 70, y + 100], radius=18, fill=CARD,
                        outline=INK, width=4)
    d.ellipse([95, y + 30, 135, y + 70], fill=mark_color)
    if mark == "check":
        d.line([(104, y + 50), (113, y + 59), (128, y + 41)], fill=(255, 255, 255), width=5, joint="curve")
    else:
        d.polygon([(108, y + 40), (108, y + 60), (126, y + 50)], fill=(255, 208, 48))
    d.text((160, y + 14), title, font=font(FB, 34), fill=INK)
    d.text((160, y + 58), detail, font=font(FR, 26), fill=GREY)
    return y + 116


y = section(245, "SUDAH TAYANG")
y = row(y, "Kabar Harian", "iPhone storage penuh - IG, FB, Blog", "check", GREEN)
y = row(y, "Prompt Harian #18", "Skrip Reels 30 detik - IG, Threads, FB, Blog", "check", GREEN)
y = row(y, "SertiKu", "Reels jejak sertifikat - siap, posting manual", "check", GREEN)
y = row(y, "Aeternum", "Carousel FAQ website - siap, posting manual", "check", GREEN)
y = row(y, "Review Mingguan 20:00", "BUNUH Pancingan, LANJUT Gratisan + Prompt, ROMBAK HM", "check", GREEN)

y = section(y + 10, "MALAM INI")
y = row(y, "SPILL #19 - HERMES", "21:30 - 5 repo fresh", "▶", INK)
y = row(y, "Laporan Harian", "22:30 - rekap semua edisi hari ini", "▶", INK)

d.line([(70, 1270), (W - 70, 1270)], fill=ORANGE, width=4)
d.text((70, 1295), "3 rekomendasi review sudah aktif otomatis di cron.", font=font(FR, 28), fill=GREY)
d.text((70, 1350), "peka.ai.id", font=font(FB, 30), fill=INK)

# real logo tile pasted separately, bottom-right corner
_logo = Image.open(BRAND + "/peka-avatar-1080.png").convert("RGB")
_tile = _logo.resize((110, 110), Image.LANCZOS).convert("RGBA")
_tmask = Image.new("L", (110, 110), 0)
ImageDraw.Draw(_tmask).rounded_rectangle([0, 0, 109, 109], radius=24, fill=255)
_tile.putalpha(_tmask)
img.paste(_tile, (900, 1320), _tile)

out = "/home/hatch/workspace/peka-content/info-card/info-card-2026-11-08-2000.png"
img.save(out)
print("saved", out)
