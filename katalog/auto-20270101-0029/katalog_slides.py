"""Peka-design catalog slides, generic template.

Reference card layout (31 Dec 2026, see ../ANIME-DESIGN-SYSTEM.md):
bright Peka yellow canvas, large anime character panel on the right
third over a cream curved shape on the cover and the closing slide,
text narrowed to the left two thirds, giant orange starting price,
small real Peka logo tile bottom left, community footer + page
number. Middle price slides stay clean without the panel so prices
never clash with the character. Slides are 4096x4096:
one cover plus as many product slides as the list needs. Products are
grouped by section (one header per brand, one row per duration
variant) and paginated greedily so no slide overflows: at most ~2640px
of product rows per slide. The last product slide carries the CTA band.
Prices are exactly the user's list in ../prices.json. Do not "correct"
them. This file is the template source for the katalog cron: each
edition copies it into its own folder and OUT follows the script's
own directory, so the copy needs no edits.
"""
import json
import os
from collections import OrderedDict

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("katalog")



_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "..", "prices.json"), encoding="utf-8") as _fh:
    _PRICES = json.load(_fh)
PRODUCTS = _PRICES["products"]
DATE_LABEL = _PRICES["date_label"]
MIN_PRICE = min(p["price_num"] for p in PRODUCTS)
START_LABEL = f"{MIN_PRICE}K."

W = H = 4096
YELLOW = (255, 208, 48)
BLACK = (17, 17, 17)
CREAM = BLACK
MUTED = (92, 70, 0)
ORANGE = (255, 107, 0)
CARD_LINE = (17, 17, 17, 70)

FONTS = "/home/hatch/workspace/sertiku-poster/fonts"
FB = f"{FONTS}/Poppins-Bold.ttf"
FX = f"{FONTS}/Poppins-ExtraBold.ttf"
FS = f"{FONTS}/Poppins-SemiBold.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

LOGO = "/home/hatch/workspace/peka-content/brand/peka-avatar-1080.png"
# 5-theme rotation colours (31 Dec 2026): story/katalog follow the
# same edition theme as reel/carousel.
try:
    import sys as _sys2
    _sys2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_themes import theme as _edition_theme
    _t = _edition_theme()
    def _hex(s):
        s = s.lstrip("#")
        return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
    BASE = YELLOW = _hex(_t["bg"])
    ORANGE = _hex(_t["accent"])
    BLACK = _hex(_t["text"])
    CREAM = _hex(_t["text"]) if CREAM == (17, 17, 17) else _hex(_t["panel"])
    GREY = _hex(_t["dim"])
except Exception:
    pass
CHARACTER = ("/home/hatch/workspace/peka-content/brand/" +
             _theme_character_name())
CHARACTER_PANEL = CHARACTER
OUT = _HERE

M = 420  # content margin inside the card
Y_TOP = 760
Y_LIMIT = 3400
SEC_GAP = 300


def tracked(d, text, font, fill, x, y, ls):
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill)
        cx += d.textlength(ch, font=font) + ls
    return cx


def tracked_w(d, text, font, ls):
    return sum(d.textlength(ch, font=font) + ls for ch in text) - ls


def dashed_rect(d, box, fill, width=4, dash=36, gap=26):
    x0, y0, x1, y1 = box
    x = x0
    while x < x1:
        d.line([x, y0, min(x + dash, x1), y0], fill=fill, width=width)
        d.line([x, y1, min(x + dash, x1), y1], fill=fill, width=width)
        x += dash + gap
    y = y0
    while y < y1:
        d.line([x0, y, x0, min(y + dash, y1)], fill=fill, width=width)
        d.line([x1, y, x1, min(y + dash, y1)], fill=fill, width=width)
        y += dash + gap


