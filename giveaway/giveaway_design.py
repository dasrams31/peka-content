#!/usr/bin/env python3
"""Giveaway Malam Minggu carousel generator v2 (3 slides, 2048x2048).

Usage: python3 giveaway_design.py <spec.json>
Spec fields: series, prize_top, prize_bottom, subline, subline2,
deadline_line, requirements[], note, deadline_lines[], announce_lines[],
closing, out_dir.
Brand (redesigned 2026-12-31, ANIME-DESIGN-SYSTEM.md): yellow canvas
#FFD030, halftone dots, orange sparkles #E85D00, big black type, white
rounded cards with black borders, circular character sticker top-right,
real logo tile pasted separately in the lockup, locked footer.
"""
import json
import sys

from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("giveaway")



YELLOW = (255, 208, 48)  # #FFD030 canvas
ORANGE = (232, 93, 0)    # #E85D00 keyword accent
BLACK = (22, 22, 22)
CARD = (255, 255, 255)
BORDER = (22, 22, 22)
WHITE = (255, 255, 255)
GRAY = (107, 85, 16)
HAIRLINE = (196, 152, 44)
FOOTDIM = (90, 70, 10)
DOT = (242, 176, 0)
BRAND = "/home/hatch/workspace/peka-content/brand"

FD = "/home/hatch/workspace/sertiku-poster/fonts/"
PX = FD + "Poppins-ExtraBold.ttf"
PB = FD + "Poppins-Bold.ttf"
PS = FD + "Poppins-SemiBold.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FMB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

W = 2048
MARGIN = 110
INNER = W - 2 * MARGIN


def F(path, sz):
    return ImageFont.truetype(path, sz)


def fit_font(d, text, path, max_w, start, floor=40):
    sz = start
    while sz > floor:
        f = F(path, sz)
        if d.textlength(text, font=f) <= max_w:
            return f
        sz -= 8
    return F(path, floor)


def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --- anime style helpers ---

def anime_canvas():
    """Yellow canvas with halftone corner dots and orange sparkles."""
    img = Image.new("RGB", (W, W), YELLOW)
    d = ImageDraw.Draw(img)
    step = W // 30
    for cx, cy in ((0, 0), (W, W)):
        for gy in range(0, W // 3, step):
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
        cx, cy, r = W * fx, W * fy, W * fr
        k = r * 0.22
        d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy),
                   (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k),
                   (cx - r, cy), (cx - k, cy - k)], fill=ORANGE)
    return img, d


_char_cache = None
_logo_cache = None


def character_sticker(img, x, y, d_px):
    """Circular character sticker with black border; (x, y) top-left."""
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


def lockup(img, cy, mh, color, chip=None):
    """Real logo tile + peka.ai.id, right edge x=1938. `chip` kept for
    call compatibility; the tile is already a black rounded square."""
    global _logo_cache
    if _logo_cache is None:
        _logo_cache = Image.open(BRAND + "/peka-avatar-1080.png").convert("RGB")
    d = ImageDraw.Draw(img)
    tf = F(FMB, int(mh * 0.72))
    label = "peka.ai.id"
    ascent, descent = tf.getmetrics()
    tx = 1938 - d.textlength(label, font=tf)
    ty = cy - (ascent + descent) // 2
    mx, my = int(tx - 26 - mh), cy - mh // 2
    tile = _logo_cache.resize((mh, mh), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (mh, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, mh - 1, mh - 1], radius=int(mh * 0.22), fill=255)
    tile.putalpha(mask)
    img.paste(tile, (mx, my), tile)
    d.text((tx, ty), label, font=tf, fill=color)


def footer(d, page, total, color):
    d.text((MARGIN, 1932), "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG",
           font=F(FM, 40), fill=color)
    t = f"{page}/{total}"
    d.text((1938 - d.textlength(t, font=F(FMB, 44)), 1926), t, font=F(FMB, 44), fill=color)


