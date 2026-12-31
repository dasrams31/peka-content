#!/usr/bin/env python3
"""Clean yellow halo/fringe from Peka anime character assets.

User order 31 Dec 2026: no yellow halo around the hair. The character
art is generated on a solid yellow background, so cutouts can keep
pure-yellow background islands (a blob behind the left hair, bits at
the skirt/shoes) plus a yellow fringe on semi-transparent edge pixels.

This script, for each of the five theme characters:
  1. for a fresh .webp on yellow, removes the border-connected yellow
     background (the yellow P mascot never touches the border);
  2. removes detached pure-yellow background islands (mean G>200,
     area 40..5000; the mascot parts are >20000 px, clothing/shoe
     accents have mean G<=180 and survive) and yellow shoe-shadow
     remnants near the bottom edge;
  3. defringes edge pixels: yellowish pixels within 2px of
     transparency are decontaminated against the yellow background
     and semi-transparent yellowish pixels lose alpha;
  4. v2 (user 31 Dec 2026, yellow still visible): fills enclosed
     transparent holes in the hair (removed highlights) and the
     hollow mascot antenna ball, erases/repaints the remaining
     1-2px yellow outline around hair and body, and browns the
     saturated yellow hair-strand highlights. The large yellow
     mascot component is protected throughout;
  5. crops to the alpha bbox and writes the brand PNG plus the
     reel-v2/assets copy.

Idempotent: running it on already-clean PNGs changes nothing material.
"""
import os
import shutil

import numpy as np
from PIL import Image
from scipy import ndimage

BRAND = os.path.dirname(os.path.abspath(__file__))
REEL_ASSETS = os.path.join(BRAND, "..", "reel-v2", "assets")
BG = np.array([255.0, 208.0, 48.0])  # generation background yellow

# (source webp or None, output png)
CHARACTERS = [
    (None, "peka-anime-character-fullbody-adult-tall.png"),
    (None, "peka-anime-character-cyberpunk.png"),
    (None, "peka-anime-character-kampus.png"),
    ("peka-anime-character-sakura.webp",
     "peka-anime-character-sakura.png"),
    ("peka-anime-character-astronaut.webp",
     "peka-anime-character-astronaut.png"),
]


def yellow_mask(arr):
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    return (a > 40) & (r > 190) & (g > 150) & (b < 130) & \
        (r - b > 110) & (g - b > 70)


