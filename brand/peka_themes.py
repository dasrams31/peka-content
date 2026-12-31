#!/usr/bin/env python3
"""Five rotating Peka anime outfit themes (user order 31 Dec 2026).

Every theme keeps the same tall adult full-body anime character and the
real Peka logo; outfit, background colour, and accent colour differ:

  anime-yellow    main theme, long cream skirt, yellow canvas, orange
  anime-cyberpunk techwear jacket and neon skirt, indigo canvas, cyan
  anime-kampus    varsity jacket and campus tote, sky canvas, coral
  anime-sakura    modern pink kimono, pointing pose, sakura canvas,
                  character panel on the LEFT, text right
  anime-astronaut white-teal astronaut jacket, floating thumbs-up
                  pose, deep teal canvas, mascot floating at shoulder

All five themes apply to every Peka content type (carousel, reel,
story, katalog, komik, blog cover), one edition one theme across all
destinations. Character assets are halo-cleaned (no yellow fringe
around the hair) by clean_character_halo.py.

Rotation: builders call pick_theme() when a spec does not pin a theme.
It advances a counter in theme-rotation.json so consecutive editions
rotate 1 -> 2 -> 3 -> 4 -> 5 -> 1. A spec may pin "theme_name" to re-render the
same edition in the same theme. PEKA_THEME env var overrides for tests.
"""
import json
import os
import time

BRAND = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BRAND, "theme-rotation.json")

THEMES = {
    "anime-yellow": {
        "label": "Utama Krem",
        "character": "peka-anime-character-fullbody-adult-tall.png", "side": "right",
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
        "character": "peka-anime-character-cyberpunk.png", "side": "right",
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
        "character": "peka-anime-character-kampus.png", "side": "right",
        "bg": "#8FE3FF", "bg2": "#5ECBF5", "card": "#FFFFFF",
        "border": "#123B5C", "accent": "#FF6B35", "accent2": "#0E7490",
        "text": "#123B5C", "dim": "#33617F", "mono": "#EA580C",
        "bar_track": "#D9F4FF", "bar_other": "#123B5C",
        "chip_bg": "#123B5C", "chip_text": "#FFFFFF",
        "panel": "#FFF7E8", "halftone": "#5ECBF5", "dot": "#FFB59E",
        "paper": "#FFF7E8",
    },
    "anime-sakura": {
        "label": "Sakura Kimono",
        "character": "peka-anime-character-sakura.png", "side": "left",
        "bg": "#FFD9E8", "bg2": "#FFC2D9", "card": "#FFFFFF",
        "border": "#7A1E44", "accent": "#E8437A", "accent2": "#7A1E44",
        "text": "#4A1030", "dim": "#8A4A66", "mono": "#C2185B",
        "bar_track": "#FFE9F2", "bar_other": "#7A1E44",
        "chip_bg": "#7A1E44", "chip_text": "#FFFFFF",
        "panel": "#FFF3F8", "halftone": "#F7A8C4", "dot": "#F48FB1",
        "paper": "#FFF3F8",
    },
    "anime-astronaut": {
        "label": "Astronaut Teal",
        "character": "peka-anime-character-astronaut.png", "side": "right",
        "bg": "#073B4C", "bg2": "#0A4A5E", "card": "#0E4D64",
        "border": "#2EC4B6", "accent": "#FFD60A", "accent2": "#2EC4B6",
        "text": "#FFFFFF", "dim": "#A8DADC", "mono": "#2EC4B6",
        "bar_track": "#0E4D64", "bar_other": "#A8DADC",
        "chip_bg": "#FFD60A", "chip_text": "#073B4C",
        "panel": "#0E4D64", "halftone": "#0E5A70", "dot": "#2EC4B6",
        "paper": "#0E4D64",
    },
}
ORDER = ["anime-yellow", "anime-cyberpunk", "anime-kampus",
         "anime-sakura", "anime-astronaut"]
ALIASES = {"dark-grid": "anime-yellow", "navy-tech": "anime-cyberpunk",
           "peka-yellow": "anime-yellow", "anime": "anime-yellow"}


def normalize(name):
    if not name:
        return None
    name = ALIASES.get(name, name)
    return name if name in THEMES else None


def pick_theme(pinned=None, advance=True):
    """Pinned theme wins; otherwise rotate to the next theme.

    One edition, one theme (31 Dec 2026): the first unpinned pick of
    an edition advances the rotation and stamps the time; further
    unpinned picks within 45 minutes (carousel + reel + story +
    katalog + blog cover of the same edition) reuse that theme
    instead of advancing again."""
    env = normalize(os.environ.get("PEKA_THEME"))
    if env:
        return env
    pinned = normalize(pinned)
    if pinned:
        return pinned
    state = {}
    try:
        with open(STATE, encoding="utf-8") as fh:
            state = json.load(fh)
    except (OSError, ValueError, AttributeError):
        state = {}
    last = normalize(state.get("last"))
    if last and time.time() - float(state.get("last_at", 0)) < 2700:
        return last
    try:
        idx = int(state.get("next", 0)) % len(ORDER)
    except (ValueError, AttributeError):
        idx = 0
    if advance:
        try:
            with open(STATE, "w", encoding="utf-8") as fh:
                json.dump({"next": (idx + 1) % len(ORDER),
                           "last": ORDER[idx],
                           "last_at": time.time()}, fh, indent=2)
        except OSError:
            pass
    return ORDER[idx]

if __name__ == "__main__":
    import sys
    print(pick_theme(sys.argv[1] if len(sys.argv) > 1 else None))


def character_name(pinned=None):
    """Character asset filename for the edition theme (5-theme
    rotation, one edition one theme). Builders for story, katalog,
    komik, blog cover, and every other content type call this so
    they follow the same theme as the edition reel/carousel."""
    return THEMES[pick_theme(pinned)]["character"]


def theme(pinned=None):
    """Full theme dict for the edition theme."""
    name = pick_theme(pinned)
    return dict(THEMES[name], name=name)
