#!/usr/bin/env python3
"""Blog cover builder (16:9 2048x1152) with anti-monoton variant.

Locked 31 Dec 2026: every Peka blog cover uses the edition theme
(5 outfit themes) plus the edition variant (character position,
expression, text style, background pattern, signature motif of the
content type), real logo pasted deterministically, hook readable
in 2 seconds, no text under the character.

Usage:
  python3 make_blog_cover.py --title "Hook besar" --number "200RB" \
      --kicker "BANSOS" --content-type bansos \
      --edition-key 2027-01-01-auth0 --out cover.jpg [--theme anime-yellow]
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from peka_themes import THEMES, pick_theme  # noqa: E402
from peka_variants import (apply_theme_signature, pick_variant, paste_character,  # noqa: E402
                           draw_background, draw_motif, draw_kicker,
                           draw_highlight)

W, H = 2048, 1152
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(FB, size)


def hexcol(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def build(title, number, kicker, content_type, edition_key, out,
          theme_name=None, pinned_variant=None):
    name = pick_theme(theme_name)
    theme = dict(THEMES[name], name=name)
    variant = apply_theme_signature(
        pick_variant(content_type, edition_key, pinned=pinned_variant),
        name, content_type)
    img = Image.new("RGB", (W, H), hexcol(theme["bg"]))
    draw_background(img, variant, theme)
    kind, boundary = paste_character(img, theme, variant)
    d = ImageDraw.Draw(img)
    if kind == "left":
        x0, x1 = boundary, W - 90
    elif kind == "top":
        x0, x1 = 90, W - 90
    else:
        x0, x1 = 90, boundary
    text_w = x1 - x0
    if kind == "top":  # bottom-center character: keep hook clear
        text_w = min(text_w, int(W * 0.44))
        x1 = x0 + text_w
    # signature motif, decor zone under the text block
    draw_motif(d, variant, theme,
               (x0, H - 380, x0 + min(560, text_w - 60), H - 180),
               scale=0.85)
    d = ImageDraw.Draw(img)
    y = 90
    if kicker:
        draw_kicker(d, variant, theme, (x0, y), kicker.upper(), font(44))
        y += 120
    align = variant.get("text_align", "left")
    size = 118
    while size > 56 and len(wrap(d, title, font(size), text_w)) > 3:
        size -= 8
    fnt = font(size)
    for line in wrap(d, title, fnt, text_w)[:3]:
        lw = d.textlength(line, font=fnt)
        lx = x0 if align in ("left", "staggered") else \
            x0 + (text_w - lw) / 2 if align == "center" else x1 - lw
        if variant.get("hook_style") == "highlight-band":
            draw_highlight(d, variant, theme,
                           (lx, y, lx + lw, y + size))
            d = ImageDraw.Draw(img)
        if variant.get("outline_shadow") == "hard-shadow":
            d.text((lx + 6, y + 6), line, font=fnt,
                   fill=hexcol(theme["accent"]))
        d.text((lx, y), line, font=fnt, fill=hexcol(theme["text"]))
        y += int(size * 1.18)
    if number:
        nf = font(170)
        while nf.size > 70 and d.textlength(number, font=nf) > text_w:
            nf = font(nf.size - 10)
        if variant.get("number_style") == "highlight-marker":
            draw_highlight(d, variant, theme,
                           (x0, y + 10, x0 + d.textlength(number, font=nf),
                            y + 180))
            d = ImageDraw.Draw(img)
        d.text((x0, y + 10), number, font=nf,
               fill=hexcol(theme["accent"]))
    # real logo tile, small, bottom corner clear of character
    logo = Image.open(os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "peka-avatar-1080.png")).convert("RGB").resize((84, 84),
                                                       Image.LANCZOS)
    lx = W - 120 if kind == "left" else 36
    img.paste(logo, (lx, H - 120))
    d = ImageDraw.Draw(img)
    d.text((lx + 100 if kind != "left" else lx - 260, H - 96),
           "@peka.ai.id", font=font(40), fill=hexcol(theme["text"]))
    img.save(out, quality=92)
    return variant


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--number", default="")
    ap.add_argument("--kicker", default="")
    ap.add_argument("--content-type", default="blog-cover")
    ap.add_argument("--edition-key", default=None)
    ap.add_argument("--theme", default=None)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    v = build(args.title, args.number, args.kicker, args.content_type,
              args.edition_key, args.out, args.theme)
    print(args.out, v["position"], v["expression"], v["signature"])
