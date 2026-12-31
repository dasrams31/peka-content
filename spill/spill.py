#!/usr/bin/env python3
"""Peka SPILL series - anime x AI carousel (4096x4096, 4K).

Reference-card layout, locked 2026-12-31 per ANIME-DESIGN-SYSTEM.md
("Reference card layout", brand/peka-anime-reference-card-2027.jpg):
bright yellow canvas #FFD030, halftone dots, orange sparkles, big
black type narrowed to the left two thirds, a giant orange keyword,
and the large anime character (brand/peka-anime-character.png, yellow
background keyed out) as a panel in the right third over a cream
curved shape. No small circle sticker. The real logo tile
(brand/peka-avatar-1080.png) is pasted separately, small, in the
bottom-left lockup on panel slides. Dense middle slides keep their
full-width tables below a compact header panel so data never runs
under the character.

Usage: python3 spill.py --out <dir>
"""
import argparse
import os

from PIL import Image, ImageDraw, ImageFont

S = 4096 / 1080
W = H = 4096
CANVAS = "#FFD030"
PAPER = CANVAS  # legacy name, imported by spill_repo_carousel
INK = "#161616"
ORANGE = "#E85D00"
YEL = "#ffd60a"  # bright yellow, for text on black panels only
CARD = "#ffffff"
CREAM = "#FFF6DC"  # curved shape behind the character panel
DESC = "#33302a"
HAIR = "#f0d9a0"
GRY = "#6b5510"
DOT = (242, 176, 0)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

BRAND = "/home/hatch/workspace/peka-content/brand"
CHARACTER = os.path.join(BRAND, "peka-anime-character.png")
LOGO_TILE = os.path.join(BRAND, "peka-avatar-1080.png")

# Reference-card geometry (1080-space): all text lives left of
# TEXT_RIGHT, the character panel owns the right third from PANEL_X.
TEXT_LEFT = 70
TEXT_RIGHT = 690
TEXT_W = TEXT_RIGHT - TEXT_LEFT
PANEL_X = 640


def X(v):
    return int(round(v * S))


def f(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, X(sz))


def mono(sz, bold=False):
    return ImageFont.truetype(FB if bold else FM, X(sz))


# --- anime style helpers (shared by spill_repo_card / carousel) ---

