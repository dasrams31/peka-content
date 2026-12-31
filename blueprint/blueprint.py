#!/usr/bin/env python3
"""BLUEPRINT series - technical-drawing carousel (4096x4096, 4K).

One GitHub tool per edition, once a week. Spec-driven: all edition copy
comes from the spec JSON, never hardcoded here.
Design tokens (2027 reference-card layout, user order 31 Dec 2026):
bright Peka yellow #FFD030 canvas, halftone dots, orange #E85D00
sparkles and giant number accents, big black type narrowed to the
left two thirds, tall adult full-body character panel on a cream curved shape
in the right third (cover and closing slides; dense repo/how/steps
slides stay full width), small real Peka logo tile bottom left on
panel slides. The character panel and its cream shape run full
bleed to the bottom edge, never cut by the footer line or a
bottom band (locked 31 Dec 2026). No circular character sticker. Spec data unchanged.
Poppins headlines, DejaVu Sans Mono for annotations.

Usage: python3 blueprint.py <spec.json>
Spec: {"edition": 1, "agent": "CINDY", "name": "owner/repo",
  "stars": "8,7RB", "language": "TypeScript", "license": "Apache-2.0",
  "tagline": [...2 lines...], "how_headline": [...2 lines...],
  "how_body": "...", "how_start": "...",
  "devices": [{"name": "LAPTOP", "cap": "komputer kerja"}, ...],
  "steps": [{"title": "...", "desc": "..."}, x3],
  "note": "...", "out_dir": "/abs/path/carousel",
  "repo": {"desc_en": "...", "desc_id": "...",
    "stats": [["8,7RB", "STAR"], ...], "topics": ["ai-agent", ...]}}
With a "repo" block the edition renders 5 slides: a repo-page slide
is inserted after the cover (page 2). Without it, 4 slides.
"""
import json
import os
import sys

S = 4096 / 1080
W = H = 4096

BG = "#FFD030"
CARD = "#FFFFFF"
CREAM = "#FFF3C4"
HALFTONE = "#F2B705"
BORDER = "#111111"
INK = "#111111"
DIM = "#5A4300"
ORANGE = "#E85D00"
ON_ORANGE = "#FFFFFF"
BRAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand")

POP_XB = "/home/hatch/workspace/sertiku-poster/fonts/Poppins-ExtraBold.ttf"
POP_B = "/home/hatch/workspace/sertiku-poster/fonts/Poppins-Bold.ttf"
POP_SB = "/home/hatch/workspace/sertiku-poster/fonts/Poppins-SemiBold.ttf"
DSANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DSANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DMONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
DMONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("blueprint")




def X(v):
    return int(round(v * S))


def xb(sz):
    return ImageFont.truetype(POP_XB, X(sz))


def bold(sz):
    return ImageFont.truetype(POP_B, X(sz))


def semibold(sz):
    return ImageFont.truetype(POP_SB, X(sz))


def body(sz, is_bold=False):
    return ImageFont.truetype(DSANS_B if is_bold else DSANS, X(sz))


def mono(sz, is_bold=False):
    return ImageFont.truetype(DMONO_B if is_bold else DMONO, X(sz))


# --- 2027 reference-card character panel + real logo tile ---
# Main character locked 31 December 2026: tall adult full body,
# long cream skirt, hugging the P mascot, head to shoes, already
# transparent. ``hug`` is kept for call compatibility.
_CUTOUTS = {}


def _cutout(hug=False):
    if "tall" not in _CUTOUTS:
        im = Image.open(os.path.join(
            BRAND, _theme_character_name())
        ).convert("RGBA")
        _CUTOUTS["tall"] = im.crop(im.getchannel("A").getbbox())
    return _CUTOUTS["tall"]



