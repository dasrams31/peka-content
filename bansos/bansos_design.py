#!/usr/bin/env python3
"""Bansos carousel generator (3 slides, 4096x4096).

Reference card layout (locked 31 Dec 2026, see
../ANIME-DESIGN-SYSTEM.md "Reference card layout"): bright yellow
#FFD030 canvas, a large anime character panel occupying the right
third on a cream curved shape, all headline/number/body text
narrowed to the left two thirds (never under the character), a
giant orange keyword, halftone dots and sparkles, and the small
real Peka logo tile bottom left. The character panel and its
cream shape run full bleed to the bottom edge, never cut by a
footer or bottom band (locked 31 Dec 2026). No small circular
character sticker. Slide 1 is the poster cover (program headline, giant
orange stamp, ticket fields card), slide 2 is the dense
requirements + claim steps slide (clean, no large panel, per the
dense-slide rule), slide 3 is the closing poster with the
hug-logo character panel, CTA rows, and the printed shortlink.
spec["theme"] still accepts the legacy names "tiket", "kertas", and
"kuning" for backward compatibility; all three now render the same
anime palette.

Usage: python3 bansos_design.py <spec.json>
Spec: {"program": "...", "category": "VPS / CLOUD", "stamp": "100% GRATIS",
       "fields": {"nilai": "...", "deadline": "...", "untuk": "...",
                  "sumber": "..."},
       "syarat": ["...", ...], "steps": ["...", ...],
       "band": "VPS ORACLE - GRATIS SELAMANYA", "out_dir": "/abs/path",
       "theme": "tiket" | "kertas" (optional, default "tiket")}
"""
import hashlib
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
DGRAY = (130, 118, 96)
RED = ORANGE
SHADOW = (238, 158, 0)

# Reference card geometry: text lives in the left two thirds, the
# character panel owns the right third. TEXT_RIGHT stays clear of
# the character's waving hand (leftmost point of the panel art).
TEXT_X = 220
TEXT_W = 2140
TEXT_RIGHT = TEXT_X + TEXT_W  # 2360
PANEL_X = 2200
PANEL_W = 1980

# Palette roles shared by every slide function. Legacy theme names are
# kept so old specs still render, but every name now resolves to the
# anime palette (yellow canvas, white cards, black type, orange
# accents).
_ANIME = dict(bg=ANIME_YELLOW, card=WHITE, card_outline=BLACK,
              header=INK, lockup=INK, subtitle=GRAY, muted=DGRAY,
              ink=INK, shadow=SHADOW, pill_bg=BLACK,
              pill_text=ANIME_YELLOW, text_bg=INK, deadline=ORANGE,
              underline=ORANGE, closing_bg=ANIME_YELLOW, band=BLACK,
              band_text=ANIME_YELLOW, check=ORANGE, num_bg=ORANGE,
              num_text=WHITE, lockup_chip=None)
