#!/usr/bin/env python3
"""Prompt Harian carousel generator (2 slides, 4096x4096).

Reference card layout (locked 31 Dec 2026, see
../ANIME-DESIGN-SYSTEM.md "Reference card layout"): bright yellow
#FFD030 canvas, a large anime character panel occupying the right
third on a cream curved shape, all text narrowed to the left two
thirds (never under the character), giant black/orange type,
halftone dots and sparkles, and the small real Peka logo tile
bottom left. The character panel and its cream shape run full
bleed to the bottom edge, never cut by a footer or bottom band
(locked 31 Dec 2026). No small circular character sticker.
Slide 1 is the poster cover (giant type + chat-bubble teaser in the left
column), slide 2 is the dense full-prompt slide (clean, no large
panel, per the dense-slide rule).

Usage: python3 prompt_harian.py <spec.json>
Spec: {"episode": 1, "category": "KONTEN", "title": "...", "prompt": "...",
       "tips": ["...", "...", "..."], "out_dir": "/abs/path"}
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 4096
ANIME_YELLOW = (255, 208, 48)  # #FFD030
ORANGE = (232, 93, 0)  # #E85D00
YELLOW = ANIME_YELLOW
BLACK = (17, 17, 17)
INK = (22, 22, 22)
CREAM = (255, 248, 231)
WHITE = (255, 255, 255)
GRAY = (74, 64, 44)

# Reference card geometry: text in the left two thirds, character
# panel on the right third, clear of the character's waving hand.
TEXT_X = 220
TEXT_W = 2140
TEXT_RIGHT = TEXT_X + TEXT_W  # 2360
PANEL_X = 2200
PANEL_W = 1980

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FMB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def f(sz):
    return ImageFont.truetype(FB, sz)


def fr(sz):
    return ImageFont.truetype(FR, sz)


def mono(sz, bold=False):
    return ImageFont.truetype(FMB if bold else FM, sz)


# --- brand assets: real logo tile + anime character panel art ---
_BRAND = "/home/hatch/workspace/peka-content/brand"
_logo_tile = Image.open(f"{_BRAND}/peka-avatar-1080.png").convert("RGB")
_cutout_cache = {}


def _cutout(name):
    """Character art with its yellow background keyed out.

    The source PNGs are RGB on a flat yellow backdrop. Yellow pixels
    connected to the top/left/right borders (plus the bottom
    corners, so the mascot stem touching the bottom edge survives)
    are background; small enclosed yellow pockets inside hair loops
    are background too, while the large yellow mascot components of
    the hug-logo art are kept. Alpha is eroded and feathered to
    kill the yellow fringe.
    """
    if name in _cutout_cache:
        return _cutout_cache[name]
    import numpy as np
    from scipy import ndimage

    im = Image.open(f"{_BRAND}/{name}").convert("RGB")
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    yellow = (r > 200) & (g > 170) & (b < 140) & ((r - b) > 110) & ((g - b) > 80)
    lab, _ = ndimage.label(yellow)
    sizes = np.bincount(lab.ravel())
    h, w = yellow.shape
    border = set(np.unique(lab[0, :])) | set(np.unique(lab[:, 0])) \
        | set(np.unique(lab[:, w - 1])) \
        | set(np.unique(lab[h - 1, :500])) \
        | set(np.unique(lab[h - 1, w - 400:]))
    border.discard(0)
    keep = set()
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        if sl is None or sizes[i] < 5000:
            continue
        area = (sl[0].stop - sl[0].start) * (sl[1].stop - sl[1].start)
        if sizes[i] >= 25000 or sizes[i] / area > 0.7:
            keep.add(i)
    bg = np.isin(lab, list(border)) | (yellow & ~np.isin(lab, list(keep)))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    alpha = ndimage.binary_erosion(alpha > 0, iterations=2).astype(np.uint8) * 255
    alpha = np.asarray(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.5)))
    out = Image.fromarray(np.dstack([np.asarray(im), alpha]), "RGBA")
    _cutout_cache[name] = out
    return out


def lockup(img, cy, mh, color, chip=None):
    """Real Peka logo tile (pasted, never generated) + 'peka.ai.id',
    right edge at x=3876. Kept for the dense slide 2 header; the
    poster cover uses logo_small() bottom left instead."""
    d = ImageDraw.Draw(img)
    tf = f(int(mh * 0.74))
    label = "peka.ai.id"
    ascent, descent = tf.getmetrics()
    tx = 3876 - d.textlength(label, font=tf)
    ty = cy - (ascent + descent) // 2
    mx = int(tx - 52 - mh)
    my = cy - mh // 2
    if chip is not None:
        pad = 40
        d.rounded_rectangle([mx - pad, my - pad, 3876 + pad, my + mh + pad],
                            radius=68, fill=WHITE, outline=INK, width=10)
    tile = _logo_tile.resize((mh, mh), Image.LANCZOS)
    mask = Image.new("L", (mh, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mh, mh],
                                           radius=int(mh * 0.22), fill=255)
    img.paste(tile, (mx, my), mask)
    d.rounded_rectangle([mx, my, mx + mh, my + mh], radius=int(mh * 0.22),
                        outline=INK if chip is not None else color,
                        width=max(4, mh // 28))
    d.text((tx, ty), label, font=tf, fill=color)


def logo_small(img, x=TEXT_X, y=S - 256, mh=170):
    """Small real logo tile + 'Peka AI | @peka.ai.id', bottom left,
    per the reference card and the closing logo size rule."""
    d = ImageDraw.Draw(img)
    tile = _logo_tile.resize((mh, mh), Image.LANCZOS)
    mask = Image.new("L", (mh, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mh, mh],
                                           radius=int(mh * 0.22), fill=255)
    img.paste(tile, (x, y), mask)
    d.rounded_rectangle([x, y, x + mh, y + mh], radius=int(mh * 0.22),
                        outline=INK, width=6)
    tx = x + mh + 44
    ty = y + (mh - 128) // 2
    d.text((tx, ty), "Peka ", font=f(104), fill=INK)
    tx += d.textlength("Peka ", font=f(104))
    d.text((tx, ty), "AI", font=f(104), fill=ORANGE)
    tx += d.textlength("AI", font=f(104)) + 36
    d.line([tx, ty + 8, tx, ty + 116], fill=INK, width=6)
    d.text((tx + 36, ty + 10), "@peka.ai.id", font=fr(92), fill=INK)


def halftone(img, x0, y0, cols, rows, spacing=118):
    """Manga halftone dot cluster; dot radius grows diagonally."""
    d = ImageDraw.Draw(img)
    dot = (244, 166, 32)
    for j in range(rows):
        for i in range(cols):
            r = 10 + 22 * (i + j) / max(1, cols + rows - 2)
            cx, cy = x0 + i * spacing, y0 + j * spacing
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=dot)


def sparkle(d, cx, cy, r, fill=ORANGE):
    """Four-point anime sparkle with a black sticker outline."""
    pts = [(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
           (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
           (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
           (cx - r * 0.22, cy - r * 0.22)]
    d.polygon(pts, fill=fill, outline=INK, width=max(4, r // 14))


def character_panel(img, hug=False, top=200):
    """Large anime character panel on the right third, over a cream
    curved shape, per the reference card. Draw this first, then the
    left-column text (which never crosses TEXT_RIGHT).

    Full bleed to the bottom edge (locked 31 Dec 2026): the cream
    shape behind her and the character herself both run to the
    bottom edge of the canvas, never cut by a footer line, bottom
    band, or cream wave in front of her waist. The square source
    art is centre-cropped and scaled tall, bottom-anchored with a
    small overshoot, so her torso exits at the canvas edge itself
    while her left edge stays clear of the text column; the join
    footer and logo live in the clean bottom-left column."""
    d = ImageDraw.Draw(img)
    # Cream curved shape sweeping in from the right edge and past
    # the bottom edge, with a thin orange arc on its leading edge.
    d.ellipse([2450, 850, 5500, 4900], fill=CREAM)
    d.arc([2382, 782, 5432, 4832], start=90, end=270, fill=ORANGE, width=10)
    art = _cutout("peka-anime-character-hug-logo.png" if hug
                  else "peka-anime-character.png")
    # Centre crop drops the far hand/mascot edge so the panel can
    # scale tall without running under the text column.
    cl, cr = (0.15, 0.88) if hug else (0.17, 0.88)
    art = art.crop((int(art.width * cl), 0, int(art.width * cr), art.height))
    height = 3400
    width = int(art.width * height / art.height)
    art = art.resize((width, height), Image.LANCZOS)
    img.paste(art, (2400, S + 24 - height), art)
    halftone(img, 3360, 90, cols=5, rows=2)
    d = ImageDraw.Draw(img)
    sparkle(d, 3880, 210, 52)
    sparkle(d, 2540, 540, 46)


_KEYWORDS = {"GRATIS", "GRATISAN", "SELAMANYA"}


def text_highlight(d, xy, text, font, base=INK, accent=ORANGE):
    """Draw text with numbers and keywords in orange, the rest in base."""
    x, y = xy
    space = d.textlength(" ", font=font)
    for word in text.split(" "):
        hot = (any(c.isdigit() for c in word)
               or word.strip(".,:;!").upper() in _KEYWORDS)
        d.text((x, y), word, font=font, fill=accent if hot else base)
        x += d.textlength(word, font=font) + space
    return x


def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_size(d, text, start, max_w, min_size=60):
    """Largest font size <= start whose single line fits max_w."""
    size = start
    while size > min_size and d.textlength(text, font=f(size)) > max_w:
        size -= 8
    return size


def pill(d, x, y, text, font, fill=None, txt=None, outline=None, pad_x=68, pad_y=32):
    tw = d.textlength(text, font=font)
    ascent, descent = font.getmetrics()
    th = ascent + descent
    box = [x, y, x + tw + pad_x * 2, y + th + pad_y * 2]
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill, outline=outline, width=10 if outline else 2)
    d.text((x + pad_x, y + pad_y - 4), text, font=font, fill=txt)
    return box[2]


def slide1(spec):
    img = Image.new("RGB", (S, S), ANIME_YELLOW)
    character_panel(img, hug=False, top=200)
    halftone(img, 60, 40, cols=7, rows=2)
    d = ImageDraw.Draw(img)

    # chips row, shrunk to stay inside the left column
    chip1 = f"EDISI #{spec['episode']:02d}"
    chip2 = spec["category"].upper()
    size = 104
    while size > 68:
        w = d.textlength(chip1, font=f(size)) + 136 + 52 \
            + d.textlength(chip2, font=f(size)) + 136
        if w <= TEXT_W:
            break
        size -= 8
    x = pill(d, TEXT_X, 220, chip1, f(size), fill=BLACK, txt=ANIME_YELLOW)
    pill(d, x + 52, 220, chip2, f(size), fill=WHITE, txt=INK, outline=INK)

    # giant type, narrowed to the left two thirds; the episode
    # number is the giant orange keyword of this pillar
    gsize = fit_size(d, "PROMPT", 520, TEXT_W, min_size=360)
    y = 520
    d.text((TEXT_X - 12, y), "PROMPT", font=f(gsize), fill=INK)
    y += int(gsize * 1.16)
    d.text((TEXT_X - 12 + 12, y + 12), "HARIAN", font=f(gsize), fill=INK)
    d.text((TEXT_X - 12, y), "HARIAN", font=f(gsize), fill=ORANGE)
    y += int(gsize * 1.24)
    d.line([TEXT_X, y, TEXT_X + 1500, y - 26], fill=ORANGE, width=26)
    y += 84

    # use-case headline in the left column
    hl = wrap(d, spec["title"], f(156), TEXT_W)
    if len(hl) > 3:
        hl = wrap(d, spec["title"], f(132), TEXT_W)
    if len(hl) > 3:
        raise SystemExit("OVERFLOW: title wraps to >3 lines")
    tsize = 156 if len(wrap(d, spec["title"], f(156), TEXT_W)) <= 3 else 132
    for ln in hl:
        text_highlight(d, (TEXT_X, y), ln, f(tsize), base=INK)
        y += int(tsize * 1.28)
    y += 56

    # tilted chat bubble teaser, left column width
    bw, bh = TEXT_W - 60, 640
    layer = Image.new("RGBA", (bw + 160, bh + 160), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([80, 80, 80 + bw, 80 + bh], radius=108, fill=WHITE,
                         outline=INK, width=14)
    ld.polygon([(360, 80 + bh - 4), (660, 80 + bh - 4), (430, 80 + bh + 124)], fill=WHITE)
    ld.line([(360, 80 + bh - 4), (430, 80 + bh + 124)], fill=INK, width=12)
    ld.line([(660, 80 + bh - 4), (430, 80 + bh + 124)], fill=INK, width=12)
    tag = "ISI PROMPT-NYA"
    tag_w = ld.textlength(tag, font=f(80)) + 152
    ld.rounded_rectangle([80, 80, 80 + tag_w, 236], radius=48, fill=BLACK)
    ld.text((156, 116), tag, font=f(80), fill=ANIME_YELLOW)
    teaser = spec["prompt"]
    if len(teaser) > 118:
        teaser = teaser[:118].rsplit(" ", 1)[0] + "..."
    tl = wrap(ld, teaser, mono(88), bw - 220)
    ty = 300
    for ln in tl[:3]:
        text_highlight(ld, (190, ty), ln, mono(88), base=INK)
        ty += 122
    layer = layer.rotate(2, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (TEXT_X - 40, y), layer)
    y += bh + 220

    # footer block in the left column, clear of the panel: geser
    # line, gabung shortlink, small logo bottom left
    d = ImageDraw.Draw(img)
    geser = "GESER BUAT PROMPTNYA →"
    d.text((TEXT_X, y), geser,
           font=f(fit_size(d, geser, 116, TEXT_W)), fill=INK)
    y += 168
    d.text((TEXT_X, y), "Gabung: s.peka.ai.id/gabung",
           font=mono(76, bold=True), fill=ORANGE)
    logo_small(img)
    sparkle(d, 2240, 3720, 44)
    return img


def slide2(spec):
    """Dense slide: full prompt bubble, clean, no large panel (it
    would crowd the prompt text), small logo lockup top right."""
    img = Image.new("RGB", (S, S), ANIME_YELLOW)
    halftone(img, 60, 56, cols=12, rows=2)
    halftone(img, 3220, 56, cols=7, rows=3)
    d = ImageDraw.Draw(img)
    lockup(img, cy=240, mh=180, color=INK)

    pill(d, 220, 600, "PROMPT SIAP SALIN", f(104), fill=BLACK, txt=ANIME_YELLOW)

    # prompt bubble, auto-fit font
    box_x, box_w = 220, 3656
    size = 100
    while size > 68:
        pf = mono(size, bold=True)
        lines = wrap(d, spec["prompt"], pf, box_w - 260)
        need = len(lines) * int(size * 1.42) + 430
        if need <= 1840:
            break
        size -= 6
    else:
        raise SystemExit("OVERFLOW: prompt too long for the bubble")
    box_y = 940
    box_h = need
    d.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=112,
                        fill=WHITE, outline=INK, width=14)
    d.polygon([(box_x + 260, box_y + box_h - 4), (box_x + 600, box_y + box_h - 4),
               (box_x + 350, box_y + box_h + 128)], fill=WHITE)
    d.line([(box_x + 260, box_y + box_h - 4), (box_x + 350, box_y + box_h + 128)],
           fill=INK, width=12)
    d.line([(box_x + 600, box_y + box_h - 4), (box_x + 350, box_y + box_h + 128)],
           fill=INK, width=12)
    # copy glyph lives in the band above the text so it never touches it;
    # the band also carries its label (it used to be empty except for the
    # glyph, which read as a mistake on the render).
    gx, gy = box_x + box_w - 380, box_y + 72
    d.rounded_rectangle([gx + 52, gy, gx + 192, gy + 140], radius=24, outline=INK, width=14)
    d.rounded_rectangle([gx, gy + 52, gx + 140, gy + 192], radius=24, outline=INK, width=14, fill=WHITE)
    d.text((box_x + 130, box_y + 110), "SALIN PROMPT INI", font=mono(88, bold=True), fill=INK)
    ty = box_y + 320
    for ln in lines:
        text_highlight(d, (box_x + 130, ty), ln, pf, base=INK)
        ty += int(size * 1.42)

    # tips (gaps widened so a short prompt does not leave a ~450px
    # void between the last tip and the footer hairline)
    y = box_y + box_h + 320
    d.text((220, y), "CARA PAKAI", font=f(104), fill=INK)
    y += 184
    for tip in spec["tips"][:3]:
        tl = wrap(d, tip, fr(112), 3380)
        d.rectangle([220, y + 44, 284, y + 108], fill=ORANGE, outline=INK, width=6)
        for ln in tl:
            text_highlight(d, (370, y), ln, fr(112), base=INK)
            y += 148
        y += 72

    # footer trigger
    d.line([220, S - 600, 3876, S - 600], fill=ORANGE, width=8)
    text_highlight(d, (220, S - 490),
                   "Udah nyoba? Spill hasilnya di komentar.", f(124), base=INK)
    foot = f"Prompt Harian #{spec['episode']:02d} - besok 12:30"
    d.text((220, S - 280), foot, font=fr(92), fill=GRAY)
    join = "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG"
    d.text((3876 - d.textlength(join, font=mono(68, bold=True)), S - 270),
           join, font=mono(68, bold=True), fill=ORANGE)

    sparkle(d, 2050, 700, 54)
    sparkle(d, 300, 470, 40)
    return img


def main():
    spec = json.load(open(sys.argv[1]))
    out = spec["out_dir"]
    os.makedirs(out, exist_ok=True)
    slide1(spec).save(f"{out}/prompt-01.png")
    slide2(spec).save(f"{out}/prompt-02.png")
    print("OK", out)


if __name__ == "__main__":
    main()
