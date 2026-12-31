#!/usr/bin/env python3
"""Carousel designer for Tutorial Agent Peka editions (Herlambang style).

Square 4096x4096 PIL slides, driven by the "carousel" section of the
edition spec.json plus spec["steps"]:
  {"slides": [{"type": "cover", "title": [...], "sub": "...",
               "try_now": "COBA SEKARANG: ...", "result": "HASIL AKHIR: ..."},
              {"type": "step", "step": 1},
              ...
              {"type": "closing", "title": [...], "lines": [...]}]}
Usage: python3 carousel.py <spec.json> <out_dir>
Writes slide-1.png .. slide-6.png into the out dir.

Visual identity (2027 reference-card layout, user order 31 Dec
2026): bright Peka yellow #FFD030 canvas on every slide, halftone
dots, orange #E85D00 sparkles and accent word/number, huge condensed
Anton titles in black with ONE orange accent word, white rounded
cards with black borders and hard orange offset shadows, terminal
windows as white cards with black mono text. Cover and closing use
the large anime character panel on a cream curved shape in the
right third full bleed to the bottom edge of the canvas (never cut
by a footer band), all text narrowed to the left column and a small
real Peka logo tile bottom left; dense step slides stay full width
with a small-logo header pill. No circular character sticker. The
old cream/dark/yellow theme rotation is gone; theme names still map
tabs to slides but every theme resolves to the same anime palette.
Spec data unchanged.

Layout QA (special/DESIGN_RULES.md): every text/panel box is recorded
and checked before the PNG is saved: boxes must stay inside the content
area (below the header/tab bar, above the reserved footer strip) and
must not overlap each other. One violation aborts the render. Max 3
text sizes per slide. Leftover vertical space is shared out (blocks are
spaced to end near the footer strip; step slides are vertically
centred).

Step extras (from the step dict, so future episodes reuse the same
renderers): step["cards"] = 2x2 mini-card grid (component overview);
step["terminal"] = {"label": ..., "lines": [...]} run-output card.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("agent-tutorial")



BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "animated", "assets")
W = H = 4096
MARGIN = 240
CONTENT_W = W - 2 * MARGIN
FOOTER_TOP = H - 340
HEADER_NO_TABS = 640
HEADER_WITH_TABS = 880
COVER_TITLE = 360
TITLE = 280
BODY = 96
META = 56
CODE_FLOOR = 52

ORANGE = "#E85D00"
YELLOW = "#FFD030"
INK = "#111111"
HALFTONE = "#F2B705"
BRAND = os.path.join(BASE, "..", "brand")

_ANIME = {"bg": "#FFD030", "grid": (17, 17, 17, 0.07), "text": "#111111",
          "dim": "#5A4300", "accent": "#E85D00", "card": "#FFFFFF",
          "card_text": "#111111", "chip_bg": "#111111", "chip_text": "#FFD030",
          "term_bg": "#FFFFFF", "border": "#111111", "shadow": "#E85D00",
          "footer": "#5A4300", "hot": "#E85D00", "hot_text": "#FFFFFF",
          "hot_dim": "#FFE9D6"}
THEMES = {"cream": _ANIME, "dark": _ANIME, "yellow": _ANIME}

# tab -> theme, per the reel (scene-herlambang.html).
TAB_THEMES = {"KENAPA": "cream", "ALAT": "dark", "LANGKAH": "yellow",
              "JALANKAN": "dark"}
TABS = ["KENAPA", "ALAT", "LANGKAH", "JALANKAN"]
# tab state colors per background theme: [active, visited, upcoming]
_TAB_ANIME = [("#E85D00", "#FFFFFF"), ("#111111", "#FFD030"),
              ("#FFFFFF", "#111111")]
TAB_COLORS = {"cream": _TAB_ANIME, "dark": _TAB_ANIME, "yellow": _TAB_ANIME}
# slide index (0-based) -> active tab for the tab bar / seclabel.
SLIDE_TABS = ["KENAPA", "ALAT", "LANGKAH", "LANGKAH", "JALANKAN", "JALANKAN"]
# step number -> accent word in the step title (uppercased match).
STEP_ACCENTS = {1: "KOMPONEN", 2: "CUACA", 3: "LOOP", 4: "LOG"}

# --- 2027 reference-card character panel + real logo tile ---
# Main character locked 31 December 2026: tall adult full body,
# long cream skirt, hugging the P mascot, head to shoes, already
# transparent. ``hug`` is kept for call compatibility.
_CUTOUTS = {}
PANEL_WIDTH = 1275
PANEL_TEXT_RIGHT = W - 24 - PANEL_WIDTH - 90
PANEL_TEXT_W = PANEL_TEXT_RIGHT - MARGIN


def _cutout(hug=False):
    if "tall" not in _CUTOUTS:
        im = Image.open(os.path.join(
            BRAND, _theme_character_name())
        ).convert("RGBA")
        _CUTOUTS["tall"] = im.crop(im.getchannel("A").getbbox())
    return _CUTOUTS["tall"]



def paste_character_panel(img, hug=False, width=PANEL_WIDTH, top=860):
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
    d.ellipse([W - 1550, top + 250, W + 1950, H + 1100],
              fill="#FFF6E3", outline=INK, width=5)
    for gx in range(W - 820, W - 80, 190):
        for gy in range(top + 720, H - 90, 190):
            d.ellipse([gx - 17, gy - 17, gx + 17, gy + 17], fill="#F6C453")
    sparkle(d, W - 250, top + 150, 52)
    sparkle(d, W - 130, top + 470, 38)
    char = _cutout(hug)
    height = round(width * char.height / char.width)
    char = char.resize((width, height), Image.LANCZOS)
    x = W - 24 - width
    # Bottom-anchored with a small overshoot past the edge, so the
    # torso ends at the canvas edge itself, never at a fade line.
    img.paste(char, (x, H + 24 - height), char)
    return x - 90
    # Anti-monoton signature motif (31 Dec 2026)
    import sys as _s2; _s2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import apply_signature as _sig
    _sig(img, "agent-tutorial")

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


def _font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)


def anton(sz):
    return _font("Anton-Regular.ttf", sz)


def f(sz):
    return _font("Poppins-Bold.ttf", sz)


def body(sz):
    return _font("Poppins-SemiBold.ttf", sz)


def mono(sz, bold=False):
    return _font("DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf", sz)


def check_clean(text):
    assert "\u2014" not in text and "\u2013" not in text, f"dash terlarang: {text[:60]}"


def blend(bg_hex, rgba):
    """Blend an rgba grid color over a hex background (PIL draws on RGB)."""
    r = int(bg_hex[1:3], 16)
    g = int(bg_hex[3:5], 16)
    b = int(bg_hex[5:7], 16)
    a = rgba[3]
    return (round(r * (1 - a) + rgba[0] * a),
            round(g * (1 - a) + rgba[1] * a),
            round(b * (1 - a) + rgba[2] * a))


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


class Layout:
    """Record every drawn box; abort on overflow or overlap."""

    def __init__(self, header_bottom, right=None):
        self.header_bottom = header_bottom
        self.right = W - MARGIN if right is None else right
        self.boxes = []

    def add(self, x0, y0, x1, y1, label):
        assert x0 >= MARGIN - 1, f"{label}: keluar kiri ({x0})"
        assert x1 <= self.right + 1, f"{label}: keluar kanan ({x1})"
        assert y0 >= self.header_bottom - 1, f"{label}: nabrak header ({y0})"
        assert y1 <= FOOTER_TOP + 1, f"{label}: masuk strip footer ({y1})"
        self.boxes.append((x0, y0, x1, y1, label))

    def check(self):
        boxes = self.boxes
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                ox = min(a[2], b[2]) - max(a[0], b[0])
                oy = min(a[3], b[3]) - max(a[1], b[1])
                assert not (ox > 8 and oy > 8), (
                    f"tabrakan: {a[4]} vs {b[4]} "
                    f"(overlap {ox}x{oy}px)")


def text_box(d, x, y, text, font):
    # x0 is the draw position: a glyph's negative left bearing (e.g. "P"
    # in Poppins) would otherwise report a 2-3px phantom overflow.
    bb = d.textbbox((x, y), text, font=font)
    return x, bb[1], bb[2], bb[3]


def chunky(d, box, fill, border, shadow, width=8):
    """Anime card: white rounded panel, black border, orange offset shadow."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle([(x0 + 16, y0 + 16), (x1 + 16, y1 + 16)],
                        radius=48, fill=shadow)
    d.rounded_rectangle(box, radius=48, fill=fill, outline=border, width=width)