def paste_character_panel(img, hug=False, width=1600, top=700):
    """Large character in the right third over a cream curved shape.

    Full bleed to the bottom edge (locked 31 Dec 2026): the cream
    shape behind her and the character herself both run to the
    bottom edge of the canvas, never cut by the footer line, a
    bottom band, or a fade. The tall adult full-body figure is
    scaled tall, bottom-anchored with a small overshoot, shoes at
    the canvas edge itself while her left edge
    stays clear of the text column (right edge X(620)); the join
    footer and page number stay in the clean bottom-left column.
    Text stays left of the returned x (px).
    """
    d = ImageDraw.Draw(img)
    # Cream curved shape past the bottom edge, orange arc leading.
    d.ellipse([2450, 850, 5500, 4900], fill="#FFF6E3")
    d.arc([2382, 782, 5432, 4832], start=90, end=270, fill=ORANGE, width=10)
    sparkle(d, W - 250, 210, 52)
    sparkle(d, 2540, 540, 46)
    char = _cutout(hug)
    height = 3400
    width = int(char.width * height / char.height)
    char = char.resize((width, height), Image.LANCZOS)
    x = 2400
    img.paste(char, (x, H + 24 - height), char)
    return x - 90
    # Anti-monoton signature motif (31 Dec 2026)
    import sys as _s2; _s2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import apply_signature as _sig
    _sig(img, "blueprint")

