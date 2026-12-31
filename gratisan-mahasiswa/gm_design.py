#!/usr/bin/env python3
"""Gratisan Mahasiswa edition design wrapper.

Reuses the bansos poster system (bansos/bansos_design.py) in the
reference card layout (locked 31 Dec 2026, see
../ANIME-DESIGN-SYSTEM.md "Reference card layout"): bright yellow
#FFD030 canvas, large anime character panel on the right third
over a cream curved shape, text narrowed to the left two thirds,
giant orange keyword, small real Peka logo bottom left, no small
circular character sticker. The character panel runs full bleed
to the bottom edge via bansos_design (locked 31 Dec 2026). Pillar kicker "GRATISAN MAHASISWA"
(the locked "INFO BANSOS" kicker stays exclusive to real bansos
editions) and pillar-specific closing copy. Slide 2 is the dense
stock bansos slide2 (SYARAT & CARA KLAIM, no large panel).

Usage: python3 gm_design.py <spec.json>
Spec: {"program": "...", "category": "...", "stamp": "...",
       "fields": {"nilai": "...", "deadline": "...", "untuk": "...",
                  "sumber": "..."},
       "syarat": [...], "steps": [...],
       "band": "...", "out_dir": "/abs/path"}
Output: gm-01.png .. gm-03.png in spec["out_dir"].
"""
import json
import os
import sys

sys.path.insert(0, "/home/hatch/workspace/peka-content/bansos")
import bansos_design as bd

S = bd.S


def slide1_gratisan(spec):
    """Poster cover with the GRATISAN MAHASISWA kicker + subtitle."""
    return bd.slide1_poster(
        spec, "GRATISAN MAHASISWA",
        spec.get("subtitle",
                 "gratis beneran, bukan trial yang ujungnya bayar"),
        "GRATISAN")


def slide3_gratisan(spec):
    """Closing poster with honest pillar copy (no fake urgency)."""
    ctas = spec.get("ctas", ["Tag teman yang lagi belajar ngoding",
            "Save postingan ini, jatahnya reset tiap bulan",
            "Follow @peka.ai.id, gratisan mahasiswa tiap Kamis",
            "Gabung ke komunitas kami: s.peka.ai.id/gabung"])
    return bd.slide3_poster(spec, ["AI GRATIS", "BUAT KAMU"], ctas)


def build(spec):
    return [slide1_gratisan(spec), bd.slide2(spec), slide3_gratisan(spec)]


def main():
    spec = json.load(open(sys.argv[1]))
    out = spec["out_dir"]
    os.makedirs(out, exist_ok=True)
    for i, img in enumerate(build(spec), start=1):
        img.save(f"{out}/gm-{i:02d}.png")
    print("OK", out)


if __name__ == "__main__":
    main()