_THEMES = {"tiket": _ANIME, "kertas": _ANIME, "kuning": _ANIME}
PAL = _THEMES["tiket"]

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
    right edge at x=3876. Kept for the dense slide 2 header; poster
    slides use logo_small() bottom left instead."""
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


def fit_size(d, text, start, max_w, min_size=60, font_fn=None):
    """Largest font size <= start whose single line fits max_w."""
    font_fn = font_fn or f
    size = start
    while size > min_size and d.textlength(text, font=font_fn(size)) > max_w:
        size -= 8
    return size


def dashed_v(d, x, y0, y1, color, dash=52, gap=36, width=10):
    y = y0
    while y < y1:
        d.line([x, y, x, min(y + dash, y1)], fill=color, width=width)
        y += dash + gap


def dashed_h(d, y, x0, x1, color, dash=52, gap=36, width=10):
    x = x0
    while x < x1:
        d.line([x, y, min(x + dash, x1), y], fill=color, width=width)
        x += dash + gap


def pill(d, x, y, text, font, fill=None, txt=None, outline=None, pad_x=64, pad_y=30):
    tw = d.textlength(text, font=font)
    ascent, descent = font.getmetrics()
    th = ascent + descent
    box = [x, y, x + tw + pad_x * 2, y + th + pad_y * 2]
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill, outline=outline,
                        width=10 if outline else 2)
    d.text((x + pad_x, y + pad_y - 4), text, font=font, fill=txt)
    return box[2]


def stamp(d, cx, cy, text):
    """Orange double-outline stamp, rotated -8 degrees. Kept for
    compatibility; poster slides render the stamp text as the giant
    orange keyword instead."""
    tf = f(128)
    tw = d.textlength(text, font=tf)
    w, h = int(tw + 168), 276
    edge = cx + (w / 2) * 0.990 + (h / 2) * 0.139
    if edge > 3000:
        cx -= edge - 3000
    layer = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([60, 60, 60 + w, 60 + h], radius=52, outline=RED, width=18)
    ld.rounded_rectangle([96, 96, 60 + w - 36, 60 + h - 36], radius=36, outline=RED, width=8)
    ld.text((60 + (w - tw) / 2, 60 + 68), text, font=tf, fill=RED)
    layer = layer.rotate(8, resample=Image.BICUBIC, expand=True)
    return layer, (int(cx - layer.width / 2), int(cy - layer.height / 2))


def barcode(d, x, y, w, h, seed_text):
    seed = int(hashlib.md5(seed_text.encode()).hexdigest()[:8], 16)
    cx = x
    i = 0
    while cx < x + w - 16:
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        bw = 8 + (seed % 4) * 8
        if i % 2 == 0:
            d.rectangle([cx, y, cx + bw, y + h], fill=PAL["ink"])
        cx += bw + 10
        i += 1


def _poster_header(img, spec, kicker, subtitle, pill_label):
    """Kicker, subtitle, and pill row in the left column.
    Returns the y below the pill row."""
    d = ImageDraw.Draw(img)
    halftone(img, 60, 40, cols=7, rows=2)
    d.text((TEXT_X, 150), kicker, font=mono(92, bold=True), fill=PAL["header"])
    y = 292
    for ln in wrap(d, subtitle, fr(80), TEXT_W - 60)[:2]:
        d.text((TEXT_X, y), ln, font=fr(80), fill=PAL["subtitle"])
        y += 104
    y += 36
    cat = spec["category"].upper()
    size = 96
    while size > 64:
        w1 = d.textlength(pill_label, font=f(size)) + 128
        w2 = d.textlength(cat, font=f(size)) + 128
        if w1 + 48 + w2 <= TEXT_W:
            break
        size -= 8
    x = pill(d, TEXT_X, y, pill_label, f(size), fill=PAL["pill_bg"],
             txt=PAL["pill_text"])
    pill(d, x + 48, y, cat, f(size), fill=None, txt=PAL["ink"],
         outline=PAL["ink"])
    return y + int(size * 1.24) + 60 + 70


def _headline(d, text, y, start=232, max_lines=4):
    """Big black program headline, numbers/keywords orange, wrapped
    to the left column. Returns y below the headline."""
    size = start
    while size > 148:
        lines = wrap(d, text, f(size), TEXT_W)
        if len(lines) <= max_lines:
            break
        size -= 12
    else:
        raise SystemExit("OVERFLOW: program title wraps too tall")
    for ln in lines:
        text_highlight(d, (TEXT_X, y), ln, f(size), base=PAL["ink"])
        y += int(size * 1.18)
    return y


def _giant_keyword(d, text, y):
    """Giant orange keyword with black offset, like the 2027 number.
    Returns y below the underline."""
    text = text.upper()
    size = fit_size(d, text, 300, TEXT_W, min_size=150)
    d.text((TEXT_X + 14, y + 14), text, font=f(size), fill=INK)
    d.text((TEXT_X, y), text, font=f(size), fill=ORANGE)
    y += int(size * 1.22)
    uw = min(TEXT_W, int(d.textlength(text, font=f(size)) * 0.92))
    d.line([TEXT_X + 8, y, TEXT_X + uw, y - 26], fill=ORANGE, width=26)
    return y + 56


def _fields_card(d, spec, y):
    """White ticket fields card (2x2) in the left column.
    Returns y below the card."""
    fields = [("NILAI", spec["fields"]["nilai"]),
              ("DEADLINE", spec["fields"]["deadline"]),
              ("BUAT SIAPA", spec["fields"]["untuk"]),
              ("SUMBER", spec["fields"]["sumber"])]
    card_h = 796
    d.rounded_rectangle([TEXT_X + 28, y + 40, TEXT_RIGHT + 28, y + card_h + 40],
                        radius=72, fill=PAL["shadow"])
    d.rounded_rectangle([TEXT_X, y, TEXT_RIGHT, y + card_h], radius=72,
                        fill=PAL["card"], outline=INK, width=14)
    dashed_v(d, TEXT_X + 84, y + 72, y + card_h - 72, PAL["muted"],
             dash=40, gap=32, width=8)
    col_w = (TEXT_W - 220) // 2
    for i, (lab, val) in enumerate(fields):
        fx = TEXT_X + 150 + (i % 2) * (col_w + 40)
        yy = y + 64 + (i // 2) * 368
        d.text((fx, yy), lab, font=mono(68, bold=True), fill=ORANGE)
        size = 96
        while size > 52:
            vf = f(size)
            vl = wrap(d, val, vf, col_w - 30)
            longest = max(d.textlength(wd, font=vf) for wd in val.split())
            if len(vl) <= 2 and longest <= col_w - 30:
                break
            size -= 8
        else:
            raise SystemExit(f"OVERFLOW: field {lab} does not fit")
        for ln in vl:
            yy += 104
            text_highlight(d, (fx, yy), ln, vf, base=PAL["ink"])
    return y + card_h


def _cover_footer(img, spec, y):
    """Geser line, deadline, gabung shortlink, small logo bottom
    left. All inside the left column, clear of the panel."""
    d = ImageDraw.Draw(img)
    d.text((TEXT_X, y), "Geser buat syarat dan cara klaimnya →",
           font=f(fit_size(d, "Geser buat syarat dan cara klaimnya →", 104, TEXT_W)),
           fill=PAL["text_bg"])
    y += 148
    dl = f"Deadline: {spec['fields']['deadline']}"
    for ln in wrap(d, dl, f(88), TEXT_W)[:2]:
        text_highlight(d, (TEXT_X, y), ln, f(88), base=PAL["text_bg"])
        y += 116
    d.text((TEXT_X, y + 8), "Gabung: s.peka.ai.id/gabung",
           font=mono(76, bold=True), fill=ORANGE)
    logo_small(img)
    sparkle(d, 2240, 3720, 44)


def slide1_poster(spec, kicker, subtitle, pill_label):
    """Poster cover shared by bansos / gratisan pillars."""
    img = Image.new("RGB", (S, S), PAL["bg"])
    character_panel(img, hug=False, top=200)
    y = _poster_header(img, spec, kicker, subtitle, pill_label)
    d = ImageDraw.Draw(img)
    y = _headline(d, spec["program"], y + 10)
    y = _giant_keyword(d, spec.get("stamp", "100% GRATIS"), y + 36)
    card_y = max(y + 64, 2300)
    y = _fields_card(d, spec, card_y)
    _cover_footer(img, spec, y + 72)
    return img


def slide1_photo(spec):
    """Slide 1 variant for bansos items that ship with their own
    image: the photo sits in the left column under the headline,
    the character panel keeps the right third."""
    img = Image.new("RGB", (S, S), PAL["bg"])
    character_panel(img, hug=False, top=200)
    y = _poster_header(img, spec, "INFO BANSOS",
                       "buat yang lagi butuh, bukan buat yang lagi iseng",
                       "BANSOS")
    d = ImageDraw.Draw(img)
    y = _headline(d, spec["program"], y + 10, start=204, max_lines=3)

    px, py, pw, ph = TEXT_X, y + 56, TEXT_W, 740
    src = Image.open(spec["photo"]).convert("RGB")
    scale = max(pw / src.width, ph / src.height)
    src = src.resize((int(src.width * scale) + 4, int(src.height * scale) + 4),
                     Image.LANCZOS)
    cx0 = (src.width - pw) // 2
    cy0 = 0 if spec.get("photo_align") == "top" else (src.height - ph) // 2
    src = src.crop((cx0, cy0, cx0 + pw, cy0 + ph))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, ph], radius=56, fill=255)
    img.paste(src, (px, py), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=56,
                        outline=PAL["ink"], width=14)
    stamp_text = spec.get("stamp", "100% GRATIS").upper()
    ssize = fit_size(d, stamp_text, 120, pw - 320, min_size=80)
    chw = d.textlength(stamp_text, font=f(ssize)) + 112
    d.rounded_rectangle([px + 48, py + ph - 48 - int(ssize * 1.5),
                         px + 48 + chw, py + ph - 48],
                        radius=40, fill=WHITE, outline=ORANGE, width=10)
    d.text((px + 104, py + ph - 48 - int(ssize * 1.5) + 26), stamp_text,
           font=f(ssize), fill=ORANGE)

    y = _fields_card(d, spec, py + ph + 72)
    _cover_footer(img, spec, y + 64)
    return img


def slide1(spec):
    if spec.get("photo"):
        return slide1_photo(spec)
    return slide1_poster(spec, "INFO BANSOS",
                         "buat yang lagi butuh, bukan buat yang lagi iseng",
                         "BANSOS")


def card(d, x, y, w, title, rows, numbered=False):
    """One white ticket card with check/numbered rows. Returns card height."""
    row_h = []
    for r in rows:
        row_h.append(len(wrap(d, r, fr(112), w - 520)))
    total = 300 + sum(h * 152 + 36 for h in row_h) + 92
    d.rounded_rectangle([x, y, x + w, y + total], radius=72, fill=PAL["card"],
                        outline=PAL["card_outline"], width=12)
    dashed_v(d, x + 88, y + 80, y + total - 80, PAL["muted"], dash=40, gap=32, width=8)
    d.text((x + 220, y + 88), title, font=mono(92, bold=True), fill=PAL["ink"])
    yy = y + 300
    for i, r in enumerate(rows):
        if numbered:
            d.ellipse([x + 220, yy + 4, x + 356, yy + 140], fill=PAL["num_bg"])
            n = str(i + 1)
            d.text((x + 288 - d.textlength(n, font=f(88)) / 2, yy + 20), n, font=f(88), fill=PAL["num_text"])
        else:
            d.rectangle([x + 232, yy + 28, x + 320, yy + 116], fill=PAL["check"], outline=PAL["ink"], width=6)
        for ln in wrap(d, r, fr(112), w - 520):
            d.text((x + 430, yy), ln, font=fr(112), fill=PAL["ink"])
            yy += 152
        yy += 36
    return total


def slide2(spec):
    """Dense slide: clean full-width cards, no large panel (it would
    crowd the steps), small logo lockup top right."""
    img = Image.new("RGB", (S, S), PAL["bg"])
    halftone(img, 60, 56, cols=12, rows=2)
    halftone(img, 3220, 3520, cols=7, rows=5)
    d = ImageDraw.Draw(img)
    lockup(img, cy=240, mh=180, color=PAL["lockup"], chip=PAL["lockup_chip"])
    d.text((220, 560), "SYARAT & CARA KLAIM", font=f(208), fill=PAL["text_bg"])
    d.rectangle([220, 840, 1280, 876], fill=PAL["underline"])
    y = 1040
    y += card(d, 220, y, 3656, "SYARATNYA", spec["syarat"][:4]) + 120
    y += card(d, 220, y, 3656, "CARA KLAIM", spec["steps"][:4], numbered=True) + 80
    if y > S - 420:
        raise SystemExit("OVERFLOW: slide 2 content too tall")
    d.text((220, S - 336), f"Sumber resmi: {spec['fields']['sumber']}", font=fr(92), fill=PAL["subtitle"])
    d.text((220, S - 200), "Save biar nggak lupa. Tag teman yang butuh.", font=f(100), fill=PAL["text_bg"])
    sparkle(d, 3000, 640, 56)
    return img


def slide3_poster(spec, headline, ctas):
    """Closing poster shared by bansos / gratisan pillars: hug-logo
    panel right, headline + band + CTAs + shortlink in the left
    column, small logo bottom left."""
    img = Image.new("RGB", (S, S), PAL["closing_bg"])
    character_panel(img, hug=True, top=240)
    halftone(img, 60, 40, cols=7, rows=2)
    d = ImageDraw.Draw(img)

    y = 220
    for i, ln in enumerate(headline):
        size = fit_size(d, ln, 340, TEXT_W, min_size=220)
        fill = ORANGE if i == len(headline) - 1 else PAL["ink"]
        if fill == ORANGE:
            d.text((TEXT_X + 12, y + 12), ln, font=f(size), fill=INK)
        d.text((TEXT_X, y), ln, font=f(size), fill=fill)
        y += int(size * 1.14)
    y += 64

    # Black band, narrowed to the left column; text shrinks, then
    # wraps to two lines if it still does not fit.
    band = spec["band"].upper()
    bsize = fit_size(d, band, 104, TEXT_W - 160, min_size=72,
                     font_fn=lambda s: mono(s, bold=True))
    band_lines = wrap(d, band, mono(bsize, bold=True), TEXT_W - 160)
    band_h = len(band_lines) * int(bsize * 1.3) + 120
    d.rounded_rectangle([TEXT_X, y, TEXT_RIGHT, y + band_h], radius=56,
                        fill=PAL["band"])
    by = y + 60
    for ln in band_lines:
        d.text((TEXT_X + (TEXT_W - d.textlength(ln, font=mono(bsize, bold=True))) / 2, by),
               ln, font=mono(bsize, bold=True), fill=PAL["band_text"])
        by += int(bsize * 1.3)
    y += band_h + 84

    # CTA rows wrap inside the left column; font auto-fits so the
    # block plus shortlink and footer stay above the small logo.
    zone_end = 3300
    size = 116
    while size > 88:
        wrapped = [wrap(d, c, f(size), TEXT_W - 210) for c in ctas]
        total = sum(len(cl) for cl in wrapped) * int(size * 1.3) \
            + len(ctas) * 44
        if y + total <= zone_end:
            break
        size -= 8
    else:
        wrapped = [wrap(d, c, f(size), TEXT_W - 210) for c in ctas]
    line_h = int(size * 1.3)
    for cl in wrapped:
        d.rectangle([TEXT_X, y + 30, TEXT_X + 76, y + line_h - 30],
                    fill=ORANGE, outline=PAL["ink"], width=6)
        for ln in cl:
            text_highlight(d, (TEXT_X + 170, y), ln, f(size), base=PAL["ink"])
            y += line_h
        y += 44

    # Shortlink printed on the slide (Threads no-link rule, 31 Okt
    # 2026): the edition's link lives here, clear of the panel.
    if spec.get("shortlink"):
        label = spec.get("shortlink_label", "Link: ")
        shown = spec["shortlink"].replace("https://", "").replace("http://", "")
        text = label + shown
        ssize = fit_size(d, text, 100, TEXT_W, min_size=64,
                         font_fn=lambda s: mono(s, bold=True))
        d.text((TEXT_X, y + 20), text, font=mono(ssize, bold=True), fill=ORANGE)
        y += int(ssize * 1.4) + 20
    for ln in wrap(d, "Info diverifikasi dari sumber resmi sebelum tayang.",
                   fr(80), TEXT_W)[:2]:
        d.text((TEXT_X, y + 16), ln, font=fr(80), fill=PAL["ink"])
        y += 104
    logo_small(img)
    sparkle(d, 2240, 3720, 44)
    return img


def slide3(spec):
    ctas = ["Tag teman yang lagi butuh ini",
            "Save postingan ini buat pas daftar nanti",
            "Follow @peka.ai.id, bansos baru tiap ada yang verified",
            "Arsip semua bansos: bansos.peka.ai.id",
            "Gabung ke komunitas kami: s.peka.ai.id/gabung"]
    if spec.get("store_cta"):
        ctas.append(spec["store_cta"])
    return slide3_poster(spec, ["JANGAN", "SAMPAI", "KELEWATAN"], ctas)


def main():
    global PAL
    spec = json.load(open(sys.argv[1]))
    theme = spec.get("theme", "tiket")
    if theme not in _THEMES:
        raise SystemExit(f"Unknown bansos theme: {theme} (expected tiket, kertas, or kuning)")
    PAL = _THEMES[theme]
    out = spec["out_dir"]
    os.makedirs(out, exist_ok=True)
    slide1(spec).save(f"{out}/bansos-01.png")
    slide2(spec).save(f"{out}/bansos-02.png")
    slide3(spec).save(f"{out}/bansos-03.png")
    print("OK", out)


if __name__ == "__main__":
    main()
