#!/usr/bin/env python3
"""Single spill-repo card (reference-card layout, see spill.py), JSON spec.
Header band carries the large character panel on the right with the
title narrowed to the left; the repo table runs full width below it.

Usage:
    python3 spill_repo_card.py <spec.json>
    python3 spill_repo_card.py            # built-in Claude spec (2026-10-20)

Spec: {"agent": "CLAUDE", "next": "Hermes", "sub": "...",
       "rows": [{"name": "owner/repo", "desc": "one line"}],
       "out": "/abs/path/card.png"}
Max 5 rows so the layout never overflows the 2048x2048 canvas.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spill import (CARD, DESC, GRY, HAIR, INK, ORANGE, TEXT_LEFT,
                   TEXT_RIGHT, TEXT_W, X, base, f, fit_font, footer,
                   highlight, mono, wrap)

DEFAULT_SPEC = {
    "agent": "CLAUDE",
    "next": "Hermes",
    "sub": "Repo GitHub tempat ambil skill Claude siap pakai, semua sudah terverifikasi.",
    "rows": [
        {"name": "anthropics/skills",
         "desc": "Repo resmi Anthropic: skill dokumen Office + contoh skill standar."},
        {"name": "obra/superpowers",
         "desc": "Framework skill + metodologi ngoding buat Claude Code. 302rb star."},
        {"name": "alirezarezvani/claude-skills",
         "desc": "380+ skill dan plugin Claude Code dalam satu repo."},
        {"name": "kepano/obsidian-skills",
         "desc": "Skill biar agent jago ngurus catatan Obsidian."},
        {"name": "ComposioHQ/awesome-claude-skills",
         "desc": "Daftar kurasi buat berburu skill lainnya."},
    ],
    "out": os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "out", "2026-10-20", "spill-repo-claude.png"),
}


def render(spec):
    agent = spec["agent"].upper()
    rows = spec["rows"][:5]
    img, d = base(1, panel="header")
    d.text((X(TEXT_LEFT), X(170)), f"SPILL REPO // HARI INI: {agent}",
           font=mono(24), fill=GRY)
    title = f"REPO SKILL {agent}"
    # Title narrowed to the text column, clear of the character panel.
    tf = fit_font(d, title, 72, X(TEXT_W - 28))
    highlight(d, X(TEXT_LEFT), X(212), title, tf)
    sy = 318
    for ln in wrap(d, spec["sub"], f(28, False), X(TEXT_W)):
        d.text((X(TEXT_LEFT), X(sy)), ln, font=f(28, False), fill=DESC)
        sy += 39
    name_f, desc_f, idx_f = f(30), f(27, False), mono(24, bold=True)
    prepared = []
    y = 452
    for row in rows:
        desc_lines = wrap(d, row["desc"], desc_f, X(850))
        prepared.append((row, desc_lines, y))
        y += 6 + 36 + len(desc_lines) * 33 + 10
    if y > 951:
        raise SystemExit(f"layout overflow: table ends at {y} (>951); shorten descs")
    d.rounded_rectangle([X(54), X(444), X(1026), X(y + 8)],
                        radius=X(28), fill=CARD, outline=INK, width=X(4))
    for i, (row, desc_lines, ry) in enumerate(prepared):
        if i > 0:
            d.line([X(86), X(ry), X(994), X(ry)], fill=HAIR, width=X(2))
        top = ry + 8
        d.text((X(86), X(top + 4)), f"{i + 1:02d}", font=idx_f, fill=ORANGE)
        d.text((X(144), X(top)), row["name"], font=name_f, fill=INK)
        dy = top + 44
        for ln in desc_lines:
            d.text((X(144), X(dy)), ln, font=desc_f, fill=DESC)
            dy += 33
    d.rounded_rectangle([X(70), X(962), X(1010), X(1014)],
                        radius=X(26), fill=CARD, outline=INK, width=X(4))
    tf2 = f(25)
    t = f"Save dulu, install belakangan. Besok giliran {spec['next']}."
    while d.textlength(t, font=tf2) > X(880):
        tf2 = f(22)
        break
    tw = d.textlength(t, font=tf2)
    asc, des = tf2.getmetrics()
    d.text((X(540) - tw / 2, X(988) - (asc + des) / 2), t, font=tf2, fill=INK)
    footer(d, 1, 1, right=1010)
    os.makedirs(os.path.dirname(spec["out"]), exist_ok=True)
    img.save(spec["out"])
    print("saved", spec["out"], "| table ends at", y)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh:
            spec = json.load(fh)
    else:
        spec = DEFAULT_SPEC
    render(spec)


if __name__ == "__main__":
    main()
