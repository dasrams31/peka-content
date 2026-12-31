#!/usr/bin/env python3
"""Three rotating Peka anime outfit themes (user order 31 Dec 2026).

Every theme keeps the same tall adult full-body anime character and the
real Peka logo; outfit, background colour, and accent colour differ:

  anime-yellow    main theme, long cream skirt, yellow canvas, orange
  anime-cyberpunk techwear jacket and neon skirt, indigo canvas, cyan
  anime-kampus    varsity jacket and campus tote, sky canvas, coral

Rotation: builders call pick_theme() when a spec does not pin a theme.
It advances a counter in theme-rotation.json so consecutive editions
rotate 1 -> 2 -> 3 -> 1. A spec may pin "theme_name" to re-render the
same edition in the same theme. PEKA_THEME env var overrides for tests.
"""
import json
import os

BRAND = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BRAND, "theme-rotation.json")

THEMES = {
    "anime-yellow": {
        "label": "Utama Krem",
        "character": "peka-anime-character-fullbody-adult-tall.png",
        "bg": "#FFD030", "bg2": "#FFC400", "card": "#FFFFFF",
        "border": "#111111", "accent": "#E85D00", "accent2": "#111111",
        "text": "#111111", "dim": "#5A4300", "mono": "#C2410C",
        "bar_track": "#FFF3C4", "bar_other": "#111111",
        "chip_bg": "#111111", "chip_text": "#FFD030",
        "panel": "#FFF6E3", "halftone": "#F2B705", "dot": "#F6C453",
        "paper": "#FFF6DC",
    },
    "anime-cyberpunk": {
        "label": "Cyberpunk Neon",
        "character": "peka-anime-character-cyberpunk.png",
        "bg": "#171233", "bg2": "#241A52", "card": "#241C4E",
        "border": "#22D3EE", "accent": "#22D3EE", "accent2": "#F472B6",
        "text": "#FFFFFF", "dim": "#C4B5FD", "mono": "#F472B6",
        "bar_track": "#2E2570", "bar_other": "#A5B4FC",
        "chip_bg": "#22D3EE", "chip_text": "#171233",
        "panel": "#2A1F5C", "halftone": "#3B2E7A", "dot": "#F472B6",
        "paper": "#2A1F5C",
    },
    "anime-kampus": {
        "label": "Kampus Varsity",
        "character": "peka-anime-character-kampus.png",
        "bg": "#8FE3FF", "bg2": "#5ECBF5", "card": "#FFFFFF",
        "border": "#123B5C", "accent": "#FF6B35", "accent2": "#0E7490",
        "text": "#123B5C", "dim": "#33617F", "mono": "#EA580C",
        "bar_track": "#D9F4FF", "bar_other": "#123B5C",
        "chip_bg": "#123B5C", "chip_text": "#FFFFFF",
        "panel": "#FFF7E8", "halftone": "#5ECBF5", "dot": "#FFB59E",
        "paper": "#FFF7E8",
    },
}
ORDER = ["anime-yellow", "anime-cyberpunk", "anime-kampus"]
ALIASES = {"dark-grid": "anime-yellow", "navy-tech": "anime-cyberpunk",
           "peka-yellow": "anime-yellow", "anime": "anime-yellow"}


def normalize(name):
    if not name:
        return None
    name = ALIASES.get(name, name)
    return name if name in THEMES else None


def pick_theme(pinned=None, advance=True):
    """Pinned theme wins; otherwise rotate to the next theme."""
    env = normalize(os.environ.get("PEKA_THEME"))
    if env:
        return env
    pinned = normalize(pinned)
    if pinned:
        return pinned
    idx = 0
    try:
        with open(STATE, encoding="utf-8") as fh:
            idx = int(json.load(fh).get("next", 0)) % len(ORDER)
    except (OSError, ValueError, AttributeError):
        idx = 0
    if advance:
        try:
            with open(STATE, "w", encoding="utf-8") as fh:
                json.dump({"next": (idx + 1) % len(ORDER),
                           "last": ORDER[idx]}, fh, indent=2)
        except OSError:
            pass
    return ORDER[idx]


if __name__ == "__main__":
    import sys
    print(pick_theme(sys.argv[1] if len(sys.argv) > 1 else None))
