#!/usr/bin/env python3
"""Threads carousel template for reel-v2 (voiceover) content.

Turns a reel-v2 spec.json (hook + beat scenes + close) into a square
4096x4096 carousel for Threads, in the 2027 reference-card layout
(user order 31 Dec 2026): bright Peka yellow #FFD030 canvas,
halftone dots, orange #E85D00 sparkles and giant number accents,
big black type narrowed to the left two thirds, large anime
character panel on a cream curved shape in the right third, full
bleed to the bottom edge of the canvas and never cut by the footer
line, on every
slide (hug-logo character on the closing slide), small real Peka
logo tile in the header and bottom left. No circular character
sticker. The old per-spec reel themes (dark-grid / navy-tech /
rute-green) no longer apply to the carousel; spec data is unchanged.

Slides carry the punchy facts (stat, bars, short lines); the voiceover
narration stays in the caption, written by the posting cron.

Usage:
    python3 carousel.py <spec.json> <out_dir> [--theme THEME]

Output: threads-carousel-01.png .. threads-carousel-NN.png + manifest.json
"""
import json
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

SIZE = 4096
MARGIN = 280
CW = SIZE - 2 * MARGIN  # content width

PEKA = "/home/hatch/workspace/peka-content"
ASSETS = os.path.join(PEKA, "spill/animated/assets")
REEL2 = os.path.join(PEKA, "reel-v2")
BRAND = os.path.join(PEKA, "brand")
ORANGE = (232, 93, 0)
INK = (17, 17, 17)
HALFTONE = (242, 183, 5)
COMMUNITY = "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG"


