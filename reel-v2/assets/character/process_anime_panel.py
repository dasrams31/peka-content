#!/usr/bin/env python3
"""Derive the transparent anime character panel asset for reel-v2.

Source: brand/peka-anime-character.png (flat saturated-yellow
background, reference-card layout 31 Dec 2026). The background keys
out on min(R-B, G-B): the yellow sits above 160 while skin, cream
cardigan, white shirt, and brown hair sit far below, so a soft ramp
gives a clean anti-aliased edge. The bottom edge fades so the torso
dissolves into the cream panel shape instead of ending in a straight
crop line. Output: ../peka-anime-character-panel.png (RGBA), loaded
by scene.html on hook and close scenes of the anime-yellow theme.

Run after replacing the brand character:
    python3 process_anime_panel.py
"""
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "..", "brand", "peka-anime-character.png")
OUT = os.path.join(HERE, "..", "peka-anime-character-panel.png")


def main():
    src = Image.open(SRC).convert("RGB")
    a = np.asarray(src).astype(np.int16)
    yellowness = np.minimum(a[:, :, 0] - a[:, :, 2],
                            a[:, :, 1] - a[:, :, 2])
    alpha = np.clip((165 - yellowness.astype(np.int32)) * 255 // 55, 0, 255)
    alpha = alpha.astype(np.float32)
    fade = int(src.height * 0.16)
    alpha[-fade:, :] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)[:, None]
    out = np.dstack([np.asarray(src), alpha.astype(np.uint8)])
    Image.fromarray(out, "RGBA").save(OUT)
    print(f"saved {OUT} {src.size}")


if __name__ == "__main__":
    main()