def draw_grid(d, th):
    """Halftone dot texture + orange sparkles in the free edge strips,
    always behind the content (content starts at MARGIN)."""
    for gy in range(180, H, 300):
        for gx in range(180, W, 300):
            corner = min(gx + gy, 2 * W - gx - gy) / (2 * W)
            r = int(30 - 18 * corner)
            d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=HALFTONE)
    sparkle(d, 120, 1100, 52)
    sparkle(d, W - 120, 700, 44)
    sparkle(d, 120, 3200, 44)
    sparkle(d, W - 120, 3500, 52)


def draw_header(img, d, th, seclabel, page, total, theme_name,
                panel=False):
    """Top bar: // section label left, white-pill lockup right (small
    real logo tile + peka.ai.id), footer strip. Panel slides keep the
    footer in the left column with the small logo bottom left."""
    d.text((MARGIN, 250), f"// {seclabel}", font=mono(96, True), fill=ORANGE)
    word = "peka.ai.id"
    wf = f(118)
    tw = int(d.textlength(word, font=wf))
    logo_size = 140
    pw = 48 + logo_size + 36 + tw + 56
    ph = 240
    px = W - MARGIN - pw
    py = 205
    d.rounded_rectangle([(px + 14, py + 14), (px + pw + 14, py + ph + 14)],
                        radius=ph // 2, fill=ORANGE)
    d.rounded_rectangle([(px, py), (px + pw, py + ph)], radius=ph // 2,
                        fill="#FFFFFF", outline=INK, width=8)
    paste_logo(img, px + 48, py + (ph - logo_size) // 2, logo_size)
    d = ImageDraw.Draw(img)
    d.text((px + 48 + logo_size + 36, py + 58), word, font=wf, fill=INK)
    if panel:
        paste_logo(img, MARGIN, H - 215, 130)
        d = ImageDraw.Draw(img)
        d.text((MARGIN + 170, H - 190), "Peka AI  @peka.ai.id",
               font=f(60), fill=INK)
        label = f"{page}/{total}"
        d.text((PANEL_TEXT_RIGHT - 520
                - d.textlength(label, font=mono(META, True)),
                H - 190), label, font=mono(META, True), fill=ORANGE)
    else:
        d.text((MARGIN, H - 200), "Follow @peka.ai.id  -  Gabung: s.peka.ai.id/gabung",
               font=body(META), fill=INK)
        d.text((W - MARGIN - 300, H - 200), f"{page}/{total}", font=mono(META, True),
               fill=ORANGE)
    return d


def draw_tabs(d, th, active_idx, theme_name):
    """Persistent top tab bar (cover slide only in the carousel)."""
    colors = TAB_COLORS[theme_name]
    gap = 60
    tw = (CONTENT_W - 3 * gap) // 4
    y = 560
    h = 230
    for i, name in enumerate(TABS):
        x = MARGIN + i * (tw + gap)
        bg, fg = colors[0] if i == active_idx else (
            colors[1] if i < active_idx else colors[2])
        d.rounded_rectangle([(x + 16, y + 16), (x + tw + 16, y + h + 16)],
                            radius=44, fill=th["shadow"])
        d.rounded_rectangle([(x, y), (x + tw, y + h)], radius=44, fill=bg,
                            outline=th["border"], width=8)
        if i == active_idx:
            d.rounded_rectangle([(x + 36, y + h - 40), (x + tw - 36, y + h - 18)],
                                radius=11, fill=INK)
        nw = d.textlength(name, font=anton(100))
        d.text((x + (tw - nw) // 2, y + 52), name, font=anton(100), fill=fg)


def base(theme_name, seclabel, page, total, with_tabs, active_idx=0,
         panel=False, hug=False):
    th = THEMES[theme_name]
    img = Image.new("RGB", (W, H), th["bg"])
    d = ImageDraw.Draw(img)
    draw_grid(d, th)
    if panel:
        # Cream shape anchors below the tab bar / higher on closing;
        # the character herself is bottom-anchored full bleed.
        paste_character_panel(img, hug=hug,
                              top=880 if with_tabs else 640)
        d = ImageDraw.Draw(img)
    d = draw_header(img, d, th, seclabel, page, total, theme_name,
                    panel=panel)
    if with_tabs:
        draw_tabs(d, th, active_idx, theme_name)
    return img, d, th


def draw_lines(d, lay, x, y, lines, font, fill, lh, label):
    """Draw wrapped lines, register one box per line, return bottom y."""
    for ln in lines:
        check_clean(ln)
        d.text((x, y), ln, font=font, fill=fill)
        lay.add(*text_box(d, x, y, ln, font), label)
        y += lh
    return y


def word_font(word, accent, size):
    return anton(size)


def big_title_lines(title_words, max_w, size, accent_word=None):
    """Wrap uppercased words into lines (Anton-measured, <=2 lines),
    marking the accent word. title_words: list of words (already upper).
    Returns lines: list of list of (word, is_accent)."""
    lines, cur, cur_w = [], [], 0
    gap = int(size * 0.22)
    for w_ in title_words:
        wf = anton(size)
        ww = dummylength(wf, w_)
        add = ww if not cur else gap + ww
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
            add = ww
        cur.append((w_, bool(accent_word and w_.strip(",.?!") == accent_word)))
        cur_w += add
    if cur:
        lines.append(cur)
    while len(lines) > 2 and size > 200:
        size -= 20
        return big_title_lines(title_words, max_w, size, accent_word)
    return lines, size


def dummylength(font, text):
    return font.getlength(text)


def draw_big_title(d, lay, lines, x, y, size, th, label="title"):
    """Draw Anton title lines; the accent word is orange."""
    lh = int(size * 1.08)
    gap = int(size * 0.22)
    for ln in lines:
        x0 = x
        widths = []
        for w_, acc in ln:
            wf = word_font(w_, acc, size)
            widths.append(d.textlength(w_, font=wf))
        total_w = sum(widths) + gap * (len(ln) - 1)
        cx = x
        for (w_, acc), ww in zip(ln, widths):
            check_clean(w_)
            d.text((cx, y), w_, font=word_font(w_, acc, size),
                   fill=th["accent"] if acc else th["text"])
            cx += ww + gap
        lay.add(x0, y, x0 + total_w, y + lh, label)
        y += lh
    return y


def title_from_spec(title, max_w, size, accent_word=None):
    """Resolve a spec title (explicit line list or plain string) to
    drawable (lines, size) via big_title_lines."""
    if isinstance(title, list):
        lines = []
        for ln in title:
            words = ln.split()
            lines.append([(w_, bool(accent_word and w_.strip(",.?!") == accent_word))
                          for w_ in words])
        # Explicit lines still shrink to fit a narrowed panel column.
        while size > 180:
            gap = int(size * 0.22)
            widths = [sum(anton(size).getlength(w_) for w_, _ in ln)
                      + gap * max(0, len(ln) - 1) for ln in lines]
            if all(w_ <= max_w for w_ in widths):
                break
            size -= 20
        return lines, size
    words = title.upper().split()
    return big_title_lines(words, max_w, size, accent_word)


def fit_code_lines(d, lines, max_w):
    """Shrink mono size to a 52px floor; wrap any line still too wide.
    Returns (font_size, display_lines). Never clip a command."""
    size = BODY
    while size > CODE_FLOOR and any(
            d.textlength(ln, font=mono(size)) > max_w for ln in lines):
        size -= 4
    font = mono(size)
    out = []
    for ln in lines:
        check_clean(ln)
        if d.textlength(ln, font=font) <= max_w:
            out.append(ln)
            continue
        words = ln.split(" ")
        half = len(ln) // 2
        cut = min(range(len(words) - 1),
                  key=lambda i: abs(len(" ".join(words[:i + 1])) - half)) + 1
        out.append(" ".join(words[:cut]))
        out.append("  " + " ".join(words[cut:]))
    return size, out


def code_panel_height(d, code_lines, max_w):
    size, lines = fit_code_lines(d, code_lines, max_w)
    return 200 + len(lines) * int(size * 1.45), size, lines


def draw_code_panel(d, lay, x, y, code_lines, max_w, th, label="terminal",
                    terminal=False):
    panel_h, size, lines = code_panel_height(d, code_lines, max_w)
    font = mono(size)
    lh = int(size * 1.45)
    assert y + panel_h <= FOOTER_TOP, "panel kode kepanjangan, pendekkan code di spec"
    chunky(d, (x, y, W - MARGIN, y + panel_h), th["term_bg"], th["border"],
           th["shadow"])
    lay.add(x, y, W - MARGIN, y + panel_h, "code-panel")
    d.ellipse([(x + 70, y + 62), (x + 110, y + 102)], fill="#ff5f57")
    d.ellipse([(x + 140, y + 62), (x + 180, y + 102)], fill="#febc2e")
    d.ellipse([(x + 210, y + 62), (x + 250, y + 102)], fill="#28c840")
    # label pill: white rounded rect, dark mono text
    lbl_w = d.textlength(label, font=mono(64, True)) + 72
    d.rounded_rectangle([(x + 300, y + 42), (x + 300 + lbl_w, y + 118)],
                        radius=38, fill=ORANGE, outline=INK, width=4)
    d.text((x + 336, y + 52), label, font=mono(64, True), fill="#FFFFFF")
    ly = y + 180
    for ln in lines:
        if terminal and ln.startswith("$ "):
            d.text((x + 80, ly), "$", font=font, fill=ORANGE)
            d.text((x + 80 + d.textlength("$ ", font=font), ly), ln[2:],
                   font=font, fill=INK)
        elif terminal and (ln.startswith("memanggil") or ln.startswith("Jawaban")):
            d.text((x + 80, ly), ln, font=font, fill="#5A4300")
        else:
            d.text((x + 80, ly), ln, font=font, fill=INK)
        ly += lh
    return y + panel_h


def draw_panel(d, lay, x, y, lines, th, fill, border, text_fill, label,
               font=None, lh=None, right=None):
    """Chunky text panel; lines already wrapped. Returns bottom y."""
    font = font or body(BODY)
    lh = lh or int(BODY * 1.45)
    right = W - MARGIN if right is None else right
    panel_h = 100 + len(lines) * lh
    chunky(d, (x, y, right, y + panel_h), fill, border, th["shadow"])
    lay.add(x, y, right + 16, y + panel_h + 16, label)
    ty = y + 50
    for ln in lines:
        check_clean(ln)
        d.text((x + 80, ty), ln, font=font, fill=text_fill)
        ty += lh
    return y + panel_h


def slide_cover(spec, s, page, total, shortlink):
    th_name = "cream"
    img, d, th = base(th_name, "kenapa", page, total, with_tabs=True,
                      active_idx=0, panel=True)
    lay = Layout(HEADER_WITH_TABS, right=PANEL_TEXT_RIGHT)
    # --- measure pass: total content height, then centre vertically ---
    # All cover text is narrowed to the left column beside the panel.
    tlines, tsize = title_from_spec(s["title"], PANEL_TEXT_W, COVER_TITLE, "PERTAMAMU")
    sub_lines = wrap(d, s["sub"], body(BODY), PANEL_TEXT_W)
    try_lines = wrap(d, s["try_now"], body(BODY), PANEL_TEXT_W - 176)
    info = f"{len(spec['steps'])} LANGKAH   |   BUTUH: {'  -  '.join(spec['prerequisites'])}"
    info_lines = wrap(d, info, mono(64, True), PANEL_TEXT_W)
    result_lines = wrap(d, s["result"], body(BODY), PANEL_TEXT_W - 176) if s.get("result") else []
    title_h = len(tlines) * int(tsize * 1.08)
    content_h = (200 + 60 + title_h + 60 + len(sub_lines) * int(BODY * 1.45) + 56
                 + (100 + len(try_lines) * int(BODY * 1.45)) + 56
                 + len(info_lines) * 110 + 56
                 + (100 + len(result_lines) * int(BODY * 1.45)))
    avail = FOOTER_TOP - HEADER_WITH_TABS
    y = HEADER_WITH_TABS + max(0, (avail - content_h) // 2)
    # --- draw pass ---
    chip = f"EDISI #{spec['episode']:02d}"
    chip_w = 160 + int(d.textlength(chip, font=mono(88, True)))
    d.rounded_rectangle([(MARGIN + 16, y + 16), (MARGIN + 16 + chip_w, y + 216)],
                        radius=48, fill=th["shadow"])
    d.rounded_rectangle([(MARGIN, y), (MARGIN + chip_w, y + 200)], radius=48,
                        fill=th["chip_bg"], outline=th["border"], width=8)
    d.text((MARGIN + 80, y + 52), chip, font=mono(88, True), fill=th["chip_text"])
    lay.add(MARGIN, y, MARGIN + chip_w + 16, y + 216, "chip")
    y += 200 + 60
    y = draw_big_title(d, lay, tlines, MARGIN, y, tsize, th, "title")
    y += 60
    y = draw_lines(d, lay, MARGIN, y, sub_lines, body(BODY), th["dim"],
                   int(BODY * 1.45), "sub")
    y += 56
    y = draw_panel(d, lay, MARGIN, y, try_lines, th, th["hot"], th["border"],
                   th["hot_text"], "try-panel", right=PANEL_TEXT_RIGHT - 16)
    y += 56
    y = draw_lines(d, lay, MARGIN, y, info_lines, mono(64, True), th["dim"],
                   110, "info")
    y += 56
    if result_lines:
        y = draw_panel(d, lay, MARGIN, y, result_lines, th, th["card"],
                       ORANGE, th["card_text"], "result-panel",
                       right=PANEL_TEXT_RIGHT - 16)
    lay.check()
    return img


def slide_step(spec, s, page, total, shortlink):
    step = spec["steps"][s["step"] - 1]
    assert step["n"] == s["step"], "nomor langkah tidak cocok dengan spec"
    tab = SLIDE_TABS[page - 1]
    th_name = TAB_THEMES[tab]
    img, d, th = base(th_name, tab.lower(), page, total, with_tabs=False)
    lay = Layout(HEADER_NO_TABS)
    tx = MARGIN + 420
    tw = W - MARGIN - tx
    accent = STEP_ACCENTS.get(step["n"])
    # --- measure pass ---
    tlines, tsize = title_from_spec(step["title"], tw, TITLE, accent)
    title_h = len(tlines) * int(tsize * 1.08)
    detail = wrap(d, step["detail"], body(BODY), tw)
    note = wrap(d, step["note"], body(BODY), tw) if step.get("note") else []
    code_lines = None
    if step.get("code"):
        code_lines = step["code"].split("\n") if isinstance(step["code"], str) else step["code"]
        panel_h, _, _ = code_panel_height(d, code_lines, tw - 160)
    cards = step.get("cards")
    cards_h = 0
    if cards:
        cards_h = 2 * 380 + 48
    term = step.get("terminal")
    term_h = 0
    if term:
        term_h, _, _ = code_panel_height(d, term["lines"], tw - 160)
    content_h = (title_h + 50 + len(detail) * int(BODY * 1.45)
                 + (30 + len(note) * int(BODY * 1.45) if note else 0)
                 + (60 + panel_h if code_lines else 0)
                 + (60 + cards_h if cards else 0)
                 + (60 + term_h if term else 0))
    avail = FOOTER_TOP - HEADER_NO_TABS
    y = HEADER_NO_TABS + max(0, (avail - content_h) // 2)
    top = y
    # --- draw pass ---
    num = f"{step['n']:02d}"
    d.text((MARGIN, y), num, font=anton(TITLE), fill=ORANGE)
    lay.add(*text_box(d, MARGIN, y, num, anton(TITLE)), "rail-num")
    y = draw_big_title(d, lay, tlines, tx, y, tsize, th, "step-title")
    y += 50
    y = draw_lines(d, lay, tx, y, detail, body(BODY), th["text"],
                   int(BODY * 1.45), "detail")
    if note:
        y += 30
        y = draw_lines(d, lay, tx, y, note, body(BODY), th["dim"],
                       int(BODY * 1.45), "note")
    if code_lines:
        y += 60
        y = draw_code_panel(d, lay, tx, y, code_lines, tw - 160, th)
    if cards:
        y += 60
        gap = 48
        cw = (tw - gap) // 2
        for i, c in enumerate(cards):
            cx = tx + (i % 2) * (cw + gap)
            cy = y + (i // 2) * (380 + gap)
            hot = bool(c.get("hot"))
            fill = th["hot"] if hot else th["card"]
            chunky(d, (cx, cy, cx + cw, cy + 380), fill, th["border"], th["shadow"])
            lay.add(cx, cy, cx + cw, cy + 380, f"mini-card-{i}")
            d.text((cx + 48, cy + 36), c["title"], font=anton(110),
                   fill=th["hot_text"] if hot else th["card_text"])
            desc = wrap(d, c["desc"], body(72), cw - 96)
            dy = cy + 190
            for ln in desc:
                d.text((cx + 48, dy), ln, font=body(72),
                       fill=th["hot_dim"] if hot else th["dim"])
                dy += 104
        y += cards_h
    if term:
        y += 60
        y = draw_code_panel(d, lay, tx, y, term["lines"], tw - 160, th,
                            label=term.get("label", "terminal"), terminal=True)
    rail_x = MARGIN + 85
    d.line([(rail_x, top + 320), (rail_x, min(y, FOOTER_TOP - 40))], fill=th["border"], width=6)
    lay.check()
    return img


def slide_closing(spec, s, page, total, shortlink):
    th_name = "cream"
    img, d, th = base(th_name, "jalankan", page, total, with_tabs=False,
                      panel=True, hug=True)
    lay = Layout(HEADER_NO_TABS, right=PANEL_TEXT_RIGHT)
    # --- measure pass --- (text narrowed beside the character panel)
    tlines, tsize = title_from_spec(s["title"], PANEL_TEXT_W, 300, "GILIRANMU")
    close_lines = []
    for ln in s["lines"]:
        close_lines.extend(wrap(d, ln, body(88), PANEL_TEXT_W))
    tip_lines = wrap(d, f"TIPS: {spec['tip']}", body(88), PANEL_TEXT_W - 176)
    follow = []
    for ln in ["Follow @peka.ai.id, edisi Tutorial Agent berikutnya tiap minggu.",
               "Gabung komunitas lewat s.peka.ai.id/gabung.",
               "Save + share kalau tutorialnya kepakai."]:
        follow.extend(wrap(d, ln, body(88), PANEL_TEXT_W - 176))
    title_h = len(tlines) * int(tsize * 1.08)
    content_h = (title_h + 48 + 92 + 104
                 + len(close_lines) * 127 + 40 * len(s["lines"])
                 + (100 + len(tip_lines) * 127) + 44
                 + (100 + len(follow) * 127))
    avail = FOOTER_TOP - HEADER_NO_TABS
    y = HEADER_NO_TABS + max(0, (avail - content_h) // 2)
    # --- draw pass ---
    y = draw_big_title(d, lay, tlines, MARGIN, y, tsize, th, "title")
    y += 48
    short = shortlink.replace("https://", "")
    check_clean(short)
    d.text((MARGIN, y), short, font=f(92), fill=ORANGE)
    lay.add(*text_box(d, MARGIN, y, short, f(92)), "shortlink")
    y += 104
    for ln in s["lines"]:
        for wln in wrap(d, ln, body(88), PANEL_TEXT_W):
            check_clean(wln)
            d.text((MARGIN, y), wln, font=body(88), fill=th["text"])
            lay.add(*text_box(d, MARGIN, y, wln, body(88)), "closing-line")
            y += 127
        y += 40
    y = draw_panel(d, lay, MARGIN, y, tip_lines, th, th["card"], ORANGE,
                   th["card_text"], "tip-panel", font=body(88), lh=127,
                   right=PANEL_TEXT_RIGHT - 16)
    y += 44
    y = draw_panel(d, lay, MARGIN, y, follow, th, th["card"], ORANGE,
                   th["card_text"], "follow-panel", font=body(88), lh=127,
                   right=PANEL_TEXT_RIGHT - 16)
    lay.check()
    return img


RENDERERS = {
    "cover": slide_cover,
    "step": slide_step,
    "closing": slide_closing,
}


def main():
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(spec_path, encoding="utf-8") as fh:
        spec = json.load(fh)
    short_path = os.path.join(out_dir, "shortlinks.json")
    if os.path.exists(short_path):
        with open(short_path, encoding="utf-8") as fh:
            shortlink = json.load(fh).get("blog", "https://s.peka.ai.id/contoh")
    else:
        shortlink = "https://s.peka.ai.id/contoh"
        print("WARNING: shortlinks.json tidak ada, pakai placeholder")
    slides = spec["carousel"]["slides"]
    total = len(slides)
    for i, s in enumerate(slides, 1):
        fn = RENDERERS[s["type"]]
        img = fn(spec, s, i, total, shortlink)
        path = os.path.join(out_dir, f"slide-{i}.png")
        img.save(path)
        assert Image.open(path).size == (W, H), f"bad size {path}"
        print(f"slide {i}/{total} ({s['type']}): {path}")


if __name__ == "__main__":
    main()
