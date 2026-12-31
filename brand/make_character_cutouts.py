#!/usr/bin/env python3
"""Build transparent character cutouts for the 2027 reference-card layout.

Locked 31 December 2026: the main character everywhere is the tall
adult full-body asset (long cream skirt, hugging the P mascot, head
to shoes), already transparent with a clean cut, no blur:

  peka-anime-character-fullbody-adult-tall.png

Builders should load that asset directly and crop to its alpha bbox.
The two legacy cutout filenames below are regenerated from the same
tall asset so any older builder copy that still loads them also gets
the final character instead of the retired square panel/hug art.

Outputs (cropped to the alpha bounding box):
  peka-anime-character-cutout.png
  peka-anime-character-hug-logo-cutout.png
"""
import os

from PIL import Image

BRAND = os.path.dirname(os.path.abspath(__file__))
SOURCE = "peka-anime-character-fullbody-adult-tall.png"
OUTPUTS = [
    "peka-anime-character-cutout.png",
    "peka-anime-character-hug-logo-cutout.png",
]


def main():
    src = Image.open(os.path.join(BRAND, SOURCE)).convert("RGBA")
    out = src.crop(src.getchannel("A").getbbox())
    for dst in OUTPUTS:
        path = os.path.join(BRAND, dst)
        out.save(path)
        print(dst, out.size, "->", path)


if __name__ == "__main__":
    main()