def _font(name, size):
    for path in (os.path.join(ASSETS, name),
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def F_XB(size):
    return _font("Poppins-ExtraBold.ttf", size)


def F_B(size):
    return _font("Poppins-Bold.ttf", size)


def F_SB(size):
    return _font("Poppins-SemiBold.ttf", size)


def F_MONO(size):
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", size)


def hexcol(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def parse_rgba(s):
    m = re.match(r"rgba\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)", s)
    if not m:
        return None
    r, g, b, a = m.groups()
    return (int(r), int(g), int(b), int(float(a) * 255))


import sys as _sys
_sys.path.insert(0, BRAND)
from peka_themes import THEMES, pick_theme  # noqa: E402
from peka_variants import (apply_theme_signature, living_variant, pick_variant, paste_character, draw_background,
                           draw_motif, draw_kicker)  # noqa: E402

# Anti-monoton variant (31 Dec 2026): one combination per edition,
# pinned in spec["variant"]; content type from spec["content_type"]
# (bandingin/coba-dulu/tanya-jawab/weekly-ai/carousel...).
_VARIANT = None
_CONTENT_TYPE = "carousel"


def edition_variant(spec=None):
    global _VARIANT, _CONTENT_TYPE
    if spec is not None:
        _CONTENT_TYPE = spec.get("content_type", "carousel")
        _VARIANT = pick_variant(
            _CONTENT_TYPE,
            spec.get("edition_key") or spec.get("title"),
            pinned=spec.get("variant"))
        spec["variant"] = _VARIANT
    if _VARIANT is None:
        _VARIANT = pick_variant(_CONTENT_TYPE)
    return _VARIANT


def load_theme(name=None):
    """One of the three rotating anime outfit themes (31 Dec 2026):
    anime-yellow (cream skirt), anime-cyberpunk (neon techwear,
    indigo canvas), anime-kampus (varsity, sky canvas). Outfit,
    background, and accent differ; layout, tall adult character, and
    real logo stay. Unpinned editions rotate via pick_theme()."""
    name = pick_theme(name)
    global _VARIANT
    if _VARIANT is not None and not _VARIANT.get("theme_signature"):
        _VARIANT = apply_theme_signature(_VARIANT, name, _CONTENT_TYPE)
    t = {k: (hexcol(v) if isinstance(v, str) and v.startswith("#") else v)
         for k, v in THEMES[name].items()}
    t["name"] = name
    t["grid"] = (17, 17, 17, 18)
    return t


# --- 2027 reference-card character panel + real logo tile ---
# Main character locked 31 December 2026: tall adult full body,
# long cream skirt, hugging the P mascot, head to shoes, already
# transparent. ``hug`` is kept for call compatibility.
_CUTOUTS = {}


def panel_text_right(width):
    return SIZE - 24 - width - 90


def _cutout(hug=False, character="peka-anime-character-fullbody-adult-tall.png"):
    if character not in _CUTOUTS:
        im = Image.open(os.path.join(BRAND, character)).convert("RGBA")
        _CUTOUTS[character] = im.crop(im.getchannel("A").getbbox())
    return _CUTOUTS[character]


def paste_character_panel(img, hug=False, width=1275, top=760, theme=None):
    side = (theme or {}).get("side", "right")
    """Tall adult full-body character panel in the right third,
    full bleed to the
    bottom edge of the canvas (locked 31 Dec 2026).

    The cream curved shape and the character both run to the bottom
    edge: no footer line, bottom band, or fade cuts her in half.
    ``top`` only anchors the cream shape and sparkles in the upper
    right; the character herself is bottom-anchored. Text stays left
    of the returned x, and the footer / page number live in the clean
    bottom-left column.
    """
    d = ImageDraw.Draw(img)
    # Cream shape: tall ellipse down the right side, past the bottom
    # edge so the shape itself is full bleed too.
    panel = theme["panel"] if theme else "#FFF6E3"
    outline = theme["border"] if theme else INK
    if side == "left":
        d.ellipse([-1950, top + 250, 1550, SIZE + 1100],
                  fill=panel, outline=outline, width=5)
    else:
        d.ellipse([SIZE - 1550, top + 250, SIZE + 1950, SIZE + 1100],
                  fill=panel, outline=outline, width=5)
    dot_range = range(80, 820, 190) if side == "left" else \
        range(SIZE - 820, SIZE - 80, 190)
    for gx in dot_range:
        for gy in range(top + 720, SIZE - 90, 190):
            d.ellipse([gx - 17, gy - 17, gx + 17, gy + 17],
                      fill=theme["dot"] if theme else "#F6C453")
    acc = theme["accent"] if theme else ORANGE
    if side == "left":
        sparkle(d, 250, top + 150, 52, acc)
        sparkle(d, 130, top + 470, 38, acc)
    else:
        sparkle(d, SIZE - 250, top + 150, 52, acc)
        sparkle(d, SIZE - 130, top + 470, 38, acc)
    char = _cutout(hug, theme["character"] if theme else
                   "peka-anime-character-fullbody-adult-tall.png")
    height = round(width * char.height / char.width)
    char = char.resize((width, height), Image.LANCZOS)
    x = 24 if side == "left" else SIZE - 24 - width
    # Bottom-anchored with a small overshoot past the edge, so the
    # torso ends at the canvas edge itself, never at a fade line.
    img.paste(char, (x, SIZE + 24 - height), char)
    # Text boundary: right edge of text column (panel right) or
    # left edge of text column (panel left, sakura theme).
    return x + width + 90 if side == "left" else x - 90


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
        outline=INK, width=max(4, size // 40))


def sparkle(d, cx, cy, r, color=ORANGE):
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy),
               (cx + k, cy + k), (cx, cy + r), (cx - k, cy + k),
               (cx - r, cy), (cx - k, cy - k)], fill=color)


def strip_tags(s):
    return re.sub(r"</?(b|span[^>]*)>", "", s or "")


def rich_words(text):
    """Split text into (word, bold) tokens, honoring <b>...</b>."""
    out = []
    for part in re.split(r"(<b>.*?</b>)", text or ""):
        if not part:
            continue
        if part.startswith("<b>"):
            inner = part[3:-4]
            for w in inner.split(" "):
                if w:
                    out.append((w, True))
        else:
            for w in part.split(" "):
                if w:
                    out.append((w, False))
    return out


def wrap_rich(text, font_b, font_r, max_w):
    """Wrap rich text into lines of (word, bold) tokens."""
    words = rich_words(text)
    lines, cur, cur_w = [], [], 0
    space_b = font_b.getlength(" ")
    space_r = font_r.getlength(" ")
    for w, bold in words:
        f = font_b if bold else font_r
        ww = f.getlength(w)
        sp = (space_b if (cur and cur[-1][1]) else space_r) if cur else 0
        if cur and cur_w + sp + ww > max_w:
            lines.append(cur)
            cur, cur_w = [(w, bold)], ww
        else:
            cur.append((w, bold))
            cur_w += sp + ww
    if cur:
        lines.append(cur)
    return lines


