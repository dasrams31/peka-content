#!/usr/bin/env python3
"""Build halo-cleaned expression cutouts from expressions-src webps.

The mascot yellow equals the generation background yellow and its
outline is not fully closed, so plain flood fill eats the mascot.
Watershed seeds (border background vs mascot eye column) assign the
yellow, intersected with the closed character silhouette; the
mascot interior that still ends up transparent is repainted yellow
inside a mascot-shaped mask (opaque art untouched) and the mascot
eye/smile are redrawn deterministically. Hair rim is defringed.
Verify with expressions-on-dark.jpg + hair-zoom-dark.jpg.
"""
import os

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "expressions-src")
MAPPING = {
    "thinking": "media-generation-edit-the-character-in-the-firs-0-3b5e3abb-c98f-4242-bd6a-17e819ae9a7b.webp",
    "excited": "media-generation-edit-the-character-in-the-firs-0-47bba901-9a44-4ddb-adab-d582d3587daf.webp",
    "surprised": "media-generation-edit-the-character-in-the-firs-0-63afc055-b5c9-4471-8837-03ce608babf5.webp",
    "wink": "media-generation-edit-the-character-in-the-firs-0-fbe92a9d-7bf1-46fc-b1d8-a9c68eb8f745.webp",
}
# mascot bar center as fraction of cropped asset (verified visually)
CENTERS = {"thinking": (0.54, 0.235), "excited": (0.58, 0.335),
           "surprised": (0.54, 0.235), "wink": (0.60, 0.235)}


def cut(src):
    arr = np.asarray(Image.open(src).convert("RGBA")).astype(float)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    ym = (r > 190) & (g > 150) & (b < 130) & (r - b > 110) & (g - b > 70)
    H, W = ym.shape
    dark = (r < 70) & (g < 60) & (b < 60)
    lab, num = ndimage.label(dark, np.ones((3, 3)))
    best = None
    for i in range(1, num + 1):
        ys, xs = np.where(lab == i)
        if len(ys) >= 500 and ys.mean() < H * 0.45 and xs.mean() > W * 0.3:
            if best is None or len(ys) > best[0]:
                best = (len(ys), ys.mean(), xs.mean())
    yy, xx = np.mgrid[0:H, 0:W]
    mascot_seed = ym & (((yy - best[1]) ** 2 + (xx - best[2]) ** 2)
                        < (H * 0.16) ** 2)
    mascot_seed |= ym & (np.abs(xx - best[2]) < W * 0.09) & \
        (yy > best[1]) & (yy < best[1] + H * 0.42)
    bg_seed = np.zeros_like(ym)
    bg_seed[:6] = ym[:6]; bg_seed[-6:] = ym[-6:]
    bg_seed[:, :6] = ym[:, :6]; bg_seed[:, -6:] = ym[:, -6:]
    seed = bg_seed | mascot_seed
    _, idx = ndimage.distance_transform_edt(~seed, return_indices=True)
    solid = (~ym) | (ym & ~bg_seed[tuple(idx)])
    closed = ndimage.binary_closing(~ym, structure=np.ones((25, 25)))
    filled = ndimage.binary_fill_holes(closed)
    lab, num = ndimage.label(filled, np.ones((3, 3)))
    sizes = ndimage.sum(filled, lab, range(1, num + 1))
    filled = lab == (1 + int(np.argmax(sizes)))
    solid = solid & ndimage.binary_dilation(filled, iterations=3)
    lab, num = ndimage.label(solid, np.ones((3, 3)))
    sizes = ndimage.sum(solid, lab, range(1, num + 1))
    solid = lab == (1 + int(np.argmax(sizes)))
    solid = ndimage.binary_fill_holes(solid)
    arr[..., 3] = np.where(solid, 255, 0)
    sat = solid & (r > 200) & (g > 160) & (b < 120) & (r - b > 120)
    lab, num = ndimage.label(sat, np.ones((3, 3)))
    sizes = ndimage.sum(sat, lab, range(1, num + 1)) if num else []
    mascot = np.zeros_like(sat); islands = np.zeros_like(sat)
    for i in range(1, num + 1):
        if sizes[i - 1] > 3000:
            mascot |= lab == i
        elif sizes[i - 1] > 30:
            islands |= lab == i
    yellowish = (r > 170) & (g > 130) & (b < 150) & (r - b > 80)
    source = solid & ~yellowish
    _, idx = ndimage.distance_transform_edt(~source, return_indices=True)
    arr[..., :3][islands] = arr[..., :3][tuple(idx)][islands]
    guard = ndimage.binary_dilation(mascot, iterations=2)
    near = ndimage.binary_dilation(~solid, iterations=2) & solid
    rim = near & yellowish & ~guard
    arr[..., :3][rim] = arr[..., :3][tuple(idx)][rim]
    out = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"), "RGBA")
    return out.crop(out.getchannel("A").getbbox())


def repaint_mascot(im, name):
    W, H = im.size
    fx, fy = CENTERS[name]
    ex, ey = int(W * fx), int(H * fy)
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    bw = int(W * 0.115)
    d.rounded_rectangle([ex - bw, ey - int(H * 0.085), ex + bw,
                         ey + int(H * 0.345)], radius=bw, fill=255)
    d.ellipse([ex, ey - int(H * 0.085), ex + int(W * 0.30),
               ey + int(H * 0.105)], fill=255)
    arr = np.asarray(im).copy()
    paint = (np.asarray(mask) > 0) & (arr[..., 3] < 40)
    arr[paint] = [255, 214, 10, 255]
    im = Image.fromarray(arr)
    d = ImageDraw.Draw(im)
    er = int(W * 0.052)
    region = arr[max(0, ey - er):ey + er, max(0, ex - er):ex + er]
    dark_px = int(((region[..., 0] < 70) & (region[..., 3] > 40)).sum())
    if dark_px > 400:
        return im
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(20, 20, 20, 255))
    sy = ey + int(H * 0.045); sr = int(W * 0.055)
    d.arc([ex - sr, sy - sr, ex + sr, sy + sr], start=20, end=160,
          fill=(20, 20, 20, 255), width=max(4, W // 90))
    return im


def main():
    for name, fn in MAPPING.items():
        out = repaint_mascot(cut(os.path.join(SRC, fn)), name)
        out.save(os.path.join(HERE, f"anime-yellow-{name}.png"))
        print(name, out.size)
    for fn, head in [("hair-zoom-dark.jpg", True),
                     ("expressions-on-dark.jpg", False)]:
        tiles = []
        for name in MAPPING:
            im = Image.open(os.path.join(
                HERE, f"anime-yellow-{name}.png")).convert("RGBA")
            if head:
                im = im.crop((0, 0, im.width, int(im.height * 0.30)))
                bg = Image.new("RGB", im.size, (18, 18, 40))
                bg.paste(im, (0, 0), im)
                tiles.append(bg.resize((bg.width * 2, bg.height * 2),
                                       Image.NEAREST))
            else:
                im.thumbnail((400, 1100))
                bg = Image.new("RGB", (400, 1100), (18, 18, 40))
                bg.paste(im, ((400 - im.width) // 2, 1100 - im.height), im)
                tiles.append(bg)
        sheet = Image.new("RGB", (sum(t.width for t in tiles),
                                  max(t.height for t in tiles)), (18, 18, 40))
        x = 0
        for t in tiles:
            sheet.paste(t, (x, 0)); x += t.width
        if head:
            sheet.thumbnail((1600, 900))
        sheet.save(os.path.join(HERE, fn), quality=92)
    print("done")


if __name__ == "__main__":
    main()