def sparkle(d, sx, sy, r, fill=ORANGE):
    d.polygon([(sx, sy - r), (sx + r // 4, sy - r // 4), (sx + r, sy),
               (sx + r // 4, sy + r // 4), (sx, sy + r),
               (sx - r // 4, sy + r // 4), (sx - r, sy),
               (sx - r // 4, sy - r // 4)], fill=fill)


def logo_tile(size):
    """Real Peka logo on a black rounded tile, pasted deterministically."""
    logo = Image.open(LOGO).convert("RGB")
    tile = logo.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=size // 5, fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(tile, (0, 0))
    out.putalpha(mask)
    return out


_keyed_cache = {}


def _keyed_character(path, flip=False):
    """Character figure cut out of its yellow background.

    Flood-fill keying from the borders keeps enclosed yellow (the P
    mascot body in the hug asset) while the canvas yellow shows through
    everywhere else, so the asset yellow blends into the canvas.
    """
    key = (path, flip)
    if key in _keyed_cache:
        return _keyed_cache[key]
    src = Image.open(path)
    if src.mode == "RGBA" and src.getchannel("A").getextrema()[0] < 255:
        # Already-transparent tall adult full-body asset: crop to bbox.
        out = src.convert("RGBA")
        out = out.crop(out.getchannel("A").getbbox())
        if flip:
            out = ImageOps.mirror(out)
        _keyed_cache[key] = out
        return out
    im = src.convert("RGB")
    r, g, b = im.split()
    mask = r.point(lambda v: 255 if v > 225 else 0)
    mask = ImageChops.darker(mask, g.point(lambda v: 255 if v > 185 else 0))
    mask = ImageChops.darker(mask, b.point(lambda v: 255 if v < 125 else 0))
    mask = ImageChops.darker(
        mask, ImageChops.subtract(r, b).point(lambda v: 255 if v > 125 else 0))
    w, h = im.size
    for xy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
               (w // 2, 0), (0, h // 2), (w - 1, h // 2), (w // 2, h - 1)]:
        if mask.getpixel(xy) == 255:
            ImageDraw.floodfill(mask, xy, 128)
    alpha = mask.point(lambda v: 0 if v == 128 else 255)
    alpha = alpha.filter(ImageFilter.MinFilter(7)).filter(
        ImageFilter.GaussianBlur(1.0))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    out = out.crop(out.getchannel("A").getbbox())
    if flip:
        out = ImageOps.mirror(out)
    _keyed_cache[key] = out
    return out


def character_panel(img, path, height, overflow=200, flip=False):
    """Tall adult full-body character panel (long cream skirt,
    hugging the P mascot, head to shoes) on the right third over
    a cream curve,
    like the Selamat Menyambut 2027 reference card. Full bleed (user
    order 31 Dec 2026): the figure bottom is anchored to the canvas
    bottom edge, never cut by the footer band, and the cream shape
    sweeps past the bottom right corner. Text and footer stay in the
    left column, clear of the figure."""
    top = H - height
    fig = _keyed_character(path, flip=flip)
    fw = int(fig.width * height / fig.height)
    fig = fig.resize((fw, height), Image.LANCZOS)
    x = W - fw + overflow
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([x + fw * 0.28, top + height * 0.38,
               W + fw * 0.50, top + height * 1.24], fill=(255, 246, 220))
    img.paste(fig, (x, top), fig)
    # Anti-monoton signature motif (31 Dec 2026): store shelf
    import sys as _s2; _s2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import apply_signature as _sig
    _sig(img, "katalog")
    return ImageDraw.Draw(img, "RGBA")


def base(border=True):
    img = Image.new("RGB", (W, H), YELLOW)
    d = ImageDraw.Draw(img, "RGBA")
    for gx in range(90, W, 190):
        for gy in range(90, H, 190):
            d.ellipse([gx - 9, gy - 9, gx + 9, gy + 9], fill=(255, 190, 20))
    d.ellipse([3150, -650, 4650, 650], fill=(255, 246, 220))
    d.ellipse([-700, 3350, 700, 4650], fill=(255, 246, 220))
    for sx, sy, r in [(300, 330, 70), (3720, 360, 56), (360, 3720, 60),
                      (3780, 3680, 76), (3520, 3000, 44)]:
        sparkle(d, sx, sy, r)
    if border:
        dashed_rect(d, [190, 190, 3906, 3906], (17, 17, 17, 110), width=5)
    return img, d


def footer(img, d, page, total, panel=False):
    # Small real logo tile bottom left (reference card layout), then the
    # gabung line. On panel slides the character bleeds to the bottom
    # edge on the right, so the gabung line wraps into the clean
    # bottom-left column and the page number sits under it, never
    # across or cutting the figure. Price slides keep the wide footer.
    # Gabung footer exception (user order 31 Dec 2026): community text
    # and logo must read clearly, larger than the small-logo cap.
    tile = logo_tile(280)
    d = ImageDraw.Draw(img, "RGBA")
    f_foot = ImageFont.truetype(FB, 80)
    f_pg = ImageFont.truetype(FB, 80)
    pg = f"{page:02d} / {total:02d}"
    if panel:
        img.paste(tile, (M, 3760), tile)
        d = ImageDraw.Draw(img, "RGBA")
        tracked(d, "GABUNG KE KOMUNITAS KAMI:", f_foot, BLACK,
                M + 330, 3780, 3)
        tracked(d, "S.PEKA.AI.ID/GABUNG", f_foot, BLACK, M + 330, 3900, 3)
        d.text((M, 3660), pg, font=f_pg, fill=ORANGE)
        return d
    img.paste(tile, (M, 3510), tile)
    d = ImageDraw.Draw(img, "RGBA")
    fy = 3610
    f_wide = ImageFont.truetype(FB, 72)
    tracked(d, "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG", f_wide,
            BLACK, M + 330, fy, 3)
    pw = d.textlength(pg, font=f_pg)
    d.text((3936 - M + 80 - pw, fy), pg, font=f_pg, fill=ORANGE)
    return d


def header_row(d, kicker):
    f_kick = ImageFont.truetype(FB, 52)
    tracked(d, kicker, f_kick, ORANGE, M, 470, 8)


def product_rows(d, blocks, y):
    f_sec = ImageFont.truetype(FS, 88)
    f_item = ImageFont.truetype(FS, 124)
    f_price = ImageFont.truetype(FB, 150)
    for si, (sec_name, items) in enumerate(blocks):
        tracked(d, sec_name, f_sec, ORANGE, M, y, 10)
        y += 180
        for label, price in items:
            d.text((M, y), label, font=f_item, fill=CREAM)
            pw = d.textlength(price, font=f_price)
            d.text((W - M - pw, y - 14), price, font=f_price, fill=ORANGE)
            lx = M + d.textlength(label, font=f_item) + 70
            rx = W - M - pw - 70
            dot_y = y + 82
            x = lx
            while x < rx:
                d.ellipse([x, dot_y, x + 12, dot_y + 12],
                          fill=(92, 70, 0, 150))
                x += 52
            y += 230
            d.line([M, y, W - M, y], fill=CARD_LINE, width=3)
            y += 130
        if si < len(blocks) - 1:
            y += SEC_GAP
    return y


def label_of(p):
    label = p["name"]
    if p.get("note"):
        label += f" ({p['note']})"
    return f"{label}  ·  {p['dur']}"


def sections_of(ps):
    grouped = OrderedDict()
    for p in ps:
        grouped.setdefault(p["sec"], []).append((label_of(p), p["price"]))
    return list(grouped.items())


def section_height(n_rows):
    return 180 + n_rows * 360


def page_height(page):
    h = 0
    for i, sec in enumerate(page):
        h += section_height(len(sec[1])) + (SEC_GAP if i else 0)
    return h


# The last slide also carries the CTA band (offset 200 below the content,
# note at +320, ~90px tall) above the footer rule at y=3560. Reserve that
# space on the last page only; without it the note lands on the footer
# (seen 16 Nov with just 3 items on the last slide).
LAST_PAGE_BUDGET = 3560 - Y_TOP - (200 + 320 + 90 + 40)


def split_section(sec):
    """Split one section into row chunks: full pages (2640 budget) plus a
    final chunk that fits the last-page budget with the CTA band."""
    name, items = sec
    rows = list(items)
    chunks = []
    while len(rows) * 360 + 180 > LAST_PAGE_BUDGET and len(rows) > 1:
        take = min((Y_LIMIT - Y_TOP - 180) // 360, len(rows) - 1)
        chunks.append((name, rows[:take]))
        rows = rows[take:]
    chunks.append((name, rows))
    return chunks


def paginate(sections):
    pages = []
    cur, cur_h = [], 0
    for sec in sections:
        h = section_height(len(sec[1]))
        add = h if not cur else h + SEC_GAP
        if cur and cur_h + add > Y_LIMIT - Y_TOP:
            pages.append(cur)
            cur, cur_h = [sec], h
        else:
            cur.append(sec)
            cur_h += add
    if cur:
        pages.append(cur)
    # Last page carries the CTA band: if its content would push the note
    # onto the footer, move its last section to a new final page
    # (splitting the section by rows if it alone is too tall).
    while pages and page_height(pages[-1]) > LAST_PAGE_BUDGET:
        last = pages[-1]
        if len(last) == 1:
            pages.pop()
            pages.extend(split_section(last[0]))
        else:
            pages.append([last.pop()])
    return pages


SECTIONS = sections_of(PRODUCTS)
PAGES = paginate(SECTIONS)
TOTAL = 1 + len(PAGES) + 1  # cover + price slides + closing

# Row indices per page, for the "01 - 03" header ranges.
_row_starts = []
_n = 0
for _page in PAGES:
    _row_starts.append(_n + 1)
    _n += sum(len(items) for _, items in _page)
ROW_RANGES = [
    (_row_starts[i], _row_starts[i] + sum(len(items) for _, items in _page) - 1)
    for i, _page in enumerate(PAGES)
]

# ---------------- cover ----------------
img, d = base(border=False)
d = character_panel(img, CHARACTER_PANEL, 3346, overflow=-191)
header_row(d, "KATALOG HARI INI")

f_h = ImageFont.truetype(FX, 320)
d.text((M - 8, 680), "AKUN", font=f_h, fill=CREAM)
d.text((M - 8, 1010), "PREMIUM", font=f_h, fill=CREAM)
d.text((M - 8, 1340), "MULAI", font=f_h, fill=CREAM)
# Giant orange starting price, the reference card number treatment.
f_price_big = ImageFont.truetype(FX, 560)
d.text((M - 8, 1660), START_LABEL, font=f_price_big, fill=ORANGE)
price_w = d.textlength(START_LABEL, font=f_price_big)
d.rounded_rectangle([M, 2320, M + price_w, 2368], radius=24, fill=ORANGE)

f_sub = ImageFont.truetype(FS, 84)
d.text((M, 2480), f"{len(PRODUCTS)} akun ready hari ini.", font=f_sub, fill=CREAM)
d.text((M, 2600), f"{DATE_LABEL}.", font=f_sub, fill=MUTED)

f_geser = ImageFont.truetype(FM, 62)
tracked(d, "GESER BUAT LIHAT HARGANYA  >>", f_geser, BLACK, M, 3040, 4)

footer(img, d, 1, TOTAL, panel=True)
img.save(f"{OUT}/peka-katalog-01.png")
print("saved slide 1")

# ---------------- product slides ----------------
for pi, page in enumerate(PAGES):
    img, d = base()
    r0, r1 = ROW_RANGES[pi]
    header_row(d, f"KATALOG HARI INI  //  {r0:02d} - {r1:02d}")
    y = product_rows(d, page, Y_TOP)
    if pi == len(PAGES) - 1:
        band_y = y + 200
        d.rounded_rectangle([M, band_y, W - M, band_y + 250], radius=48, fill=BLACK)
        f_cta = ImageFont.truetype(FB, 96)
        cta = "MAU?  CHAT:  MAU [NAMA PRODUK]"
        cw = d.textlength(cta, font=f_cta)
        d.text(((W - cw) / 2, band_y + 72), cta, font=f_cta, fill=YELLOW)
        f_note = ImageFont.truetype(FS, 72)
        note = "Atau gabung grup WA: s.peka.ai.id/gabung"
        nw = d.textlength(note, font=f_note)
        d.text(((W - nw) / 2, band_y + 320), note, font=f_note, fill=CREAM)
    # Middle price slides stay clean: no character panel over prices.
    footer(img, d, pi + 2, TOTAL)
    img.save(f"{OUT}/peka-katalog-{pi + 2:02d}.png")
    print(f"saved slide {pi + 2}")

# ---------------- closing ----------------
img, d = base(border=False)
d = character_panel(img, CHARACTER, 3396, overflow=-173)
header_row(d, "KATALOG HARI INI")

f_follow = ImageFont.truetype(FX, 340)
d.text((M - 8, 760), "Follow", font=f_follow, fill=CREAM)
f_handle = ImageFont.truetype(FX, 240)
d.text((M - 8, 1160), "@peka.ai.id", font=f_handle, fill=ORANGE)

f_sub = ImageFont.truetype(FS, 84)
d.text((M, 1620), "Info AI terbaru, bansos,", font=f_sub, fill=CREAM)
d.text((M, 1740), "dan diskusi tiap hari.", font=f_sub, fill=CREAM)

d.text((M, 2040), "Gabung grup WhatsApp:", font=f_sub, fill=MUTED)
d.rounded_rectangle([M, 2180, M + 1500, 2410], radius=56, fill=BLACK)
f_link = ImageFont.truetype(FB, 96)
link = "s.peka.ai.id/gabung"
lw = d.textlength(link, font=f_link)
d.text((M + (1500 - lw) / 2, 2242), link, font=f_link, fill=YELLOW)

footer(img, d, TOTAL, TOTAL, panel=True)
img.save(f"{OUT}/peka-katalog-{TOTAL:02d}.png")
print(f"saved closing slide {TOTAL}")
