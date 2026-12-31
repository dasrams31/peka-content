#!/usr/bin/env python3
"""Build transparent character cutouts for the 2027 reference-card layout.

The source character assets sit on a flat saturated yellow background.
Builders paste the character as a large right-third panel over a cream
curved shape (ANIME-DESIGN-SYSTEM.md, Reference card layout), so the
yellow has to go. Chroma key on yellowness, min(R-B, G-B): the flat
background scores about 170-200, skin/cream/hair highlights stay under
about 70. The hug-logo asset needs one repair: the yellow P mascot she
holds scores like the background, so large enclosed yellow regions that
do not touch the border (the P body, not the small pockets behind her
hair) are restored to full alpha.

Outputs (cropped to the alpha bounding box):
  peka-anime-character-cutout.png
  peka-anime-character-hug-logo-cutout.png
"""
import os

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

BRAND = os.path.dirname(os.path.abspath(__file__))

# (source, output, min enclosed-yellow size to restore, as image fraction)
JOBS = [
    ("peka-anime-character.png", "peka-anime-character-cutout.png", None),
    ("peka-anime-character-hug-logo.png",
     "peka-anime-character-hug-logo-cutout.png", 0.004),
]


def cutout(src_path, restore_frac):
    im = Image.open(src_path).convert("RGB")
    a = np.asarray(im).astype(np.int32)
    score = np.minimum(a[:, :, 0] - a[:, :, 2], a[:, :, 1] - a[:, :, 2])
    alpha = np.clip((150 - score) * 255 // 80, 0, 255).astype(np.uint8)
    if restore_frac:
        yellow = score > 110
        lab, n = ndimage.label(yellow)
        border = set(np.unique(np.concatenate(
            [lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]])).tolist())
        sizes = ndimage.sum(yellow, lab, range(1, n + 1))
        floor = restore_frac * im.width * im.height
        for i, size in enumerate(sizes, start=1):
            if i not in border and size > floor:
                alpha[lab == i] = 255
    # Erode one pixel so no yellow fringe survives on the cream shape.
    alpha_im = (Image.fromarray(alpha)
                .filter(ImageFilter.MinFilter(3))
                .filter(ImageFilter.GaussianBlur(1.0)))
    out = im.convert("RGBA")
    out.putalpha(alpha_im)
    return out.crop(out.getbbox())


def main():
    for src, dst, restore_frac in JOBS:
        out = cutout(os.path.join(BRAND, src), restore_frac)
        path = os.path.join(BRAND, dst)
        out.save(path)
        print(dst, out.size, "->", path)


if __name__ == "__main__":
    main()