def clean(arr):
    """arr: float HxWx4. Returns cleaned float array + removed count."""
    removed = 0
    # 1. fresh opaque webp: remove the yellow background. The mascot
    # is the same yellow and can touch the background through thin
    # anti-aliased bridges, so erode the yellow mask first to break
    # bridges, seed background (border) vs keep (mascot interiors),
    # then assign every yellow pixel to its nearest seed.
    if arr[..., 3].min() > 200:
        ym = yellow_mask(arr)
        eroded = ndimage.binary_erosion(ym, iterations=3)
        lab, num = ndimage.label(eroded, np.ones((3, 3)))
        frame = np.concatenate([lab[:6].ravel(), lab[-6:].ravel(),
                                lab[:, :6].ravel(), lab[:, -6:].ravel()])
        border = set(np.unique(frame)) - {0}
        sizes = ndimage.sum(eroded, lab, range(1, num + 1)) \
            if num else []
        bg_seed = np.isin(lab, list(border)) if border else \
            np.zeros_like(ym)
        keep_seed = np.zeros_like(ym)
        for i in range(1, num + 1):
            if i not in border and sizes[i - 1] > 800:
                keep_seed |= lab == i
        seed = bg_seed | keep_seed
        _, indices = ndimage.distance_transform_edt(
            ~seed, return_indices=True)
        nearest_bg = bg_seed[tuple(indices)]
        kill = ym & nearest_bg
        removed += int(kill.sum())
        arr[..., 3][kill] = 0
    # 2. detached pure-yellow islands + shoe-shadow remnants
    ym = yellow_mask(arr)
    lab, num = ndimage.label(ym, np.ones((3, 3)))
    if num:
        sizes = ndimage.sum(ym, lab, range(1, num + 1))
        objs = ndimage.find_objects(lab)
        for i in range(1, num + 1):
            area = sizes[i - 1]
            if not (40 <= area <= 5000):
                continue
            m = lab == i
            mean = arr[..., :3][m].mean(axis=0)
            near_bottom = objs[i - 1][0].start > 0.92 * arr.shape[0]
            if (mean[1] > 200 and mean[2] < 90) or \
                    (near_bottom and mean[1] > 160 and mean[2] < 90):
                # dilate 2px, take yellowish neighbours with it
                dil = ndimage.binary_dilation(m, iterations=2)
                kill = dil & yellow_mask(arr)
                removed += int(kill.sum())
                arr[..., 3][kill] = 0
    # 3. defringe: yellowish pixels near transparency
    alpha = arr[..., 3]
    transparent = alpha < 40
    near_edge = ndimage.binary_dilation(transparent, iterations=2) & \
        ~transparent
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    yellowish = (r > 170) & (g > 130) & (b < 150) & (r - b > 80)
    fringe = near_edge & yellowish & (alpha < 255)
    if fringe.any():
        a = (alpha[fringe] / 255.0)[:, None]
        fg = (arr[..., :3][fringe] - (1 - a) * BG) / np.maximum(a, 0.05)
        arr[..., :3][fringe] = np.clip(fg, 0, 255)
        alpha[fringe] *= 0.45
    # opaque yellowish edge pixels that are mostly background colour:
    # pull saturation down so no bright yellow rim survives on dark bg
    # Opaque yellow rim (hair strands): repaint from the nearest
    # non-yellowish opaque interior colour. Mascot rim repaints from
    # its dark outline, hair rim from brown hair, so no bright
    # yellow fringe survives on dark canvases.
    rim = near_edge & yellowish & (alpha > 200) & (g > 170)
    source = (alpha > 200) & ~yellowish
    if rim.any() and source.any():
        _, indices = ndimage.distance_transform_edt(
            ~source, return_indices=True)
        arr[..., :3][rim] = arr[..., :3][tuple(indices)][rim]

    # 4. v2 aggressive pass. Protect the mascot: large saturated
    # yellow components (body + antenna), dilated a few px.
    def sat_yellow():
        r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
        return (a > 40) & (r > 200) & (g > 160) & (b < 120) & \
            (r - b > 120)

    mascot = np.zeros(arr.shape[:2], bool)
    lab, num = ndimage.label(sat_yellow(), np.ones((3, 3)))
    if num:
        sizes = ndimage.sum(sat_yellow(), lab, range(1, num + 1))
        for i in range(1, num + 1):
            if sizes[i - 1] > 2000:
                mascot |= lab == i
    mascot_guard = ndimage.binary_dilation(mascot, iterations=4)

    # 4a. fill enclosed transparent holes: hair highlights removed
    # by earlier passes (top of frame, small) and the hollow
    # antenna ball (surrounded by mascot yellow).
    opaque = arr[..., 3] > 40
    holes = ndimage.binary_fill_holes(opaque) & ~opaque
    lab, num = ndimage.label(holes, np.ones((3, 3)))
    if num:
        sizes = ndimage.sum(holes, lab, range(1, num + 1))
        objs = ndimage.find_objects(lab)
        for i in range(1, num + 1):
            area = sizes[i - 1]
            top = objs[i - 1][0].start < 0.40 * arr.shape[0]
            if not top or area > 2500:
                continue
            ring = ndimage.binary_dilation(lab == i, iterations=3) & \
                opaque
            ring_rgb = arr[..., :3][ring]
            brown_mask = ((ring_rgb[:, 0] > ring_rgb[:, 1] + 25) &
                          (ring_rgb[:, 1] > ring_rgb[:, 2]) &
                          (ring_rgb[:, 0] < 210) &
                          (ring_rgb[:, 1] < 140))
            if brown_mask.mean() < 0.45:
                continue
            hole = lab == i
            # large holes: fill only the inset core so a strand-gap
            # does not become a flat shape outside the silhouette;
            # small interior holes fill fully. Fixed clean hair
            # brown, never the olive median of contaminated ring.
            core = ndimage.binary_erosion(hole, iterations=6) \
                if area > 600 else hole
            if not core.any():
                continue
            arr[..., 0][core] = 118
            arr[..., 1][core] = 64
            arr[..., 2][core] = 38
            arr[..., 3][core] = 255
            removed += int(core.sum())
    # moss speckles: yellow-green opaque remnants in strand gaps
    # (top of frame, mascot exempt) repainted brown by luminance
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    moss = np.zeros_like(mascot)
    moss[:int(0.40 * arr.shape[0])] = True
    moss &= ~mascot_guard & (a > 40) & (g >= r - 20) & (g > 70) & \
        (b < 110) & (r < 210)
    if moss.any():
        lum = 0.299 * r[moss] + 0.587 * g[moss] + 0.114 * b[moss]
        arr[..., 0][moss] = np.clip(lum * 1.05, 0, 255)
        arr[..., 1][moss] = np.clip(lum * 0.58, 0, 255)
        arr[..., 2][moss] = np.clip(lum * 0.34, 0, 255)

    # 4b. erase/repaint the remaining yellow outline. Very yellow
    # pixels touching transparency are background remnant: drop
    # them. Yellowish pixels just inside are repainted from the
    # nearest clean interior colour. Mascot guard is exempt;
    # legit orange clothing (g<=150, below the hair) is exempt.
    for _ in range(4):
        r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
        dist = ndimage.distance_transform_edt(a >= 40)
        top_zone = np.zeros_like(mascot)
        top_zone[:int(0.40 * arr.shape[0])] = True
        yellowish2 = (g - b > 45) & (r - b > 60) & (g > 75) & (b < 170)
        very = (g > 150) & (b < 130) & (r > 170)
        edge = (a >= 40) & (dist <= 2.5) & ~mascot_guard
        kill = edge & yellowish2 & very & (dist <= 1.5)
        repaint = edge & yellowish2 & top_zone & ~kill
        if not kill.any() and not repaint.any():
            break
        if repaint.any():
            src = (a > 200) & ~yellowish2 & (dist > 2)
            _, indices = ndimage.distance_transform_edt(
                ~src, return_indices=True)
            arr[..., :3][repaint] = \
                arr[..., :3][tuple(indices)][repaint]
        if kill.any():
            arr[..., 3][kill] = 0
            removed += int(kill.sum())
    # semi-transparent yellowish remnants lose their colour+alpha
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    semi = (a >= 40) & (a < 200) & (g > 140) & (b < 140) & \
        (g - b > 60) & ~mascot_guard
    if semi.any():
        arr[..., 3][semi] = 0
        removed += int(semi.sum())

    # 4c. brown the saturated yellow/amber hair-strand highlights
    # (top of frame only, mascot exempt, skin/eyes excluded by the
    # blue ceiling). Luminance is kept so strands still shine,
    # just brown instead of yellow.
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    hair_sat = np.zeros_like(mascot)
    hair_sat[:int(0.33 * arr.shape[0])] = True
    hair_amber = np.zeros_like(mascot)
    hair_amber[:int(0.30 * arr.shape[0])] = True
    sat = hair_sat & ~mascot_guard & (a > 40) & (r > 160) & \
        (g > 120) & (b < 130) & (g - b > 55)
    if sat.any():
        lum = 0.299 * r[sat] + 0.587 * g[sat] + 0.114 * b[sat]
        t = np.clip((g[sat] - 120) / 80.0, 0, 1) * 0.9
        brown = np.stack([lum * 0.92, lum * 0.48, lum * 0.24], axis=1)
        arr[..., :3][sat] = arr[..., :3][sat] * (1 - t[:, None]) + \
            np.clip(brown, 0, 255) * t[:, None]
    return arr, removed


