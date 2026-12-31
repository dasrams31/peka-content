#!/usr/bin/env python3
"""Slides for the Peka sales post: Prompt Automation Konten Sosmed.

4 slides, 4096x4096. Redesigned 2026-12-31 to the anime x AI system
(ANIME-DESIGN-SYSTEM.md): yellow canvas #FFD030, halftone, orange
sparkles/keyword #E85D00, white rounded cards, circular character
sticker, real logo tile pasted separately. No em-dash in any text.
Usage: jualan_slides.py <out_dir>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("jualan-prompt")



YELLOW = (255, 208, 48)  # #FFD030 canvas
ORANGE = (232, 93, 0)    # #E85D00
BLACK = (22, 22, 22)
INK = (22, 22, 22)
WHITE = (255, 255, 255)
GREY = (107, 85, 16)
DOT = (242, 176, 0)
BRAND = "/home/hatch/workspace/peka-content/brand"

FONT_DIR = "/home/hatch/workspace/sertiku-poster/fonts"
MONO = "/home/hatch/workspace/peka-content/prompt/animated/assets/DejaVuSansMono-Bold.ttf"
MASCOT = "/home/hatch/workspace/peka-content/blueprint/animated/assets/mascot-keyed.png"  # legacy, unused

W = H = 4096
MARGIN = 300


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt_name, size, max_w, max_h, lh):
    while size > 40:
        fnt = font(fnt_name, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) * size * lh <= max_h:
            return fnt, lines
        size -= 6
    fnt = font(fnt_name, size)
    return fnt, wrap(draw, text, fnt, max_w)


def chip(draw, x, y, text, fnt, fg, bg, pad_x=64, pad_y=36, outline=None, width=None):
    tw = draw.textlength(text, font=fnt)
    w = width or (tw + pad_x * 2)
    h = fnt.size + pad_y * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg,
                           outline=outline or INK, width=8)
    draw.text((x + (w - tw) / 2, y + pad_y - 8), text, font=fnt, fill=fg)
    return w, h


def mascot(draw, base, x, y, size=260):
    if not os.path.exists(MASCOT):
        return
    m = Image.open(MASCOT).convert("RGBA").resize((size, size), Image.LANCZOS)
    base.paste(m, (x, y), m)


_char_cache = None
_logo_cache = None


def anime_canvas():
    img = Image.new("RGB", (W, H), YELLOW)
    d = ImageDraw.Draw(img)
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
                       (0.055, 0.72, 0.014), (0.95, 0.80, 0.020)):
        cx, cy, r = W * fx, H * fy, W * fr
        k = r * 0.22
        d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy),
                   (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k),
                   (cx - r, cy), (cx - k, cy - k)], fill=ORANGE)
    return img, d


def character_sticker(img, x, y, d_px):
    global _char_cache
    if _char_cache is None:
        _src = Image.open(
            BRAND + "/" + _theme_character_name()
        ).convert("RGBA")
        _char_cache = _src.crop(_src.getchannel("A").getbbox())
    ss = 4
    # Tall adult full-body figure whole inside the sticker circle.
    big = Image.new("RGB", (d_px * ss, d_px * ss), (255, 208, 48))
    fh = int(d_px * ss * 0.94)
    fw = int(_char_cache.width * fh / _char_cache.height)
    _fig = _char_cache.resize((fw, fh), Image.LANCZOS)
    big.paste(_fig, ((d_px * ss - fw) // 2, d_px * ss - fh), _fig)
    mask = Image.new("L", (d_px * ss, d_px * ss), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, d_px * ss - 1, d_px * ss - 1], fill=255)
    sticker = Image.new("RGBA", (d_px * ss, d_px * ss), (0, 0, 0, 0))
    sticker.paste(big, (0, 0), mask)
    ImageDraw.Draw(sticker).ellipse(
        [ss * 3, ss * 3, d_px * ss - ss * 3, d_px * ss - ss * 3],
        outline=(22, 22, 22, 255), width=max(4, int(d_px * 0.022)) * ss)
    sticker = sticker.resize((d_px, d_px), Image.LANCZOS)
    img.paste(sticker, (int(x), int(y)), sticker)


def logo_tile(img, x, y, size_px):
    global _logo_cache
    if _logo_cache is None:
        _logo_cache = Image.open(BRAND + "/peka-avatar-1080.png").convert("RGB")
    tile = _logo_cache.resize((size_px, size_px), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (size_px, size_px), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size_px - 1, size_px - 1], radius=int(size_px * 0.22), fill=255)
    tile.putalpha(mask)
    img.paste(tile, (int(x), int(y)), tile)


def slide1(out):
    img, d = anime_canvas()
    f_chip = font("Poppins-Bold.ttf", 92)
    chip(d, MARGIN, MARGIN, "JUALAN SPESIAL", f_chip, WHITE, ORANGE)
    character_sticker(img, 3096, 260, 700)
    d = ImageDraw.Draw(img)
    f_head = font("Poppins-ExtraBold.ttf", 330)
    y = 1080
    for line in ["AUTOMATION", "KONTEN SOSMED", "DI MUSE AI."]:
        d.text((MARGIN, y), line, font=f_head,
               fill=ORANGE if line.startswith("DI ") else INK)
        y += 345
    f_sub, lines = fit_lines(d, "Prompt 7 fase siap salin. Paste ke Muse baru, ikuti fasenya, sistemnya jalan tiap hari.",
                             "Poppins-SemiBold.ttf", 118, W - 2 * MARGIN, 620, 1.35)
    y = 2300
    for ln in lines:
        d.text((MARGIN, y), ln, font=f_sub, fill=INK)
        y += int(f_sub.size * 1.35)
    f_price = font("Poppins-Bold.ttf", 120)
    w1, _ = chip(d, MARGIN, 3120, "RP75.000", f_price, WHITE, ORANGE)
    chip(d, MARGIN + w1 + 48, 3120, "SEKALI BAYAR", f_price, INK, WHITE, outline=INK)
    d.text((MARGIN, H - 340), "@PEKA.AI.ID", font=font("Poppins-Bold.ttf", 96), fill=INK)
    logo_tile(img, W - MARGIN - 220, H - 520, 220)
    img.save(out)


def slide2(out):
    img, d = anime_canvas()
    d.text((MARGIN, 330), "ISI PROMPTNYA", font=font("Poppins-Bold.ttf", 120), fill=INK)
    character_sticker(img, 3336, 140, 460)
    d = ImageDraw.Draw(img)
    rows = [
        "Fondasi brand dan akun",
        "Struktur folder dan file kunci",
        "Aturan main yang terkunci",
        "Pilar konten dan resep satu edisi",
        "Generator visual dan reel animasi",
        "Posting, cron, dan guard anti-dobel",
        "Learning loop dan lampiran template",
    ]
    y = 640
    for i, row in enumerate(rows, 1):
        d.rounded_rectangle([MARGIN, y - 40, W - MARGIN, y + 210], radius=56,
                            fill=WHITE, outline=INK, width=8)
        d.rounded_rectangle([MARGIN + 48, y, MARGIN + 218, y + 170], radius=36, fill=ORANGE)
        f_num = font("Poppins-ExtraBold.ttf", 104)
        num = str(i)
        nw = d.textlength(num, font=f_num)
        d.text((MARGIN + 48 + (170 - nw) / 2, y + 24), num, font=f_num, fill=WHITE)
        f_txt = font("Poppins-SemiBold.ttf", 108)
        d.text((MARGIN + 288, y + 26), row, font=f_txt, fill=INK)
        y += 440
    d.text((MARGIN, H - 340), "7 FASE, DARI NOL SAMPAI JALAN.", font=font("Poppins-Bold.ttf", 84), fill=GREY)
    logo_tile(img, W - MARGIN - 200, H - 500, 200)
    img.save(out)


def slide3(out):
    img, d = anime_canvas()
    d.text((MARGIN, 330), "CARA BELI", font=font("Poppins-Bold.ttf", 120), fill=INK)
    character_sticker(img, 3336, 140, 460)
    d = ImageDraw.Draw(img)
    steps = [
        ("1", "Beli akun Muse Spark Lifetime, 24 ribu."),
        ("2", "Beli prompt 7 fase, 75 ribu."),
        ("3", "Paste promptnya ke Muse baru, automation jalan."),
    ]
    y = 640
    for num, text in steps:
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + 640], radius=72, fill=WHITE,
                            outline=INK, width=8)
        f_num = font("Poppins-ExtraBold.ttf", 200)
        f_txt, lines = fit_lines(d, text, "Poppins-SemiBold.ttf", 128, W - 2 * MARGIN - 420, 480, 1.3)
        block_h = len(lines) * int(f_txt.size * 1.3)
        d.text((MARGIN + 80, y + (640 - 200) // 2 - 20), num, font=f_num, fill=ORANGE)
        ty = y + (640 - block_h) // 2
        for ln in lines:
            d.text((MARGIN + 360, ty), ln, font=f_txt, fill=INK)
            ty += int(f_txt.size * 1.3)
        y += 740
    d.text((MARGIN, H - 340), "Beli akun Muse bisa DM, atau di bot dan web.",
           font=font("Poppins-Bold.ttf", 92), fill=INK)
    logo_tile(img, W - MARGIN - 200, H - 500, 200)
    img.save(out)


def slide4(out, shortlink):
    img, d = anime_canvas()
    character_sticker(img, 3036, 820, 760)
    d = ImageDraw.Draw(img)
    f_head = font("Poppins-ExtraBold.ttf", 340)
    y = 900
    for line in ["MULAI", "MALAM INI."]:
        d.text((MARGIN, y), line, font=f_head,
               fill=ORANGE if line.startswith("MALAM") else INK)
        y += 355
    f_mono = font("DejaVuSansMono-Bold.ttf", 118) if False else ImageFont.truetype(MONO, 118)
    label = shortlink
    tw = d.textlength(label, font=f_mono)
    bw, bh = tw + 160, 280
    bx, by = MARGIN, 1980
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=48, fill=WHITE,
                        outline=INK, width=10)
    d.text((bx + 80, by + 72), label, font=f_mono, fill=INK)
    f_band = font("Poppins-Bold.ttf", 104)
    w1, _ = chip(d, MARGIN, 2480, "FOLLOW @PEKA.AI.ID", f_band, WHITE, ORANGE)
    d.text((MARGIN, H - 520), "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG",
           font=font("Poppins-Bold.ttf", 80), fill=GREY)
    d.text((MARGIN, H - 380), "Save dan share kalau berguna.",
           font=font("Poppins-SemiBold.ttf", 88), fill=GREY)
    logo_tile(img, W - MARGIN - 220, H - 520, 220)
    img.save(out)


def main():
    out_dir = sys.argv[1]
    shortlink = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    slide1(os.path.join(out_dir, "slide-01.png"))
    slide2(os.path.join(out_dir, "slide-02.png"))
    slide3(os.path.join(out_dir, "slide-03.png"))
    slide4(os.path.join(out_dir, "slide-04.png"), shortlink)
    print("slides done:", out_dir)


main()