def paste_logo(img, x, y, size):
    """Real Peka logo tile, pasted deterministically, rounded corners."""
    logo = Image.open(os.path.join(
        BRAND, "peka-avatar-1080.png")).convert("RGB").resize(
        (size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=size // 6, fill=255)
    img.paste(logo, (int(x), int(y)), mask)
    ImageDraw.Draw(img).rounded_rectangle(
        [x, y, x + size - 1, y + size - 1], radius=size // 6,
        outline=BORDER, width=max(4, size // 40))


def sparkle(d, cx, cy, r, color=ORANGE):
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy),
               (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k),
               (cx - r, cy), (cx - k, cy - k)], fill=color)


def lockup(img, d, cy=110, mh=46):
    """Header corner: small logo tile + peka.ai.id (dense slides)."""
    cy_px = X(cy)
    tf = body(34, True)
    label = "peka.ai.id"
    ascent, descent = tf.getmetrics()
    tx = X(1008) - d.textlength(label, font=tf)
    ty = cy_px - (ascent + descent) // 2
    logo_size = X(48)
    logo_x = tx - X(14) - logo_size
    paste_logo(img, logo_x, cy_px - logo_size // 2, logo_size)
    d.text((tx, ty), label, font=tf, fill=INK)


def dashed_rect(d, box, color, width=3, dash=18, gap=12, fill=CARD):
    """White rounded card with a black border (was a dashed outline)."""
    d.rounded_rectangle(box, radius=X(18), fill=fill,
                        outline=BORDER, width=X(width))


def dashed_line(d, p0, p1, color, width=3, dash=16, gap=10):
    import math
    x0, y0 = p0
    x1, y1 = p1
    total = math.hypot(x1 - x0, y1 - y0)
    if total == 0:
        return
    step = X(dash + gap)
    done = 0
    while done < total:
        t0 = done / total
        t1 = min((done + X(dash)) / total, 1.0)
        d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
               fill=color, width=X(width))
        done += step


def arrow(d, x0, y0, x1, y1, color, width=4):
    d.line([(x0, y0), (x1, y1)], fill=color, width=X(width))
    ah = X(16)
    d.polygon([(x1, y1), (x1 - ah, y1 - ah // 2), (x1 - ah, y1 + ah // 2)], fill=color)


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


def base(panel=False):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # halftone dot texture, stronger toward the top-left and
    # bottom-right corners, always behind the content
    for gy in range(54, 1080, 72):
        for gx in range(54, 1080, 72):
            corner = min(gx + gy, 2160 - gx - gy) / 2160
            r = X(7 - 4 * corner)
            d.ellipse([X(gx) - r, X(gy) - r, X(gx) + r, X(gy) + r],
                      fill=HALFTONE)
    if not panel:
        d.rounded_rectangle([X(36), X(36), X(1044), X(1044)], radius=X(28),
                            outline=BORDER, width=X(4))
        sparkle(d, X(1026), X(540), X(15))
        sparkle(d, X(1026), X(180), X(11))
    sparkle(d, X(54), X(540), X(15))
    sparkle(d, X(54), X(900), X(11))
    return img, d


def header(img, d, panel=False):
    tf = mono(32, True)
    label = "BLUEPRINT"
    tw = d.textlength(label, font=tf)
    x0, y0 = X(72), X(88)
    x1, y1 = x0 + tw + X(36), y0 + X(56)
    dashed_rect(d, (x0, y0, x1, y1), INK, width=3)
    ascent, descent = tf.getmetrics()
    d.text((x0 + X(18), y0 + (X(56) - (ascent + descent)) // 2), label, font=tf, fill=INK)
    d.text((x1 + X(16), y0 + (X(56) - (ascent + descent)) // 2), "// TOOLS", font=mono(32, True), fill=ORANGE)
    if not panel:
        lockup(img, d)


def footer(img, d, page, total=4, panel=False):
    label = "%02d / %02d" % (page, total)
    if panel:
        # Small logo bottom left, footer kept in the left text column
        # so nothing runs under the character panel.
        right = X(620)
        d.line([(X(72), X(984)), (right, X(984))], fill=BORDER, width=X(3))
        paste_logo(img, X(72), X(996), X(40))
        d.text((X(126), X(1004)), "GABUNG: S.PEKA.AI.ID/GABUNG",
               font=mono(23, True), fill=INK)
        d.text((right - d.textlength(label, font=mono(23, True)), X(1004)),
               label, font=mono(23, True), fill=ORANGE)
        return
    d.line([(X(72), X(984)), (X(1008), X(984))], fill=BORDER, width=X(3))
    d.text((X(72), X(1000)), "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG", font=mono(27, True), fill=INK)
    d.text((X(1008) - d.textlength(label, font=mono(27, True)), X(1000)), label, font=mono(27, True), fill=ORANGE)


def section_label(d, y, text, right=1008):
    tf = mono(36, True)
    d.text((X(72), X(y)), text, font=tf, fill=ORANGE)
    tw = d.textlength(text, font=tf)
    d.line([(X(72) + tw + X(24), X(y + 24)), (X(right), X(y + 24))], fill=BORDER, width=X(3))


def chip(d, x, y, text):
    tf = mono(32)
    tw = d.textlength(text, font=tf)
    x1, y1 = x + tw + X(52), y + X(64)
    dashed_rect(d, (x, y, x1, y1), BORDER, width=3)
    ascent, descent = tf.getmetrics()
    d.text((x + X(26), y + (X(64) - (ascent + descent)) // 2), text, font=tf, fill=INK)
    return x1


def fit_text(d, text, font_fn, start, max_w, floor=18):
    """Shrink a font until text fits max_w (1080-space units)."""
    size = start
    f = font_fn(size)
    while d.textlength(text, font=f) > max_w and size > floor:
        size -= 2
        f = font_fn(size)
    return f


def fit_font(d, lines, start, font_fn, max_w):
    size = start
    while size > 60:
        f = font_fn(size)
        if all(d.textlength(ln, font=f) <= max_w for ln in lines):
            return f
        size -= 4
    return font_fn(60)


def headline_block(d, lines, y0, step, start_size, max_w):
    """Draw headline lines, return the y (1080-space) for the rule below."""
    hf = fit_font(d, lines, start_size, xb, max_w)
    for i, line in enumerate(lines):
        d.text((X(72), X(y0) + i * X(step)), line, font=hf, fill=INK)
    ascent, descent = hf.getmetrics()
    rule_y = y0 + (len(lines) - 1) * step + (ascent + descent) / S + 16
    d.line([(X(72), X(rule_y)), (X(72) + d.textlength(lines[0], font=hf), X(rule_y))],
           fill=ORANGE, width=X(6))
    return rule_y


def cover(spec, out_dir, page, total):
    # 2027 reference-card layout: character panel right third, all
    # text narrowed to the left column (72..620 in 1080-space).
    img, d = base(panel=True)
    paste_character_panel(img, width=1600, top=620)
    d = ImageDraw.Draw(img)
    header(img, d, panel=True)
    ep = "%02d" % spec["edition"]
    section_label(d, 212, "EDISI #%s / GAMBAR KERJA" % ep, right=620)
    nf = fit_font(d, [spec["agent"]], 230, xb, X(548))
    ny = X(285)
    d.text((X(72), ny), spec["agent"], font=nf, fill=INK)
    nw = d.textlength(spec["agent"], font=nf)
    # Rule + repo name sit below the headline's actual ink bottom.
    ink = d.textbbox((0, 0), spec["agent"], font=nf)
    ly = 285 + ink[3] / S + 16
    d.line([(X(72), X(ly)), (X(72) + nw, X(ly))], fill=ORANGE, width=X(5))
    d.line([(X(72), X(ly) - X(12)), (X(72), X(ly) + X(12))], fill=ORANGE, width=X(5))
    d.line([(X(72) + nw, X(ly) - X(12)), (X(72) + nw, X(ly) + X(12))], fill=ORANGE, width=X(5))
    d.text((X(72), X(ly) + X(22)), spec["name"],
           font=fit_text(d, spec["name"], mono, 34, X(548)), fill=DIM)
    ty = ly + 88
    # Tagline stays within two lines (font shrinks if a line wraps)
    # so the star/chip/box stack below never hits the footer.
    tsize = 42
    while tsize > 34 and sum(len(wrap(d, line, body(tsize), X(548)))
                             for line in spec["tagline"]) > 2:
        tsize -= 4
    for line in spec["tagline"]:
        for wln in wrap(d, line, body(tsize), X(548)):
            d.text((X(72), X(ty)), wln, font=body(tsize), fill=INK)
            ty += 52
    # Giant orange number, reference-card style.
    stars = spec["stars"] + " STAR"
    sf = fit_font(d, [stars], 92, xb, X(548))
    d.text((X(72), X(ty + 14)), stars, font=sf, fill=ORANGE)
    cy = ty + 118
    cx = X(72)
    for text in [spec["language"].upper(), spec["license"].upper()]:
        cx = chip(d, cx, X(cy), text) + X(24)
    labels = ["INPUT", "TOOL", "OUTPUT"]
    boxes = [("LAPTOP", 148), (spec["agent"], 176), ("HP", 148)]
    by = X(cy + 108)
    x = X(72)
    for i, ((text, w), lab) in enumerate(zip(boxes, labels)):
        d.text((x + (X(w) - d.textlength(lab, font=mono(24))) / 2, X(cy + 76)), lab, font=mono(24), fill=DIM)
        tf = fit_text(d, text, bold, 30, X(w - 16))
        if text == spec["agent"]:
            d.rounded_rectangle([x, by, x + X(w), by + X(52)], radius=X(16),
                                fill=ORANGE, outline=BORDER, width=X(3))
            d.text((x + (X(w) - d.textlength(text, font=tf)) / 2, by + X(8)), text, font=tf, fill=ON_ORANGE)
        else:
            d.rounded_rectangle([x, by, x + X(w), by + X(52)], radius=X(16),
                                fill=CARD, outline=BORDER, width=X(3))
            d.text((x + (X(w) - d.textlength(text, font=tf)) / 2, by + X(8)), text, font=tf, fill=INK)
        if i < 2:
            arrow(d, x + X(w) + X(6), by + X(26), x + X(w) + X(32), by + X(26), ORANGE, width=4)
        x += X(w) + X(38)
    footer(img, d, page, total, panel=True)
    img.save(out_dir + "/blueprint-%02d.png" % page)


def repo_page(spec, out_dir, page, total):
    """Repo-page slide: a GitHub repo rendered as a blueprint window.

    Chrome bar carries the repo URL and the edition shortlink (no-link
    rule: the link lives in the visual). Stats, topics and descriptions
    come from spec["repo"]; all values must be verified repo facts.
    """
    img, d = base()
    header(img, d)
    section_label(d, 212, "%02d / REPO" % page)
    repo = spec["repo"]
    x0, x1 = X(72), X(1008)
    y0, y1 = X(272), X(960)
    d.rounded_rectangle([x0, y0, x1, y1], radius=X(24), fill=CARD,
                        outline=BORDER, width=X(3))
    d.rounded_rectangle([x0, y0, x1, y0 + X(64)], radius=X(24), fill=CREAM)
    d.rectangle([x0, y0 + X(40), x1, y0 + X(64)], fill=CREAM)
    d.line([(x0, y0 + X(64)), (x1, y0 + X(64))], fill=BORDER, width=X(2))
    cx = x0 + X(28)
    for col in ["#FF5F57", "#FEBC2E", "#28C840"]:
        d.ellipse([cx, y0 + X(21), cx + X(22), y0 + X(43)], fill=col)
        cx += X(34)
    url_text = "github.com/" + spec["name"]
    url_font = mono(26)
    url_x = cx + X(10)
    if spec.get("shortlink"):
        shown = spec["shortlink"].replace("https://", "").replace("http://", "")
        short_x = x1 - X(28) - d.textlength(shown, font=mono(26, True))
        d.text((short_x, y0 + X(17)), shown, font=mono(26, True), fill=ORANGE)
        max_url_w = short_x - X(16) - url_x
    else:
        max_url_w = x1 - X(28) - url_x
    truncated = False
    while len(url_text) > 4 and d.textlength(url_text + "…", font=url_font) > max_url_w:
        url_text = url_text[:-1]
        truncated = True
    if truncated:
        url_text += "…"
    d.text((url_x, y0 + X(17)), url_text, font=url_font, fill=DIM)
    ny = 352
    d.text((x0 + X(28), X(ny)), spec["name"], font=bold(52), fill=INK)
    badge = "PUBLIC"
    bf = mono(26, True)
    bw = d.textlength(badge, font=bf) + X(36)
    bx1 = x1 - X(28)
    bx0 = bx1 - bw
    dashed_rect(d, (bx0, X(ny + 6), bx1, X(ny + 56)), BORDER, width=3, fill=CREAM)
    d.text((bx0 + X(18), X(ny + 14)), badge, font=bf, fill=DIM)
    lines = wrap(d, repo["desc_en"], body(30), X(880))
    yy = 424
    for ln in lines[:2]:
        d.text((x0 + X(28), X(yy)), ln, font=body(30), fill=DIM)
        yy += 38
    lines = wrap(d, repo["desc_id"], semibold(38), X(880))
    yy = 508
    for ln in lines[:2]:
        d.text((x0 + X(28), X(yy)), ln, font=semibold(38), fill=INK)
        yy += 48
    d.line([(x0 + X(28), X(608)), (x1 - X(28), X(608))], fill=BORDER, width=X(2))
    stats = repo["stats"][:3]
    cell_w = X(880) // 3
    for i, (val, lab) in enumerate(stats):
        sx = x0 + X(28) + i * cell_w
        d.text((sx, X(624)), val, font=bold(44), fill=ORANGE)
        d.text((sx, X(684)), lab, font=mono(22), fill=DIM)
    lang = repo.get("language", spec["language"])
    lic = repo.get("license", spec["license"])
    ly = 732
    d.text((x0 + X(28), X(ly)), "BAHASA", font=mono(26, True), fill=ORANGE)
    d.text((x0 + X(28) + d.textlength("BAHASA", font=mono(26, True)) + X(20), X(ly - 4)),
           lang, font=semibold(34), fill=INK)
    lx = x0 + X(28) + cell_w * 2 - X(60)
    d.text((lx, X(ly)), "LISENSI", font=mono(26, True), fill=ORANGE)
    d.text((lx + d.textlength("LISENSI", font=mono(26, True)) + X(20), X(ly - 4)),
           lic, font=semibold(34), fill=INK)
    d.text((x0 + X(28), X(780)), "TOPIK", font=mono(26, True), fill=ORANGE)
    chips = repo["topics"][:6]
    chip_y = [812, 868]
    row, cxx = 0, x0 + X(28)
    for t in chips:
        tf = mono(24)
        tw = d.textlength(t, font=tf) + X(36)
        if row == 0 and cxx + tw > x1 - X(28) and row < 1:
            row = 1
            cxx = x0 + X(28)
        if cxx + tw > x1 - X(28):
            break
        dashed_rect(d, (cxx, X(chip_y[row]), cxx + tw, X(chip_y[row] + 44)), BORDER, width=3, fill=CREAM)
        d.text((cxx + X(18), X(chip_y[row] + 9)), t, font=tf, fill=INK)
        cxx += tw + X(16)
    footer(img, d, page, total)
    img.save(out_dir + "/blueprint-%02d.png" % page)


def how(spec, out_dir, page, total):
    img, d = base()
    header(img, d)
    section_label(d, 212, "%02d / CARA KERJA" % page)
    lines = spec["how_headline"]
    rule_y = headline_block(d, lines, 280, 114, 118, X(936))
    node = (X(440), X(rule_y + 56), X(640), X(rule_y + 144))
    devices = [
        ((X(80), X(rule_y + 28), X(330), X(rule_y + 116)), spec["devices"][0]["name"], spec["devices"][0]["cap"]),
        ((X(750), X(rule_y + 28), X(1000), X(rule_y + 116)), spec["devices"][1]["name"], spec["devices"][1]["cap"]),
        ((X(415), X(rule_y + 188), X(665), X(rule_y + 276)), spec["devices"][2]["name"], spec["devices"][2]["cap"]),
    ]
    for (box, name, cap) in devices:
        dashed_line(d, ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2),
                    ((node[0] + node[2]) // 2, (node[1] + node[3]) // 2), BORDER, width=3)
    for (box, name, cap) in devices:
        d.rounded_rectangle(box, radius=X(18), fill=CARD, outline=BORDER, width=X(3))
        tf = bold(34)
        d.text(((box[0] + box[2] - d.textlength(name, font=tf)) / 2, box[1] + X(10)), name, font=tf, fill=INK)
        cf = fit_text(d, cap, mono, 22, (box[2] - box[0]) - X(16))
        d.text(((box[0] + box[2] - d.textlength(cap, font=cf)) / 2, box[1] + X(54)), cap, font=cf, fill=DIM)
    d.rounded_rectangle(node, radius=X(18), fill=ORANGE, outline=BORDER, width=X(3))
    tf = fit_text(d, spec["agent"], xb, 44, X(192))
    ascent, descent = tf.getmetrics()
    ty = node[1] + (node[3] - node[1] - (ascent + descent)) // 2
    d.text(((node[0] + node[2] - d.textlength(spec["agent"], font=tf)) / 2, ty),
           spec["agent"], font=tf, fill=ON_ORANGE)
    body_lines = wrap(d, spec["how_body"], body(36), X(936))[:2]
    by = rule_y + 300
    for ln in body_lines:
        d.text((X(72), X(by)), ln, font=body(36), fill=INK)
        by += 46
    d.text((X(72), X(by + 8)), spec["how_start"], font=mono(30, True), fill=ORANGE)
    footer(img, d, page, total)
    img.save(out_dir + "/blueprint-%02d.png" % page)


def steps(spec, out_dir, page, total):
    img, d = base()
    header(img, d)
    section_label(d, 212, "%02d / LANGKAH MULAI" % page)
    lines = ["MULAI DALAM", "3 LANGKAH."]
    rule_y = headline_block(d, lines, 272, 100, 118, X(936))
    # Measure every step first: box height must fit the tallest content
    # (1-line title + 2-line desc, or 2-line title + 1-line desc). Fixed
    # 120u boxes let 2-line descs strike through the bottom border.
    measured = []
    for st in spec["steps"]:
        title_lines = wrap(d, st["title"], bold(32), X(788))[:2]
        desc_lines = wrap(d, st["desc"], body(28), X(788))
        desc_lines = desc_lines[: max(1, 3 - len(title_lines))]
        measured.append((title_lines, desc_lines))
    box_h = max(14 + len(t) * 38 + 2 + len(dl) * 32 + 8 for t, dl in measured)
    pitch = box_h + 14
    y = X(rule_y + 14)
    for i, (st, (title_lines, desc_lines)) in enumerate(zip(spec["steps"], measured)):
        dashed_rect(d, (X(72), y, X(1008), y + X(box_h)), BORDER, width=3)
        d.text((X(100), y + X(34)), "%02d" % (i + 1), font=mono(40, True), fill=ORANGE)
        ty = y + X(14)
        for tline in title_lines:
            d.text((X(196), ty), tline, font=bold(32), fill=INK)
            ty += X(38)
        for dline in desc_lines:
            d.text((X(196), ty + X(2)), dline, font=body(28), fill=DIM)
            ty += X(32)
        y += X(pitch)
    footer(img, d, page, total)
    img.save(out_dir + "/blueprint-%02d.png" % page)


def follow(spec, out_dir, page, total):
    # Closing slide: hug-logo character panel, rows in the left column.
    img, d = base(panel=True)
    paste_character_panel(img, hug=True, width=1600, top=620)
    d = ImageDraw.Draw(img)
    header(img, d, panel=True)
    section_label(d, 212, "%02d / FOLLOW + GABUNG" % page, right=620)
    lines = ["FOLLOW DAN", "GABUNG."]
    rule_y = headline_block(d, lines, 272, 92, 104, X(548))
    rows = [
        ("FOLLOW", "@peka.ai.id di semua platform."),
        ("GABUNG", "grup WA: s.peka.ai.id/gabung"),
        ("SAVE + SHARE", "biar makin banyak yang kebantu."),
    ]
    # Shortlink printed on the last slide (Threads no-link rule, 31 Okt
    # 2026): the edition's link lives here, not in a Threads comment.
    if spec.get("shortlink"):
        shown = spec["shortlink"].replace("https://", "").replace("http://", "")
        rows.append(("LINK REPO", shown))
    else:
        rows.append(("KOMENTAR", "link repo-nya ada di komentar."))
    # 4 stacked rows must still end above the footer
    pitch = min(104, (964 - (rule_y + 24)) / len(rows))
    box_h = pitch - 14
    y = X(rule_y + 24)
    for label, rest in rows:
        dashed_rect(d, (X(72), y, X(620), y + X(box_h)), BORDER, width=3)
        d.text((X(100), y + X(12)), label, font=mono(26, True), fill=ORANGE)
        rf = fit_text(d, rest, semibold, 34, X(492), floor=24)
        d.text((X(100), y + X(48)), rest, font=rf, fill=INK)
        y += X(pitch)
    footer(img, d, page, total, panel=True)
    img.save(out_dir + "/blueprint-%02d.png" % page)


def main():
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    out_dir = spec["out_dir"]
    os.makedirs(out_dir, exist_ok=True)
    assert len(spec["steps"]) == 3, "BLUEPRINT needs exactly 3 steps"
    assert len(spec["devices"]) == 3, "BLUEPRINT needs exactly 3 devices"
    pages = [cover]
    if spec.get("repo"):
        pages.append(repo_page)
    pages += [how, steps, follow]
    total = len(pages)
    for i, fn in enumerate(pages, start=1):
        fn(spec, out_dir, i, total)
    print("blueprint slides OK ->", out_dir)


if __name__ == "__main__":
    main()