def halftone(d, w=W, h=H):
    """Halftone dot clusters fading out of the top-left and
    bottom-right corners. Coordinates are raw pixels."""
    step = max(28, w // 30)
    for cx, cy in ((0, 0), (w, h)):
        for gy in range(0, h // 3, step):
            for gx in range(0, w // 3, step):
                dist = (gx * gx + gy * gy) ** 0.5
                r = step * 0.30 * max(0.0, 1 - dist / (w / 3))
                if r < 2:
                    continue
                x = cx + gx if cx == 0 else cx - gx
                y = cy + gy if cy == 0 else cy - gy
                d.ellipse([x - r, y - r, x + r, y + r], fill=DOT)


def sparkle(d, cx, cy, r, fill=ORANGE):
    """Four-point anime sparkle, raw pixel coordinates."""
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
               (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)],
              fill=fill)


def sparkles(d, w=W, h=H):
    # Left sparkles sit in the margin left of the text column and
    # right ones on the cream panel, never over headline or body text.
    for fx, fy, fr in ((0.033, 0.17, 0.016), (0.97, 0.62, 0.016),
                       (0.033, 0.60, 0.013), (0.95, 0.80, 0.020),
                       (0.90, 0.055, 0.013)):
        sparkle(d, w * fx, h * fy, w * fr)


_char_cache = None
_logo_cache = None


def keyed_character():
    """brand/peka-anime-character.png with its flat yellow background
    keyed to transparency, so the character can sit on the cream
    curved shape like the 2027 reference card. The background is a
    saturated yellow (R-B and G-B both > 160); skin, cream cardigan,
    white shirt, and brown hair all sit far below that, so a soft
    ramp on min(R-B, G-B) keys cleanly with an anti-aliased edge."""
    global _char_cache
    if _char_cache is None:
        import numpy as np
        src = Image.open(CHARACTER).convert("RGB")
        a = np.asarray(src).astype(np.int16)
        yellowness = np.minimum(a[:, :, 0] - a[:, :, 2],
                                a[:, :, 1] - a[:, :, 2])
        alpha = np.clip((165 - yellowness.astype(np.int32)) * 255 // 55, 0, 255)
        out = np.dstack([np.asarray(src), alpha.astype(np.uint8)])
        _char_cache = Image.fromarray(out, "RGBA")
    return _char_cache


def character_panel(img, mode="full"):
    """Large anime character panel in the right third (reference card
    2027): cream curved shape behind her, upper body, waving and
    pointing. mode="full" is the cover/closing treatment (character
    ~44% of canvas width, cream wave to the bottom-right corner, text
    column ends at TEXT_RIGHT). mode="header" is the compact band for
    dense slides: same panel language in the header zone only, so the
    full-width table or browser window below stays clean. Raw-pixel
    geometry derives from the 1080-space constants via X()."""
    d = ImageDraw.Draw(img)

    def faded(size):
        # The source art ends at the waist; fade the bottom edge so
        # the torso dissolves into the cream shape instead of ending
        # in a straight crop line.
        import numpy as np
        char = keyed_character().resize((size, size), Image.LANCZOS)
        a = np.asarray(char).astype(np.float32)
        ramp = np.ones(size, dtype=np.float32)
        fade = int(size * 0.16)
        ramp[-fade:] = np.linspace(1.0, 0.0, fade)
        a[:, :, 3] *= ramp[:, None]
        return Image.fromarray(a.astype(np.uint8), "RGBA")

    if mode == "full":
        # Cream curved shape: big ellipse down the right side plus the
        # bottom wave from the reference card. Leftmost edge stays
        # right of the text column.
        d.ellipse([X(712), X(300), X(1330), X(1180)], fill=CREAM)
        d.ellipse([X(700), X(820), X(1380), X(1260)], fill=CREAM)
        sparkle(d, X(1018), X(742), X(20))
        sparkle(d, X(742), X(700), X(13))
        char = faded(X(478))
        img.paste(char, (X(PANEL_X), X(104)), char)
    elif mode == "header":
        d.ellipse([X(726), X(132), X(1240), X(560)], fill=CREAM)
        char = faded(X(318))
        img.paste(char, (X(748), X(104)), char)
    elif mode == "repo-header":
        # Repo slide header band (raw px, canvas 4096): the browser
        # window starts at y=840, so the panel lives above it, right
        # side, clear of the stamp, lockup, and counter on the left.
        d.ellipse([3050, 70, 4350, 900], fill=CREAM)
        char = faded(820)
        img.paste(char, (3260, -10), char)
    else:
        raise ValueError(f"unknown character panel mode: {mode!r}")
    return ImageDraw.Draw(img)


def logo_tile(img, x, y, size_px):
    """Real Peka logo tile pasted deterministically, rounded corners."""
    global _logo_cache
    if _logo_cache is None:
        _logo_cache = Image.open(LOGO_TILE).convert("RGB")
    tile = _logo_cache.resize((size_px, size_px), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (size_px, size_px), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size_px - 1, size_px - 1], radius=int(size_px * 0.22), fill=255)
    tile.putalpha(mask)
    img.paste(tile, (int(x), int(y)), tile)


def lockup(img, d, cy=95, mh=46):
    """Header lockup: real logo tile + peka.ai.id, right edge x=1010
    (1080-space), same geometry as the locked spec. Used on dense
    header-panel slides, above the character's head."""
    cy_px, mh_px = X(cy), X(mh)
    tf = f(34)
    label = "peka.ai.id"
    ascent, descent = tf.getmetrics()
    tx = X(1010) - d.textlength(label, font=tf)
    ty = cy_px - (ascent + descent) // 2
    mx = tx - X(12) - mh_px
    my = cy_px - mh_px // 2
    logo_tile(img, mx, my, mh_px)
    d.text((tx, ty), label, font=tf, fill=INK)


def bottom_lockup(img, d, y=946):
    """Reference-card lockup: small real logo tile + Peka AI |
    @peka.ai.id at the bottom left, clear of the character panel.
    Logo tile is X(46) on a 4096 canvas, under the 6% closing cap."""
    size = X(46)
    logo_tile(img, X(TEXT_LEFT), X(y), size)
    tf = f(30)
    ascent, descent = tf.getmetrics()
    ty = X(y) + (size - (ascent + descent)) // 2
    tx = X(TEXT_LEFT) + size + X(16)
    d.text((tx, ty), "Peka ", font=tf, fill=INK)
    tx += d.textlength("Peka ", font=tf)
    d.text((tx, ty), "AI", font=tf, fill=ORANGE)
    tx += d.textlength("AI", font=tf)
    d.text((tx + X(14), ty), "|  @peka.ai.id", font=f(28, False), fill=INK)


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


def stamp(img, x, y, label="SPILL", size=54, angle=4):
    """Rotated sticker stamp, top-left area: white fill, black border."""
    layer = Image.new("RGBA", (X(360), X(150)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    tf = f(size)
    tw = ld.textlength(label, font=tf)
    bw, bh = int(tw + X(44)), X(104)
    ld.rounded_rectangle([X(4), X(4), bw, bh], radius=X(20),
                         fill=(255, 255, 255, 255), outline=(22, 22, 22, 255),
                         width=X(5))
    ascent, descent = tf.getmetrics()
    ld.text(((bw - tw) / 2, (bh - (ascent + descent)) / 2), label, font=tf, fill=INK)
    layer = layer.crop((0, 0, bw + X(8), bh + X(8))).rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (X(x), X(y)), layer)


def highlight(d, x, y, text, font):
    """White rounded card behind text drawn at (x, y). Returns width."""
    tw = d.textlength(text, font=font)
    ascent, descent = font.getmetrics()
    d.rounded_rectangle([x - X(14), y - X(2), x + tw + X(14),
                         y + ascent + descent + X(4)],
                        radius=X(22), fill=CARD, outline=INK, width=X(4))
    d.text((x, y), text, font=font, fill=INK)
    return tw


def fit_font(d, text, size, max_w, bold=True):
    """Largest f(size) at or below size whose text fits max_w px."""
    while size > 24 and d.textlength(text, font=f(size, bold)) > max_w:
        size -= 2
    return f(size, bold)


def orange_keyword(d, x, y, text, size=96, max_w=None):
    """Giant orange keyword with the reference card's black offset
    shadow, shrunk to the text column. Returns the font used."""
    if max_w is None:
        max_w = X(TEXT_W)
    font = fit_font(d, text, size, max_w)
    d.text((x + X(5), y + X(5)), text, font=font, fill=INK)
    d.text((x, y), text, font=font, fill=ORANGE)
    return font


def header(img, d, page, total=5, panel="full"):
    stamp(img, 56, 44)
    d = ImageDraw.Draw(img)
    if panel == "header":
        # Dense slide: lockup stays top-right, above the compact
        # character panel's head.
        lockup(img, d)
    elif panel == "full":
        # Reference card: small logo lockup bottom left; the right
        # third belongs to the character, nothing sits over her.
        bottom_lockup(img, d)
    return ImageDraw.Draw(img)


def footer(d, page, total=5, right=TEXT_RIGHT):
    """Community line + page number inside the text column, so the
    footer never runs under the character panel."""
    y = X(1022)
    d.text((X(TEXT_LEFT), y), "GABUNG KE KOMUNITAS KAMI: S.PEKA.AI.ID/GABUNG",
           font=mono(19), fill=INK)
    pg = f"{page:02d} / {total:02d}"
    d.text((X(right) - d.textlength(pg, font=mono(19)), y), pg,
           font=mono(19), fill=INK)


def base(page, panel="full"):
    """Yellow poster canvas with the character panel. panel="full"
    for cover/closing slides (text column TEXT_LEFT..TEXT_RIGHT),
    panel="header" for dense slides whose table runs full width
    below the header band."""
    img = Image.new("RGB", (W, H), CANVAS)
    d = ImageDraw.Draw(img)
    halftone(d)
    sparkles(d)
    d = character_panel(img, panel)
    d = header(img, d, page, panel=panel)
    return img, d


def skill_table(d, rows, y0):
    """Two-column table on a white rounded card: index + name left,
    desc right. Row height adapts to the taller column."""
    name_f, desc_f, idx_f = f(32), f(28, False), mono(24, bold=True)
    prepared = []
    y = y0
    for name, desc in rows:
        name_lines = wrap(d, name, name_f, X(268))
        desc_lines = wrap(d, desc, desc_f, X(560))
        content_h = max(len(name_lines) * 40, len(desc_lines) * 38)
        prepared.append((name_lines, desc_lines, y, content_h))
        y += 12 + content_h + 12
    d.rounded_rectangle([X(54), X(y0 - 8), X(1026), X(y + 2)],
                        radius=X(28), fill=CARD, outline=INK, width=X(4))
    for i, (name_lines, desc_lines, ry, content_h) in enumerate(prepared):
        if i > 0:
            d.line([X(86), X(ry), X(994), X(ry)], fill=HAIR, width=X(2))
        top = ry + 12
        d.text((X(86), X(top + 4)), f"{i + 1:02d}", font=idx_f, fill=ORANGE)
        ny = top
        for ln in name_lines:
            d.text((X(144), X(ny)), ln, font=name_f, fill=INK)
            ny += 40
        dy = top
        for ln in desc_lines:
            d.text((X(432), X(dy)), ln, font=desc_f, fill=DESC)
            dy += 38
    return y


def verdict(d, text, y=948):
    d.rounded_rectangle([X(70), X(y), X(1010), X(y + 58)],
                        radius=X(29), fill=CARD, outline=INK, width=X(4))
    size = 27
    tf = f(size)
    while size > 17 and d.textlength(text, font=tf) > X(880):
        size -= 1
        tf = f(size)
    tw = d.textlength(text, font=tf)
    ascent, descent = tf.getmetrics()
    d.text((X(540) - tw / 2, X(y + 29) - (ascent + descent) / 2), text, font=tf, fill=INK)


def agent_head(d, num, name, tag):
    d.text((X(TEXT_LEFT), X(166)), f"FILE {num} // AGENT",
           font=mono(24), fill=GRY)
    d.rectangle([X(TEXT_LEFT), X(202), X(TEXT_LEFT + 48), X(214)], fill=ORANGE)
    orange_keyword(d, X(TEXT_LEFT), X(220), name, size=92)
    tag_f = fit_font(d, tag, 30, X(TEXT_W), bold=False)
    d.text((X(TEXT_LEFT), X(340)), tag, font=tag_f, fill=DESC)


# ---------------------------------------------------------------- slides

def slide1(out):
    img, d = base(1, panel="full")
    d.text((X(TEXT_LEFT), X(172)), "CONTEKAN PEKA // EDISI AGENT AI",
           font=mono(24), fill=GRY)
    # Headline narrowed to the left two thirds, clear of the panel.
    tf = fit_font(d, "SKILL AGENT AI", 80, X(TEXT_W - 28))
    y = 214
    highlight(d, X(TEXT_LEFT), X(y), "SKILL AGENT AI", tf)
    y += 94
    d.text((X(TEXT_LEFT), X(y)), "YANG KEPAKAI", font=tf, fill=INK)
    y += 94
    orange_keyword(d, X(TEXT_LEFT), X(y), "BENERAN", size=80)
    sub = ("Claude sama Hermes. Dua agent AI yang bisa dipasangin "
           "skill buat ngoding, ngedit dokumen, sampai jalanin tugas otomatis.")
    sy = 524
    for ln in wrap(d, sub, f(29, False), X(TEXT_W)):
        d.text((X(TEXT_LEFT), X(sy)), ln, font=f(29, False), fill=DESC)
        sy += 41
    gf = f(26)
    gt = "Geser buat contekan lengkapnya >>>"
    d.text((X(TEXT_RIGHT) - d.textlength(gt, font=gf), X(716)), gt,
           font=gf, fill=INK)
    chips = [
        ("CLAUDE", "jago ngoding + dokumen"),
        ("HERMES", "otonom 24/7, belajar sendiri"),
    ]
    cy = 756
    for name, role in chips:
        d.rounded_rectangle([X(TEXT_LEFT), X(cy), X(TEXT_RIGHT), X(cy + 64)],
                            radius=X(22), fill=CARD, outline=INK, width=X(4))
        d.text((X(94), X(cy + 14)), name, font=f(31), fill=ORANGE)
        rf = fit_font(d, role, 24, X(330), bold=False)
        d.text((X(TEXT_RIGHT - 24) - d.textlength(role, font=rf), X(cy + 18)),
               role, font=rf, fill=INK)
        cy += 78
    footer(d, 1)
    img.save(os.path.join(out, "spill-01.png"))


def slide2(out):
    img, d = base(2, panel="header")
    d.text((X(TEXT_LEFT), X(168)), "DASAR DULU // 30 DETIK PAHAM",
           font=mono(24), fill=GRY)
    tf = fit_font(d, "Skill itu apa sih?", 66, X(TEXT_W - 28))
    highlight(d, X(TEXT_LEFT), X(206), "Skill itu apa sih?", tf)
    lead = ("Anggap aja skill itu SOP buat agent AI. Satu folder isinya file "
            "SKILL.md: instruksi langkah demi langkah, kadang plus script. "
            "Agent baca cuma pas topiknya relevan, jadi konteks nggak kepenuhan.")
    ly = 306
    for ln in wrap(d, lead, f(28, False), X(TEXT_W)):
        d.text((X(TEXT_LEFT), X(ly)), ln, font=f(28, False), fill=DESC)
        ly += 39
    rows = [
        ("SEKALI BIKIN, PAKAI TERUS",
         "Ditulis sekali, dipakai agent berkali-kali. Nggak perlu dijelasin ulang."),
        ("FORMAT TERBUKA",
         "Standar agentskills.io. Satu skill jalan di Claude, Hermes, dan agent lain."),
        ("BISA DARI KOMUNITAS",
         "Nggak harus nulis sendiri. Tinggal install skill bikinan komunitas."),
        ("MAKIN LAMA MAKIN PINTER",
         "Hermes nulis skill sendiri dari pengalaman. Agent lain tinggal diajarin."),
    ]
    skill_table(d, rows, 520)
    footer(d, 2, right=1010)
    img.save(os.path.join(out, "spill-02.png"))


def slide_agent(out, page, num, name, tag, rows, verdict_text):
    img, d = base(page, panel="header")
    agent_head(d, num, name, tag)
    skill_table(d, rows, 392)
    verdict(d, verdict_text)
    footer(d, page, right=1010)
    img.save(os.path.join(out, f"spill-{page:02d}.png"))


def slide6(out):
    img, d = base(5, panel="full")
    d.text((X(TEXT_LEFT), X(168)), "PENUTUP // PILIH SENJATA",
           font=mono(24), fill=GRY)
    # Two stacked lines in the text column; the question keyword is
    # the giant orange element, clear of the character panel.
    tf = fit_font(d, "Jadi, pilih", 76, X(TEXT_W))
    d.text((X(TEXT_LEFT), X(206)), "Jadi, pilih", font=tf, fill=INK)
    orange_keyword(d, X(TEXT_LEFT), X(296), "yang mana?", size=76)
    cards = [
        ("Ngoding + dokumen serius", "CLAUDE"),
        ("Asisten 24/7 yang belajar sendiri", "HERMES"),
    ]
    cy = 420
    for need, agent in cards:
        d.rounded_rectangle([X(TEXT_LEFT), X(cy), X(TEXT_RIGHT), X(cy + 96)],
                            radius=X(26), fill=CARD, outline=INK, width=X(4))
        need_f = fit_font(d, need, 27, X(TEXT_W - 56), bold=False)
        d.text((X(96), X(cy + 16)), need, font=need_f, fill=DESC)
        af = f(40)
        d.text((X(TEXT_RIGHT - 28) - d.textlength(agent, font=af),
                X(cy + 46)), agent, font=af, fill=ORANGE)
        cy += 112
    closing = ("Keduanya pakai format skill yang mirip. Belajar satu, sisanya gampang. "
               "Yang penting bukan agent-nya, tapi skill apa yang kamu pasang di dalamnya.")
    ly = cy + 16
    for ln in wrap(d, closing, f(27, False), X(TEXT_W)):
        d.text((X(TEXT_LEFT), X(ly)), ln, font=f(27, False), fill=DESC)
        ly += 37
    cf = fit_font(d, "Follow @peka.ai.id buat spill berikutnya.", 29, X(TEXT_W))
    d.text((X(TEXT_LEFT), X(ly + 18)),
           "Follow @peka.ai.id buat spill berikutnya.", font=cf, fill=INK)
    d.text((X(TEXT_LEFT), X(ly + 58)),
           "Save postingan ini buat contekan.", font=cf, fill=INK)
    footer(d, 5)
    img.save(os.path.join(out, "spill-05.png"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    slide1(a.out)
    slide2(a.out)
    slide_agent(a.out, 3, "01", "CLAUDE", "Andalan buat ngoding dan dokumen serius", [
        ("DOKUMEN OFFICE",
         "Bikin dan edit Word, Excel, PowerPoint, PDF dari chat. Format tetap rapi."),
        ("CODE REVIEW",
         "Claude Code baca repo kamu di terminal, cari bug, kasih usulan perbaikan."),
        ("FRONTEND DESIGN",
         "Bikin UI web yang nggak generik dan nggak terasa template pasaran."),
        ("TESTING WEB",
         "Jalanin aplikasi otomatis: klik, isi form, screenshot, lapor bug."),
        ("SKILL SENDIRI",
         "Tulis SKILL.md buat workflow tim. Sekali tulis, konsisten seterusnya."),
    ], "Paling matang buat kerja kantoran dan programming harian.")
    slide_agent(a.out, 4, "02", "HERMES", "Agent otonom open source dari Nous Research", [
        ("BELAJAR SENDIRI",
         "Habis tugas berat, Hermes nulis skill sendiri. Tugas serupa jadi lebih cepat."),
        ("MEMORY PERSISTEN",
         "Ingat preferensi dan proyek lintas sesi. Nggak mulai dari nol tiap chat."),
        ("JALAN 24/7",
         "Nginap di VPS: cron, monitoring, laporan otomatis jalan sendiri."),
        ("BANYAK APLIKASI",
         "Telegram, WhatsApp, Discord, Slack, email. Satu otak di semua aplikasi."),
        ("MODEL BEBAS",
         "Claude, GPT, Gemini, sampai model lokal. Ganti provider tanpa ganti agent."),
    ], "Paling otonom. Cocok buat asisten yang kerja terus di belakang layar.")
    slide6(a.out)
    print("done:", sorted(os.listdir(a.out)))


if __name__ == "__main__":
    main()
