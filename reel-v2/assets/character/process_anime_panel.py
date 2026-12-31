#!/usr/bin/env python3
"""Derive the transparent anime character panel asset for reel-v2.

Source: brand/peka-anime-character-fullbody-adult-tall.png, the tall
adult full-body main character locked 31 Dec 2026 (long cream skirt,
hugging the P mascot, head to shoes, already transparent). Output:
../peka-anime-character-fullbody-adult-tall.png (RGBA, cropped to the
alpha bbox with 8px padding), loaded by scene.html on hook and close
scenes of the anime-yellow theme.

Run after replacing the brand character:
    python3 process_anime_panel.py
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "..", "brand",
                   "peka-anime-character-fullbody-adult-tall.png")
OUT = os.path.join(HERE, "..",
                   "peka-anime-character-fullbody-adult-tall.png")


def main():
    src = Image.open(SRC).convert("RGBA")
    bbox = src.getchannel("A").getbbox()
    pad = 8
    box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
           min(src.width, bbox[2] + pad), min(src.height, bbox[3] + pad))
    out = src.crop(box)
    out.save(OUT)
    print(f"saved {OUT} {out.size}")


if __name__ == "__main__":
    main()