def draw_rich(draw, x, y, line, font_b, font_r, color, accent=None):
    cx = x
    for w, bold in line:
        f = font_b if bold else font_r
        c = accent if (bold and accent) else color
        draw.text((cx, y), w, font=f, fill=c)
        cx += f.getlength(w) + f.getlength(" ")
    return cx


def line_width(line, font_b, font_r):
    return sum((font_b if b else font_r).getlength(w) +
               (font_b if b else font_r).getlength(" ") for w, b in line)


class Slide:
    def __init__(self, theme, idx, total, hug=False, panel_width=1275,
                 panel_top=1250):
        self.t = theme
        self.idx = idx
        self.total = total
        self.img = Image.new("RGB", (SIZE, SIZE), theme["bg"])
        # Living character: expression/position change per slide
        self.variant = living_variant(edition_variant(), idx, total)
        raw = dict(THEMES[theme["name"]], name=theme["name"])
        draw_background(self.img, self.variant, raw)
        self.d = ImageDraw.Draw(self.img)
        self._raw_theme = raw
        # Variant character position/expression/panel shape; text
        # column follows the returned anti-clash boundary.
        kind, boundary = paste_character(self.img, raw, self.variant)
        if kind == "left":
            self.x0 = boundary
            self.text_right = SIZE - MARGIN
        elif kind == "top":
            self.x0 = MARGIN
            self.text_right = int(SIZE * 0.66)
        else:
            self.x0 = MARGIN
            self.text_right = boundary
        self.text_w = self.text_right - self.x0
        self.d = ImageDraw.Draw(self.img)
        # Signature motif of this content type on cover/closing,
        # inside the text column clear of hook and footer.
        if idx == 1 or idx == total:
            mw = min(760, self.text_w - 200)
            mx = self.text_right - mw - 40
            draw_motif(self.d, self.variant, self._raw_theme,
                       (mx, 2050, mx + mw, 2050 + int(mw * 0.62)),
                       scale=1.5)
            self.d = ImageDraw.Draw(self.img)

    def _grid(self):
        """Halftone dot texture + orange sparkles in the free edge
        strips, always behind the content (content starts at MARGIN)."""
        d = self.d
        for gy in range(180, SIZE, 300):
            for gx in range(180, SIZE, 300):
                corner = min(gx + gy, 2 * SIZE - gx - gy) / (2 * SIZE)
                r = int(30 - 18 * corner)
                d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=self.t["halftone"])
        for sx, sy, sr in ((140, 1100, 52), (SIZE - 140, 700, 44),
                           (140, 3200, 44), (SIZE - 140, 3500, 52)):
            sparkle(d, sx, sy, sr, self.t["accent"])

    def chip(self, x, y, text, size=92, bg=None, fg=None, pad_x=60,
             pad_y=34, max_w=None, tracking=10):
        """Kicker pill (e.g. SPILL REPO): text optically centered with
        letter tracking, even padding, never baseline-shifted."""
        bg = bg or self.t["chip_bg"]
        fg = fg or self.t["chip_text"]

        def text_w(sz):
            f = F_B(sz)
            return sum(f.getlength(c) for c in text) + \
                tracking * max(0, len(text) - 1)

        if max_w:
            while size > 40 and text_w(size) + 3 * pad_x > max_w:
                size -= 6
        f = F_B(size)
        tw = text_w(size)
        h = size + 2 * pad_y
        if len(text) <= 18 and getattr(self, "variant", {}).get("kicker_style") not in (None, "pill"):
            raw = dict(THEMES[self.t["name"]], name=self.t["name"])
            w2, h2 = draw_kicker(self.d, self.variant, raw, (x, y), text, f)
            return x + w2
        self.d.rounded_rectangle([x, y, x + tw + 2 * pad_x, y + h],
                                 radius=h // 2, fill=bg,
                                 outline=self.t["border"], width=6)
        cx = x + pad_x
        for c in text:
            self.d.text((cx, y + h / 2), c, font=f, fill=fg,
                        anchor="lm")
            cx += f.getlength(c) + tracking
        return x + tw + 2 * pad_x

    def header(self, kicker):
        kx = self.x0
        if getattr(self, "variant", {}).get("kicker_pos") == "top-center":
            kx = self.x0 + max(0, (self.text_w - 900) // 2)
        self.chip(kx, 280, kicker, max_w=self.text_w)
        # small real logo tile in the top-right corner, page left of it
        logo_size = 140
        logo_x = SIZE - MARGIN - logo_size
        paste_logo(self.img, logo_x, 272, logo_size)
        self.d = ImageDraw.Draw(self.img)
        f = F_MONO(80)
        label = f"{self.idx:02d} / {self.total:02d}"
        self.d.text((logo_x - 48 - f.getlength(label), 300), label,
                    font=f, fill=self.t["dim"])
        # progress hairline, kept in the left text column
        y = 470
        self.d.line([(self.x0, y), (self.text_right, y)],
                    fill=self.t["border"], width=6)
        w = int(self.text_w * self.idx / self.total)
        self.d.line([(self.x0, y), (self.x0 + w, y)],
                    fill=self.t["accent"], width=12)

    def footer(self):
        # Footer on a solid chip inside the text column, drawn last:
        # living character positions can never cover gabung/page.
        y = 3790
        x0 = max(self.x0, MARGIN)
        x1 = min(self.text_right, SIZE - MARGIN)
        if x1 - x0 < 1500:  # narrow column: full-width chip
            x0, x1 = MARGIN, SIZE - MARGIN
        self.d.rounded_rectangle([x0, y, x1, y + 260], radius=40,
                                 fill=self.t["card"],
                                 outline=self.t["border"], width=5)
        paste_logo(self.img, x0 + 24, y + 24, 212)
        self.d = ImageDraw.Draw(self.img)
        label = f"{self.idx:02d} / {self.total:02d}"
        text = "GABUNG: S.PEKA.AI.ID/GABUNG"
        size = 88
        while size > 44 and F_MONO(size).getlength(text) + \
                F_MONO(size).getlength(label) + 420 > x1 - x0:
            size -= 4
        f = F_MONO(size)
        self.d.text((x0 + 270, y + 130 - size // 2), text,
                    font=f, fill=self.t["text"])
        self.d.text((x1 - 40 - f.getlength(label), y + 130 - size // 2),
                    label, font=f, fill=self.t["accent"])

    def ghost(self, text, x=None, y=560):
        ov = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        f = F_XB(880)
        xx = self.x0 if x is None else x
        od.text((xx, y), text, font=f, fill=self.t["accent"] + (42,))
        self.img.paste(Image.alpha_composite(self.img.convert("RGBA"), ov))
        self.d = ImageDraw.Draw(self.img)

    def mascot(self, pose, side="right", width=500, bottom=500, flip=False):
        """Spec-compat no-op: the character panel is drawn in __init__
        behind the text, so pose/side/width/bottom/flip are ignored."""


def render_cover(spec, theme, idx, total):
    s = Slide(theme, idx, total, panel_width=1275, panel_top=760)
    title = spec.get("title", "")
    series = title.split(":")[0].upper() if ":" in title else title.upper()
    s.header(series)
    hook = spec["scenes"][0]
    lines = [strip_tags(x) for x in hook.get("headline", [])]
    size = 330
    while size > 180 and any(F_XB(size).getlength(ln) > s.text_w
                             for ln in lines):
        size -= 15
    f = F_XB(size)
    y = 1080
    for ln in lines:
        s.d.text((s.x0, y), ln, font=f, fill=theme["text"])
        y += int(size * 1.15)
    sub = strip_tags(hook.get("sub", ""))
    if sub:
        for ln in wrap_rich(sub, F_B(128), F_SB(128), s.text_w):
            draw_rich(s.d, s.x0, y + 60, ln, F_B(128), F_SB(128),
                      theme["dim"])
            y += 168
    m = hook.get("mascot", {})
    s.mascot(hook.get("pose", "wave"), m.get("side", "right"),
             width=820, bottom=560, flip=m.get("flip", False))
    f2 = F_MONO(92)
    s.d.text((s.x0, 3300), "GESER BUAT BACA  >>", font=f2,
             fill=theme["accent"])
    s.footer()
    return s.img


def fit_stat_font(text, size, max_w=CW):
    """Shrink the stat font until the text fits the content width.

    Long stats (e.g. "KABEL HILANG" at 520-560px) overflowed the right
    edge and got clipped (Coba Dulu #02, 2026-11-25). Auto-shrink instead
    of clipping; keep the same layout, only the size changes.
    """
    while size > 120 and F_XB(size).getlength(text) > max_w:
        size -= 20
    return F_XB(size)


def render_stat(spec, scene, theme, idx, total, num):
    s = Slide(theme, idx, total)
    badge = scene.get("badge")
    if badge:
        s.header(badge)
    else:
        s.header(f"{num:02d}")
    s.ghost(f"{num:02d}", y=560)
    stat = scene.get("stat", "")
    y = 1320
    if stat:
        s.d.text((s.x0, y), stat,
                 font=fit_stat_font(stat, 560, s.text_w),
                 fill=theme["accent"])
        y += 640
    label = scene.get("stat_label", "")
    if label:
        for ln in wrap_rich(label, F_B(118), F_SB(118), s.text_w):
            draw_rich(s.d, s.x0, y, ln, F_B(118), F_SB(118),
                      theme["dim"])
            y += 168
        y += 60
    for text in scene.get("lines", []):
        for ln in wrap_rich(text, F_B(132), F_SB(132), s.text_w):
            draw_rich(s.d, s.x0, y, ln, F_B(132), F_SB(132),
                      theme["text"], accent=theme["accent"])
            y += 190
        y += 30
    m = scene.get("mascot", {})
    s.mascot(scene.get("pose", "base"), m.get("side", "right"),
             width=430, bottom=560, flip=m.get("flip", False))
    s.footer()
    return s.img


def render_bars(spec, scene, theme, idx, total, num):
    s = Slide(theme, idx, total)
    s.header(f"{num:02d}")
    s.ghost(f"{num:02d}", y=560)
    stat = scene.get("stat", "")
    y = 1150
    if stat:
        s.d.text((s.x0, y), stat,
                 font=fit_stat_font(stat, 520, s.text_w),
                 fill=theme["accent"])
        y += 610
    label = scene.get("stat_label", "")
    if label:
        for ln in wrap_rich(label, F_B(118), F_SB(118), s.text_w):
            draw_rich(s.d, s.x0, y, ln, F_B(118), F_SB(118),
                      theme["dim"])
            y += 168
    bars = scene.get("bars", [])
    maxv = max((b["value"] for b in bars), default=1)
    y = 2400
    for b in bars:
        lab = b["label"]
        val = b["value"]
        s.d.text((s.x0, y), lab, font=F_B(118), fill=theme["text"])
        lx = s.x0 + F_B(118).getlength(lab)
        if b.get("tag"):
            s.chip(lx + 44, y - 6, b["tag"], size=76,
                   bg=theme["accent"], fg=(255, 255, 255),
                   max_w=s.text_right - lx - 44)
        vtxt = b.get("display") or f"{val:g}%".replace(".", ",")
        vf = F_MONO(140)
        s.d.text((s.text_right - vf.getlength(vtxt), y - 10), vtxt,
                 font=vf, fill=theme["accent"] if b.get("accent")
                 else theme["dim"])
        y += 190
        track_h = 130
        fill_w = int(s.text_w * val / maxv)
        s.d.rounded_rectangle([s.x0, y, s.text_right, y + track_h],
                              radius=track_h // 2, fill=theme["bar_track"],
                              outline=theme["border"], width=6)
        if fill_w > track_h:
            s.d.rounded_rectangle(
                [s.x0, y, s.x0 + fill_w, y + track_h],
                radius=track_h // 2,
                fill=theme["accent"] if b.get("accent")
                else theme["bar_other"])
        y += track_h + 150
    if len(bars) <= 2:
        s.mascot(scene.get("pose", "base"), "right", width=430, bottom=280)
    s.footer()
    return s.img


def render_lines(spec, scene, theme, idx, total, num):
    s = Slide(theme, idx, total)
    s.header(f"{num:02d}")
    s.ghost(f"{num:02d}", y=560)
    y = 1560
    for text in scene.get("lines", []):
        # accent square bullet
        s.d.ellipse([s.x0, y + 42, s.x0 + 56, y + 98],
                    fill=theme["accent"], outline=theme["border"], width=5)
        yy = y
        for ln in wrap_rich(text, F_B(150), F_SB(150), s.text_w - 140):
            draw_rich(s.d, s.x0 + 140, yy, ln, F_B(150), F_SB(150),
                      theme["text"], accent=theme["accent"])
            yy += 210
        y = yy + 90
    m = scene.get("mascot", {})
    s.mascot(scene.get("pose", "base"), m.get("side", "right"),
             width=430, bottom=560, flip=m.get("flip", False))
    s.footer()
    return s.img


def render_close(spec, scene, theme, idx, total, link=None):
    s = Slide(theme, idx, total, hug=True, panel_width=1275,
              panel_top=760)
    title = spec.get("title", "")
    series = title.split(":")[0].upper() if ":" in title else title.upper()
    s.header(series)
    lines = [strip_tags(x) for x in scene.get("headline", [])]
    size = 250
    while size > 150 and any(F_XB(size).getlength(ln) > s.text_w
                             for ln in lines):
        size -= 10
    f = F_XB(size)
    y = 1000
    for ln in lines:
        s.d.text((s.x0, y), ln, font=f, fill=theme["text"])
        y += int(size * 1.2)
    follow = strip_tags(scene.get("follow", ""))
    if follow:
        for ln in wrap_rich(follow, F_B(120), F_SB(120), s.text_w):
            draw_rich(s.d, s.x0, y + 60, ln, F_B(120), F_SB(120),
                      theme["dim"])
            y += 170
    s.chip(s.x0, 3250, "GABUNG KOMUNITAS: S.PEKA.AI.ID/GABUNG",
           size=96, bg=None, fg=None, max_w=s.text_w)
    if link:
        txt = f"BACA SELENGKAPNYA: {link}"
        lsize = 96
        while lsize > 56 and F_B(lsize).getlength(txt) + 88 > s.text_w:
            lsize -= 6
        lf = F_B(lsize)
        tw = lf.getlength(txt)
        pad_x, pad_y = 44, 26
        h = lsize + 2 * pad_y
        x0, y0 = s.x0, 3500
        s.d.rounded_rectangle([x0, y0, x0 + tw + 2 * pad_x, y0 + h],
                              radius=h // 2, fill=theme["card"],
                              outline=theme["border"], width=6)
        s.d.text((x0 + pad_x, y0 + h / 2), txt, font=lf, anchor="lm",
                 fill=theme["accent"])
    m = scene.get("mascot", {})
    s.mascot(scene.get("pose", "wave"), m.get("side", "right"),
             width=760, bottom=560, flip=m.get("flip", False))
    s.footer()
    return s.img


def build(spec_path, out_dir, theme_name=None, link=None):
    with open(spec_path) as fh:
        spec = json.load(fh)
    # Variant first: load_theme stamps theme_signature onto it, and
    # living_variant pins the outfit to that edition theme.
    variant = edition_variant(spec)
    theme = load_theme(theme_name or spec.get("theme_name") or spec.get("theme"))
    scenes = spec["scenes"]
    total = len(scenes)
    os.makedirs(out_dir, exist_ok=True)
    files = []
    num = 0
    for i, scene in enumerate(scenes, 1):
        kind = scene.get("kind")
        if kind == "hook":
            img = render_cover(spec, theme, i, total)
        elif kind == "close":
            img = render_close(spec, scene, theme, i, total, link=link)
        elif kind == "beat":
            num += 1
            if scene.get("bars"):
                img = render_bars(spec, scene, theme, i, total, num)
            elif scene.get("stat"):
                img = render_stat(spec, scene, theme, i, total, num)
            else:
                img = render_lines(spec, scene, theme, i, total, num)
        else:
            num += 1
            img = render_lines(spec, scene, theme, i, total, num)
        path = os.path.join(out_dir, f"threads-carousel-{i:02d}.png")
        img.save(path)
        files.append(path)
        print(f"slide {i}/{total}: {path}")
    manifest = {"spec": os.path.abspath(spec_path),
                "theme": theme["name"],
                "variant": variant,
                "title": spec.get("title", ""),
                "link": link,
                "slides": [os.path.basename(p) for p in files]}
    with open(os.path.join(out_dir, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
    return files


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("out_dir")
    ap.add_argument("--theme", default=None)
    ap.add_argument("--link", default=None,
                    help="Edition shortlink printed on the closing slide, "
                         "e.g. S.PEKA.AI.ID/XXXXXX")
    args = ap.parse_args()
    build(args.spec, args.out_dir, args.theme, args.link)
