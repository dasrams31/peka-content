#!/usr/bin/env python3
"""Neat anti-monoton grid + living carousel sample (1 Jan 2027 fix).

Character always whole: uniform contain, safe margins, no crop,
no stretch. Edition 9 replaced: astronaut bottom-center price-tag,
totally different from edition 1 yellow right-panel.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import peka_themes, peka_variants as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "variant-sample")
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)

def hexc(c):
    c = c.lstrip("#"); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))

def paste_whole(img, path, box, flip=False):
    """Contain whole character in box, uniform scale, centered."""
    char = Image.open(path).convert("RGBA")
    char = char.crop(char.getchannel("A").getbbox())
    if flip:
        char = ImageOps.mirror(char)
    x0, y0, x1, y1 = box
    scale = min((x1-x0)/char.width, (y1-y0)/char.height)
    w, h = int(char.width*scale), int(char.height*scale)
    char = char.resize((w, h), Image.LANCZOS)
    img.paste(char, (x0+(x1-x0-w)//2, y1-h), char)
    return (x0+(x1-x0-w)//2, y1-h, w, h)

# theme, type, label, side, expression
EDITIONS = [
    ("anime-yellow", "spill", "SPILL REPO", "right", "excited"),
    ("anime-cyberpunk", "bansos", "BANSOS", "left", "smile"),
    ("anime-kampus", "prompt", "PROMPT", "right", "smile"),
    ("anime-sakura", "hm", "KABAR AI", "left", "smile"),
    ("anime-astronaut", "katalog", "KATALOG", "right", "smile"),
    ("anime-cyberpunk", "komik", "KOMIK", "right", "smile"),
    ("anime-kampus", "bandingin", "BANDINGIN", "left", "smile"),
    ("anime-sakura", "coba-dulu", "COBA DULU", "right", "smile"),
    ("anime-astronaut", "gratisan-ai", "GRATISAN", "center", "smile"),
]

def cell(idx, theme_name, ctype, label, side, expr):
    S = 800
    theme = dict(peka_themes.THEMES[theme_name]); theme["name"] = theme_name
    variant = V.pick_variant(ctype, f"gridfix-{idx}", advance=False)
    variant["expression"] = expr
    img = Image.new("RGB", (S, S), hexc(theme["bg"]))
    V.draw_background(img, variant, theme)
    d = ImageDraw.Draw(img, "RGBA")
    # character zone + panel, fully inside margins
    if side == "right":
        zone = (470, 120, 760, 730); tx = 48; align = "left"
    elif side == "left":
        zone = (40, 120, 330, 730); tx = 752; align = "right"
    else:
        zone = (255, 300, 545, 740); tx = 400; align = "center"
    d.rounded_rectangle([zone[0]-14, zone[1]-6, zone[2]+14, zone[3]+18],
                        radius=42, fill=hexc(theme["panel"])+(235,),
                        outline=hexc(theme["border"])+(255,), width=5)
    path, _ = V.character_for(theme, variant)
    paste_whole(img, path, zone, flip=(side == "left"))
    d = ImageDraw.Draw(img, "RGBA")
    # kicker pill
    kf = font(30); tw = d.textlength("PEKA AI", font=kf)
    kx = tx if align == "left" else tx-tw-36 if align == "right" else tx-(tw+36)//2
    d.rounded_rectangle([kx, 44, kx+tw+36, 98], radius=27,
                        fill=hexc(theme["chip_bg"]), outline=hexc(theme["border"]), width=3)
    d.text((kx+18, 56), "PEKA AI", font=kf, fill=hexc(theme["chip_text"]))
    # title + number, clear of character zone
    tf = font(58); nf = font(110)
    anchor = {"left": "la", "right": "ra", "center": "ma"}[align]
    ty = 130 if side != "center" else 120
    d.text((tx, ty), label, font=tf, fill=hexc(theme["text"]), anchor=anchor)
    d.text((tx, ty+78), str(idx), font=nf, fill=hexc(theme["accent"]), anchor=anchor)
    # motif card in text column
    if side == "right":
        box = (48, 520, 420, 680)
    elif side == "left":
        box = (380, 520, 752, 680)
    else:
        box = (40, 300, 228, 430)
    V.draw_motif(d, variant, theme, box, scale=0.55)
    # footer chip
    ff = font(28); ft = "@peka.ai.id"
    fw = d.textlength(ft, font=ff)
    d.rounded_rectangle([40, 728, 40+fw+32, 780], radius=16,
                        fill=hexc(theme["chip_bg"]))
    d.text((56, 740), ft, font=ff, fill=hexc(theme["chip_text"]))
    return img

def main():
    cells = [cell(i+1, *e) for i, e in enumerate(EDITIONS)]
    grid = Image.new("RGB", (2400, 2400), (255, 255, 255))
    for i, c in enumerate(cells):
        grid.paste(c, ((i % 3)*800, (i//3)*800))
    grid.save(os.path.join(OUT, "grid-zigzag.jpg"), quality=92)
    for i, c in enumerate(cells):
        c.save(os.path.join(OUT, f"grid-{i}.jpg"), quality=92)
    # living carousel: 3 slides, expression+position change, whole char
    slides = []
    specs = [("surprised", "right", "GEMINI VS", "CLAUDE"),
             ("thinking", "left", "200RB TOKEN", "GRATIS"),
             ("excited", "center", "PILIH", "MANA?")]
    for i, (expr, side, l1, l2) in enumerate(specs):
        theme = dict(peka_themes.THEMES["anime-yellow"]); theme["name"] = "anime-yellow"
        variant = V.pick_variant("bandingin", f"livingfix-{i}", advance=False)
        variant["expression"] = expr
        img = Image.new("RGB", (800, 1000), hexc(theme["bg"]))
        V.draw_background(img, variant, theme)
        d = ImageDraw.Draw(img, "RGBA")
        zone = {"right": (460, 170, 750, 880), "left": (50, 260, 340, 880),
                "center": (255, 380, 545, 900)}[side]
        d.rounded_rectangle([zone[0]-14, zone[1]-6, zone[2]+14, zone[3]+16],
                            radius=42, fill=hexc(theme["panel"])+(235,),
                            outline=hexc(theme["border"]), width=5)
        path, _ = V.character_for(theme, variant)
        paste_whole(img, path, zone, flip=(side == "left"))
        d = ImageDraw.Draw(img, "RGBA")
        tx, anchor = (48, "la") if side == "right" else (752, "ra") if side == "left" else (400, "ma")
        d.text((tx, 90 if side != "center" else 80), l1, font=font(62),
               fill=hexc(theme["text"]), anchor=anchor)
        d.text((tx, 168 if side != "center" else 158), l2, font=font(62),
               fill=hexc(theme["accent"]), anchor=anchor)
        ff = font(26); ft = "GABUNG: S.PEKA.AI.ID/GABUNG"
        fw = d.textlength(ft, font=ff)
        d.rounded_rectangle([40, 920, 40+fw+32, 972], radius=16, fill=hexc(theme["chip_bg"]))
        d.text((56, 933), ft, font=ff, fill=hexc(theme["chip_text"]))
        d.text((760, 933), f"0{i+1}/03", font=ff, fill=hexc(theme["text"]), anchor="ra")
        slides.append(img)
    sheet = Image.new("RGB", (2400, 1000), (255, 255, 255))
    for i, s in enumerate(slides):
        sheet.paste(s, (i*800, 0))
    sheet.save(os.path.join(OUT, "living-carousel.jpg"), quality=92)
    print("rendered grid + living")

if __name__ == "__main__":
    main()