def pill(d, x, y, text, font, fill, txt_color):
    tw = d.textlength(text, font=font)
    h = 88
    d.rounded_rectangle([x, y, x + tw + 64, y + h], radius=h // 2, fill=fill,
                        outline=BLACK, width=4)
    d.text((x + 32, y + h // 2 - 30), text, font=font, fill=txt_color)
    return x + tw + 64


def slide1(spec):
    img, d = anime_canvas()
    lockup(img, 150, 108, BLACK)
    d = ImageDraw.Draw(img)
    d.text((MARGIN, 116), "GIVEAWAY MALAM MINGGU", font=F(FMB, 60), fill=BLACK)
    kw = d.textlength("GIVEAWAY MALAM MINGGU", font=F(FMB, 60))
    pill(d, MARGIN + kw + 40, 104, spec["series"], F(FMB, 52), ORANGE, WHITE)
    # headline width capped so it clears the corner character sticker
    gf = fit_font(d, "GIVEAWAY", PX, INNER - 420, 320)
    d.text((MARGIN, 320), "GIVEAWAY", font=gf, fill=BLACK)
    character_sticker(img, 1558, 300, 380)
    d = ImageDraw.Draw(img)
    # prize panel
    py0, py1 = 690, 1332
    d.rounded_rectangle([MARGIN, py0, W - MARGIN, py1], radius=48, fill=CARD,
                        outline=BLACK, width=8)
    d.text((MARGIN + 84, py0 + 58), "HADIAH UTAMA BUAT 2 PEMENANG", font=F(FMB, 48), fill=ORANGE)
    d.line([MARGIN + 84, py0 + 148, W - MARGIN - 84, py0 + 148], fill=HAIRLINE, width=4)
    pf1 = fit_font(d, spec["prize_top"], PX, INNER - 168, 240)
    d.text((MARGIN + 84, py0 + 182), spec["prize_top"], font=pf1, fill=BLACK)
    pf2 = fit_font(d, spec["prize_bottom"], PX, INNER - 560, 185)
    d.text((MARGIN + 84, py0 + 420), spec["prize_bottom"], font=pf2, fill=BLACK)
    pill(d, W - MARGIN - 84 - 300, py0 + 440, "GRATIS", F(FMB, 56), ORANGE, WHITE)
    y = 1416
    for line in wrap(d, spec["subline"], F(PS, 64), INNER):
        d.text((MARGIN, y), line, font=F(PS, 64), fill=BLACK)
        y += 90
    d.text((MARGIN, y + 14), spec["subline2"], font=F(PS, 58), fill=GRAY)
    d.line([MARGIN, 1712, W - MARGIN, 1712], fill=HAIRLINE, width=3)
    d.text((MARGIN, 1752), spec["deadline_line"], font=F(FM, 46), fill=GRAY)
    gt = "GESER ->"
    gf2 = F(PB, 66)
    d.text((1938 - d.textlength(gt, font=gf2), 1740), gt, font=gf2, fill=ORANGE)
    footer(d, 1, 3, GRAY)
    return img


def slide2(spec):
    img, d = anime_canvas()
    lockup(img, 150, 108, BLACK)
    d = ImageDraw.Draw(img)
    d.text((MARGIN, 116), "SYARAT IKUT", font=F(FMB, 60), fill=BLACK)
    tf = fit_font(d, "CARA IKUTNYA", PX, INNER - 420, 190)
    d.text((MARGIN, 236), "CARA IKUTNYA", font=tf, fill=BLACK)
    character_sticker(img, 1598, 220, 340)
    d = ImageDraw.Draw(img)
    d.text((MARGIN, 472), "Lima langkah, dua menit beres.", font=F(PS, 60), fill=BLACK)
    y = 600
    rf = F(PS, 62)
    for i, req in enumerate(spec["requirements"], 1):
        lines = wrap(d, req, rf, INNER - 320)
        rh = max(152, 48 + len(lines) * 84)
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + rh], radius=36, fill=CARD,
                            outline=BLACK, width=6)
        cx, cy, r = MARGIN + 108, y + rh // 2, 48
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE)
        nf = F(PX, 56)
        nw = d.textlength(str(i), font=nf)
        d.text((cx - nw / 2, cy - 42), str(i), font=nf, fill=WHITE)
        ly = y + (rh - len(lines) * 84) // 2 + 4
        for line in lines:
            d.text((MARGIN + 250, ly), line, font=rf, fill=BLACK)
            ly += 84
        y += rh + 30
    ny = y + 26
    for line in wrap(d, spec["note"], F(FM, 44), INNER):
        d.text((MARGIN, ny), line, font=F(FM, 44), fill=BLACK)
        ny += 62
    footer(d, 2, 3, FOOTDIM)
    return img


def info_card(d, y, label, lines):
    h = 362
    d.rounded_rectangle([MARGIN, y, W - MARGIN, y + h], radius=40, fill=CARD, outline=BORDER, width=6)
    d.text((MARGIN + 64, y + 50), label, font=F(FMB, 50), fill=ORANGE)
    ly = y + 126
    for line in lines:
        lf = fit_font(d, line, PB, INNER - 128, 80, floor=58)
        d.text((MARGIN + 64, ly), line, font=lf, fill=BLACK)
        ly += 108
    return y + h


def slide3(spec):
    img, d = anime_canvas()
    lockup(img, 150, 108, BLACK)
    d = ImageDraw.Draw(img)
    d.text((MARGIN, 116), "DEADLINE + PENGUMUMAN", font=F(FMB, 60), fill=BLACK)
    tf = fit_font(d, "CATAT TANGGALNYA", PX, INNER - 380, 175)
    d.text((MARGIN, 236), "CATAT TANGGALNYA", font=tf, fill=BLACK)
    character_sticker(img, 1638, 210, 300)
    d = ImageDraw.Draw(img)
    y = info_card(d, 520, "DEADLINE IKUT", spec["deadline_lines"])
    y = info_card(d, y + 44, "PENGUMUMAN PEMENANG", spec["announce_lines"])
    cy0 = y + 58
    d.rounded_rectangle([MARGIN, cy0, W - MARGIN, cy0 + 430], radius=48, fill=BLACK)
    cf = fit_font(d, "GABUNG GRUP WHATSAPP", PX, INNER - 160, 118)
    d.text((MARGIN + 80, cy0 + 64), "GABUNG GRUP WHATSAPP", font=cf, fill=WHITE)
    uf = fit_font(d, "s.peka.ai.id/gabung", PX, INNER - 160, 118)
    d.text((MARGIN + 80, cy0 + 224), "s.peka.ai.id/gabung", font=uf, fill=YELLOW)
    d.text((MARGIN, cy0 + 500), spec["closing"], font=F(PS, 58), fill=GRAY)
    footer(d, 3, 3, GRAY)
    return img


def main():
    spec = json.load(open(sys.argv[1]))
    out = spec["out_dir"]
    slide1(spec).save(f"{out}/giveaway-01.png")
    slide2(spec).save(f"{out}/giveaway-02.png")
    slide3(spec).save(f"{out}/giveaway-03.png")
    print("OK", out)


if __name__ == "__main__":
    main()