def main():
    for src_name, out_name in CHARACTERS:
        src = os.path.join(BRAND, src_name or out_name)
        im = Image.open(src).convert("RGBA")
        arr = np.array(im).astype(float)
        arr, removed = clean(arr)
        out = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"), "RGBA")
        out = out.crop(out.getchannel("A").getbbox())
        if "sakura" in out_name:
            # hollow antenna ball/stem: outline only, interior was
            # removed as background. Refill transparent interior
            # with mascot yellow (disc + stem quad, relative coords
            # measured on the 696x1506 asset).
            carr = np.array(out).astype(float)
            hh, ww = carr.shape[:2]
            yy, xx = np.mgrid[0:hh, 0:ww]
            disc = ((xx - 0.869 * ww) ** 2 +
                    (yy - 0.149 * hh) ** 2) < (0.052 * ww) ** 2
            stem = (yy > 0.165 * hh) & (yy < 0.225 * hh) & \
                (np.abs(xx - (0.845 * ww - (yy - 0.165 * hh) * 0.35))
                 < 0.016 * ww)
            refill = (disc | stem) & (carr[..., 3] < 40)
            carr[..., 0][refill] = 255
            carr[..., 1][refill] = 214
            carr[..., 2][refill] = 40
            carr[..., 3][refill] = 255
            out = Image.fromarray(np.clip(carr, 0, 255).astype("uint8"), "RGBA")
        dst = os.path.join(BRAND, out_name)
        out.save(dst)
        reel_dst = os.path.join(REEL_ASSETS, out_name)
        if os.path.isdir(REEL_ASSETS):
            shutil.copyfile(dst, reel_dst)
        print(out_name, out.size, "removed", removed)


if __name__ == "__main__":
    main()
