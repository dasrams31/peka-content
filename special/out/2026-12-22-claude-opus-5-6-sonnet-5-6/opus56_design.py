#!/usr/bin/env python3
"""Claude Opus 5.6 + Sonnet 5.6 special edition - carousel designer (6 slides, 4096x4096).

Dark benchmark-lab theme, same pattern as GPT-6.3 Astra (2026-12-12):
deep charcoal/navy, Peka yellow #FFD60A accent, no theme name printed.
All numbers from the verified fact sheet only: official Anthropic announcement
21 Dec 2026 (benchmark table) + Artificial Analysis article 21 Dec 2026
(independent, Index and cost per task only). Legend colors identical on every
chart slide and the reel: Opus 5.6 yellow, Sonnet 5.6 orange, GPT-6.3 Astra
white/slate, Gemini 4 Neon green, Gemini Helium grey.
Honest losses printed on slides 4, 5 and 6.
"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
S = 4096 / 1080
W = H = 4096

BG = "#0C1220"
PANEL = "#141C2E"
PANEL_LINE = "#26324A"
YEL = "#FFD60A"
WHT = "#F5F7FA"
MUT = "#9AA7BD"
DIM = "#5B6B85"

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

MODEL_COLORS = {
    "Claude Opus 5.6": YEL,
    "Opus 5.6": YEL,
    "Claude Sonnet 5.6": "#FF9F1C",
    "Sonnet 5.6": "#FF9F1C",
    "GPT-6.3 Astra": "#E8EDF5",
    "Astra": "#E8EDF5",
    "Gemini 4 Neon": "#34D399",
    "Neon": "#34D399",
    "Gemini Helium": "#8A99B5",
    "Helium": "#8A99B5",
}
LEGEND_SHORT = {
    "Claude Opus 5.6": "Opus 5.6",
    "Claude Sonnet 5.6": "Sonnet 5.6",
    "GPT-6.3 Astra": "Astra",
    "Gemini 4 Neon": "Neon",
    "Gemini Helium": "Helium",
}

SHORTLINK = "s.peka.ai.id/uNCHSk"
TOTAL = 6

# ---- programmatic QA: registered structural boxes must not overlap ----
BOXES = []


def X(v):
    return int(round(v * S))


def f(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, X(sz))


def mono(sz):
    return ImageFont.truetype(FM, X(sz))


def reg_box(name, box):
    BOXES.append((name, box))


def check_boxes(slide_no):
    """No two registered structural boxes may intersect; all must stay
    inside the content area (x 72..1008, y 148..1000 in 1080-space)."""
    for name, (x0, y0, x1, y1) in BOXES:
        assert X(72) <= x0 and x1 <= X(1008) + X(4), (slide_no, name, "x out of grid", x0, x1)
        assert X(148) <= y0 and y1 <= X(1000) + X(4), (slide_no, name, "y out of grid", y0, y1)
    for i in range(len(BOXES)):
        for j in range(i + 1, len(BOXES)):
            n1, (a0, b0, a1, b1) = BOXES[i]
            n2, (c0, d0, c1, d1) = BOXES[j]
            overlap = not (a1 <= c0 or c1 <= a0 or b1 <= d0 or d1 <= b0)
            assert not overlap, (slide_no, "BOX OVERLAP", n1, n2)
    BOXES.clear()


# ---- mascot lockup (same source asset as Fable/Hydrogen designers) ----
_m = Image.open("/home/hatch/workspace/peka-logo/mascot-p.png").convert("RGB")
_mmask = Image.new("L", _m.size, 0)
_mp = _m.load()
_mk = _mmask.load()
for yy in range(_m.size[1]):
    for xx in range(_m.size[0]):
        r, g, b = _mp[xx, yy]
        if r > 30 or g > 30 or b > 30:
            _mk[xx, yy] = 255
_creature = _m.crop(_mmask.getbbox())
_cmask = _mmask.crop(_mmask.getbbox())


def lockup(img, d):
    cy_px, mh_px = X(95), X(46)
    cr = _creature.resize((int(_creature.width * mh_px / _creature.height), mh_px), Image.LANCZOS)
    mr = _cmask.resize(cr.size, Image.LANCZOS)
    tf = f(34)
    label = "peka.ai.id"
    ascent, descent = tf.getmetrics()
    tx = X(1010) - d.textlength(label, font=tf)
    img.paste(cr, (int(tx - X(12) - cr.width), int(cy_px - mh_px / 2 - mh_px * 0.03)), mr)
    d.text((tx, cy_px - (ascent + descent) / 2), label, font=tf, fill=YEL)


def chip(d, x, y, text, fill=YEL, fg="#111111", size=30):
    tf = f(size)
    tw = d.textlength(text, font=tf)
    pad_x = X(22)
    d.rounded_rectangle([x, y, x + tw + pad_x * 2, y + X(56)], radius=X(12), fill=fill)
    d.text((x + pad_x, y + X(9)), text, font=tf, fill=fg)
    return x + tw + pad_x * 2


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, max_w, lh=1.28):
    lines = wrap(d, text, font, max_w)
    ascent, descent = font.getmetrics()
    step = int((ascent + descent) * lh)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += step
    return y


def fit_size(d, text, start, minimum, max_w, bold=True):
    """Largest font size (1080-space) at which text fits max_w on one line."""
    size = start
    while size > minimum:
        ft = f(size, bold=bold)
        if d.textlength(text, font=ft) <= max_w:
            return ft
        size -= 2
    ft = f(minimum, bold=bold)
    assert d.textlength(text, font=ft) <= max_w, ("TEXT TOO WIDE", text)
    return ft


def para_fit(d, x, y, text, font, fill, max_w, max_h, lh=1.28):
    """Paragraph that must fit inside max_h: assert it does, then draw."""
    lines = wrap(d, text, font, max_w)
    ascent, descent = font.getmetrics()
    step = int((ascent + descent) * lh)
    assert len(lines) * step <= max_h, ("TEXT OVERFLOW", text, len(lines), max_h)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += step
    return y


def base(title, kicker="EDISI KHUSUS"):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([X(72), X(148), X(1008), X(150)], fill=PANEL_LINE)
    chip(d, X(72), X(56), kicker)
    lockup(img, d)
    if title:
        d.text((X(72), X(178)), title, font=fit_size(d, title, 64, 44, X(936)), fill=WHT)
    return img, d


def footer(d, n, note="Skor tabel resmi Anthropic, 21 Des 2026."):
    d.text((X(72), X(1008)), note, font=f(24, bold=False), fill=DIM)
    d.text((X(1008), X(1008)), f"{n}/{TOTAL}", font=f(24), fill=MUT, anchor="ra")


def panel(d, box, fill=PANEL, outline=PANEL_LINE, name=None):
    d.rounded_rectangle(box, radius=X(18), fill=fill, outline=outline, width=X(2))
    if name:
        reg_box(name, box)


def legend(d, x, y, names, size=18):
    """Identical color legend on every chart slide. Returns next y."""
    tf = f(size)
    cx = x
    for name in names:
        d.rounded_rectangle([cx, y, cx + X(20), y + X(20)], radius=X(5),
                            fill=MODEL_COLORS[name])
        cx += X(28)
        short = LEGEND_SHORT[name]
        d.text((cx, y - X(2)), short, font=tf, fill=MUT)
        cx += d.textlength(short, font=tf) + X(22)
    return y + X(34)


def value_bar(d, x, y, w, label, value, scale, color, fmt, tag=None, label_w=320):
    """One large bar row. Bar length = value/scale of track. Exact value
    printed at the end of the track. Returns next y."""
    lf = f(30, bold=False)
    vf = f(36)
    assert d.textlength(label, font=lf) <= X(label_w), ("LABEL TOO WIDE", label)
    d.text((x, y), label, font=lf, fill=WHT)
    track_x = x + X(label_w)
    track_w = w - X(label_w) - X(310)
    d.rounded_rectangle([track_x, y + X(4), track_x + track_w, y + X(60)],
                        radius=X(10), fill="#1B2540")
    bw = max(int(track_w * value / scale), X(10))
    d.rounded_rectangle([track_x, y + X(4), track_x + bw, y + X(60)],
                        radius=X(10), fill=color)
    val = fmt(value)
    tx = track_x + track_w + X(16)
    d.text((tx, y + X(2)), val, font=vf, fill=YEL if color == YEL else WHT)
    if tag:
        tf = f(22)
        tw = d.textlength(tag, font=tf)
        vx = tx + d.textlength(val, font=vf) + X(14)
        d.rounded_rectangle([vx, y + X(6), vx + tw + X(18), y + X(48)],
                            radius=X(8), fill=YEL)
        d.text((vx + X(9), y + X(9)), tag, font=tf, fill="#111111")
    return y + X(92)


def axis_hint(d, x, y, w, lo, hi, label_w=320):
    track_x = x + X(label_w)
    track_w = w - X(label_w) - X(310)
    d.text((track_x, y), lo, font=f(22, bold=False), fill=DIM)
    d.text((track_x + track_w, y), hi, font=f(22, bold=False), fill=DIM, anchor="ra")



def compact_bar(d, x, y, w, label, value, scale, color, fmt, tag=None):
    """Compact bar row (54px). value None = tidak diuji, no bar drawn."""
    lf = f(24, bold=False)
    vf = f(30)
    assert d.textlength(label, font=lf) <= X(300), ("LABEL TOO WIDE", label)
    d.text((x, y), label, font=lf, fill=WHT)
    track_x = x + X(300)
    track_w = w - X(300) - X(310)
    if value is None:
        d.text((track_x, y), "tidak diuji", font=f(24, bold=False), fill=DIM)
        return y + X(54)
    d.rounded_rectangle([track_x, y + X(2), track_x + track_w, y + X(38)],
                        radius=X(9), fill="#1B2540")
    bw = max(int(track_w * value / scale), X(10))
    d.rounded_rectangle([track_x, y + X(2), track_x + bw, y + X(38)],
                        radius=X(9), fill=color)
    val = fmt(value)
    tx = track_x + track_w + X(16)
    d.text((tx, y), val, font=vf, fill=YEL if color == YEL else WHT)
    if tag:
        tf = f(20)
        tw = d.textlength(tag, font=tf)
        vx = tx + d.textlength(val, font=vf) + X(12)
        d.rounded_rectangle([vx, y + X(4), vx + tw + X(16), y + X(38)],
                            radius=X(8), fill=YEL)
        d.text((vx + X(8), y + X(7)), tag, font=tf, fill="#111111")
    return y + X(54)


def chart(d, y, title, rows, scale=100, fmt=None):
    """One compact chart: title + axis hint + rows. rows=(label,value,tag)."""
    d.text((X(72), y), title, font=f(26), fill=WHT)
    axis_hint(d, X(72), y + X(2), X(936), "", str(scale), label_w=300)
    y += X(40)
    if fmt is None:
        fmt = lambda v: f"{v:.1f}"
    for label, value, tag in rows:
        y = compact_bar(d, X(72), y, X(936), label, value, scale,
                        MODEL_COLORS[label], fmt, tag=tag)
    return y


# ================= SLIDE 1: cover =================
def slide1():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([X(72), X(148), X(1008), X(150)], fill=PANEL_LINE)
    chip(d, X(72), X(56), "EDISI KHUSUS")
    lockup(img, d)
    d.text((X(72), X(196)), "OPUS 5.6", font=fit_size(d, "OPUS 5.6", 150, 100, X(936)), fill=WHT)
    d.text((X(72), X(348)), "SONNET 5.6", font=fit_size(d, "SONNET 5.6", 150, 100, X(936)), fill=YEL)
    d.text((X(72), X(520)), "Flagship baru Anthropic, rilis 21 Des 2026.",
           font=fit_size(d, "Flagship baru Anthropic, rilis 21 Des 2026.", 40, 30, X(936), bold=False), fill=MUT)
    y = para(d, X(72), X(610), "Nomor satu indeks independen, harga tidak naik.",
             f(46), WHT, X(936))
    y0 = X(760)
    pw, gap = X(296), X(24)
    stats = [
        ("65", "AA Index Opus 5.6, nomor satu"),
        ("57.6%", "FrontierCode 2.0 Opus 5.6"),
        ("2x", "limit berbayar sampe 3 Jan"),
    ]
    for i, (big, small) in enumerate(stats):
        x = X(72) + i * (pw + gap)
        panel(d, [x, y0, x + pw, y0 + X(172)], name=f"stat-{i}")
        d.text((x + X(28), y0 + X(22)), big, font=f(52), fill=YEL)
        para_fit(d, x + X(28), y0 + X(88), small, f(26, bold=False), MUT,
                 pw - X(56), X(80))
    footer(d, 1, note="Skor tabel resmi Anthropic, 21 Des 2026.")
    check_boxes(1)
    return img


# ================= SLIDE 2: AA Intelligence Index v5.1 =================
def slide2():
    img, d = base("AA Intelligence Index v5.1")
    d.text((X(72), X(252)), "Tabel resmi Anthropic. Opus 5.6 di atas, Sonnet 5.6 sejajar Neon.",
           font=f(28, bold=False), fill=MUT)
    legend(d, X(72), X(296), ["Claude Opus 5.6", "GPT-6.3 Astra",
                               "Claude Sonnet 5.6", "Gemini 4 Neon",
                               "Gemini Helium"], size=18)
    axis_hint(d, X(72), X(344), X(936), "0", "100")
    y = X(388)
    fmt0 = lambda v: f"{v:.0f}"
    y = value_bar(d, X(72), y, X(936), "Claude Opus 5.6", 65, 100,
                  MODEL_COLORS["Claude Opus 5.6"], fmt0, tag="TERTINGGI")
    y = value_bar(d, X(72), y, X(936), "GPT-6.3 Astra", 61, 100,
                  MODEL_COLORS["GPT-6.3 Astra"], fmt0)
    y = value_bar(d, X(72), y, X(936), "Claude Sonnet 5.6", 59, 100,
                  MODEL_COLORS["Claude Sonnet 5.6"], fmt0)
    y = value_bar(d, X(72), y, X(936), "Gemini 4 Neon", 59, 100,
                  MODEL_COLORS["Gemini 4 Neon"], fmt0)
    y = value_bar(d, X(72), y, X(936), "Gemini Helium", 55, 100,
                  MODEL_COLORS["Gemini Helium"], fmt0)
    y += X(10)
    para(d, X(72), y,
         "Artificial Analysis independen: Opus 5.6 xhigh skor 62, sama Fable 5.2 max, biaya $3.35 lawan $32.63 per tugas.",
         f(28), YEL, X(936))
    footer(d, 2, note="Skor tabel Anthropic; biaya independen Artificial Analysis.")
    check_boxes(2)
    return img


# ================= SLIDE 3: FrontierCode + Terminal-Bench 4.1 =================
def slide3():
    img, d = base("Coding: Opus 5.6 memimpin")
    d.text((X(72), X(252)), "Tabel benchmark resmi Anthropic, 21 Des 2026.",
           font=f(28, bold=False), fill=MUT)
    legend(d, X(72), X(292), ["Claude Opus 5.6", "Claude Sonnet 5.6",
                               "GPT-6.3 Astra", "Gemini 4 Neon",
                               "Gemini Helium"], size=18)
    y = chart(d, X(332), "FRONTIERCODE 2.0 MAIN (%)", [
        ("Claude Opus 5.6", 57.6, "TERTINGGI"),
        ("Claude Sonnet 5.6", 52.1, None),
        ("Gemini 4 Neon", 46.2, None),
        ("GPT-6.3 Astra", 44.1, None),
        ("Gemini Helium", 37.0, None),
    ])
    y = chart(d, y + X(12), "TERMINAL-BENCH 4.1 (%)", [
        ("Claude Opus 5.6", 73.0, "TERTINGGI"),
        ("Claude Sonnet 5.6", 67.9, None),
        ("GPT-6.3 Astra", 67.3, None),
        ("Gemini 4 Neon", 65.2, None),
        ("Gemini Helium", 60.0, None),
    ])
    assert y <= X(1000), ("SLIDE 3 TOO LOW", y)
    footer(d, 3, note="FrontierCode Opus dan Sonnet mode xhigh, Neon mode high.")
    check_boxes(3)
    return img


# ================= SLIDE 4: AutomationBench loss + Science =================
def slide4():
    img, d = base("Jujur saja: tidak semua menang")
    d.text((X(72), X(252)), "AutomationBench dimenangkan Gemini 4 Neon, bukan Opus.",
           font=f(28, bold=False), fill=MUT)
    legend(d, X(72), X(292), ["Claude Opus 5.6", "Claude Sonnet 5.6",
                               "GPT-6.3 Astra", "Gemini 4 Neon",
                               "Gemini Helium"], size=18)
    y = chart(d, X(332), "AUTOMATIONBENCH 1.5 (%)", [
        ("Gemini 4 Neon", 71.0, "TERTINGGI"),
        ("Claude Opus 5.6", 63.0, None),
        ("Gemini Helium", 52.0, None),
        ("Claude Sonnet 5.6", 50.0, None),
        ("GPT-6.3 Astra", 45.0, None),
    ])
    y = chart(d, y + X(12), "TERMINAL-BENCH-SCIENCE 0.1 (%)", [
        ("Claude Opus 5.6", 79.3, "TERTINGGI"),
        ("GPT-6.3 Astra", 78.9, None),
        ("Claude Sonnet 5.6", 74.9, None),
        ("Gemini 4 Neon", 70.5, None),
        ("Gemini Helium", 61.0, None),
    ])
    assert y <= X(1000), ("SLIDE 4 TOO LOW", y)
    footer(d, 4, note="Harvey LAB 2.0 Elo: Opus 2219, Sonnet 2109, Helium tidak diuji.")
    check_boxes(4)
    return img


# ================= SLIDE 5: price, features, honest notes =================
def slide5():
    img, d = base("Harga, fitur, dan catatan jujur")
    d.text((X(72), X(252)), "Harga sama seperti versi 5.5, tidak naik.",
           font=f(28, bold=False), fill=MUT)
    y0 = X(312)
    cw, gap = X(456), X(24)
    cards = [
        ("CLAUDE OPUS 5.6", "$4 / $20", "masuk / keluar per 1 jt token",
         "Plan berbayar + cloud."),
        ("CLAUDE SONNET 5.6", "$2 / $10", "masuk / keluar per 1 jt token",
         "Default baru plan Free."),
    ]
    for i, (name, big, mid, note) in enumerate(cards):
        x = X(72) + i * (cw + gap)
        panel(d, [x, y0, x + cw, y0 + X(252)], name=f"price-{i}")
        d.text((x + X(28), y0 + X(18)), name, font=f(26), fill=YEL)
        d.text((x + X(28), y0 + X(54)), big, font=f(64), fill=WHT)
        para_fit(d, x + X(28), y0 + X(136), mid, f(24, bold=False), MUT,
                 cw - X(56), X(36))
        para_fit(d, x + X(28), y0 + X(182), note, f(24, bold=False), WHT,
                 cw - X(56), X(64))
    y = X(584)
    panel(d, [X(72), y, X(1008), y + X(210)], fill="#101a2c", name="features")
    d.text((X(100), y + X(14)), "YANG BARU", font=f(26), fill=YEL)
    feats = [
        "Vision jauh lebih baik: puzzle jigsaw selesai 5 dari 5, Opus 5.5 gagal 5 dari 5.",
        "Claude 3D Builds beta buat Pro, Max, Ultra. Rollout Claude Duet.",
        "Limit naik sampe 2x plan berbayar, 21 Des sampe 3 Jan.",
    ]
    yy = y + X(52)
    for ln in feats:
        d.text((X(100), yy), "»", font=f(24), fill=YEL)
        yy = para(d, X(132), yy, ln, f(24, bold=False), WHT, X(848), lh=1.22)
        yy += X(6)
    assert yy <= X(584) + X(210), ("FEATURES OVERFLOW", yy)
    y = X(810)
    panel(d, [X(72), y, X(1008), y + X(174)], fill="#101a2c", name="honest")
    d.text((X(100), y + X(14)), "CATATAN JUJUR", font=f(26), fill=YEL)
    notes = [
        "Safeguard ketat, kerja sah bisa terblokir.",
        "Sonnet di Claude Code 10% lebih mahal per tugas.",
        "Opus cuma berbayar, Free cuma Sonnet.",
    ]
    yy = y + X(52)
    for ln in notes:
        d.text((X(100), yy), "»", font=f(24), fill=YEL)
        yy = para(d, X(132), yy, ln, f(24, bold=False), WHT, X(848), lh=1.22)
        yy += X(6)
    assert yy <= X(810) + X(174), ("HONEST OVERFLOW", yy)
    footer(d, 5, note="Harga dan fitur resmi Anthropic, 21 Des 2026.")
    check_boxes(5)
    return img


# ================= SLIDE 6: close =================
def slide6():
    img, d = base("Keputusan jujur")
    y = X(320)
    panel(d, [X(72), y, X(1008), y + X(196)], fill="#101a2c", name="verdict")
    d.rectangle([X(72), y + X(18), X(82), y + X(178)], fill=YEL)
    para_fit(d, X(108), y + X(14),
             "Opus 5.6 nomor satu, harga token tidak naik. Sonnet 5.6 setengah harganya, default Free. Tapi AutomationBench kalah dari Neon, safeguard ketat. Pilih dari kebutuhan.",
             f(28), WHT, X(864), X(176), lh=1.25)
    y += X(196) + X(18)
    panel(d, [X(72), y, X(1008), y + X(96)], fill="#101a2c", name="try")
    para_fit(d, X(100), y + X(12),
             "Coba Sonnet 5.6 di plan Free claude.ai, atau Opus 5.6 kalau paketmu berbayar.",
             f(24, bold=False), WHT, X(880), X(72), lh=1.25)
    y += X(96) + X(14)
    panel(d, [X(72), y, X(1008), y + X(104)], fill=YEL, name="shortlink")
    d.text((X(100), y + X(10)), "PENGUMUMAN RESMI ANTHROPIC:", font=f(26), fill="#111111")
    d.text((X(100), y + X(46)), SHORTLINK, font=mono(40), fill="#111111")
    y += X(104) + X(14)
    assert y <= X(1000), ("SLIDE 6 TOO LOW", y)
    d.text((X(72), y), "Follow @peka.ai.id  |  Gabung grup WA: s.peka.ai.id/gabung",
           font=f(24), fill=WHT)
    d.text((X(1008), y), f"6/{TOTAL}", font=f(24), fill=MUT, anchor="ra")
    check_boxes(6)
    return img


def main():
    builders = [slide1, slide2, slide3, slide4, slide5, slide6]
    for i, fn in enumerate(builders, start=1):
        img = fn()
        assert img.size == (4096, 4096), (i, img.size)
        path = os.path.join(OUT, f"slide-{i}.png")
        img.save(path)
        print(f"saved {path} {img.size}")


if __name__ == "__main__":
    main()
