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
# Zigzag order (locked 31 Dec 2026, user: grid jangan kuning semua).
# Yellow appears once per 8 editions and never repeats back to back,
# including across the wrap: ... kampus, cyberpunk, yellow, cyberpunk.
ORDER = ["anime-yellow", "anime-cyberpunk", "anime-kampus",
         "anime-sakura", "anime-astronaut", "anime-sakura",
         "anime-kampus", "anime-cyberpunk"]
# Legacy names no longer pin yellow: they mean "no theme chosen" and
# rotate zigzag like an unpinned edition.
ALIASES = {}


def normalize(name):
    if not name:
        return None
    name = ALIASES.get(name, name)
    return name if name in THEMES else None


def pick_theme(pinned=None, advance=True, edition_key=None):
    """Zigzag theme rotation, one edition one theme (31 Dec 2026).

    Audit of the all-yellow grid: the old 45-minute reuse window made
    different pillars share one theme, legacy aliases pinned yellow,
    and unlocked state writes raced between workers. Now:
    - edition_key (arg or PEKA_EDITION_KEY env) identifies an
      edition: first pick advances the zigzag under a file lock and
      records edition_key -> theme; every builder/destination of
      that edition reuses it, the next edition (any pillar, any
      worker) advances. Never the same theme back to back.
    - pinned real theme name wins (rerender of a pinned spec).
    - legacy alias names rotate instead of pinning yellow.
    - no edition_key: 10-minute reuse window for legacy builders.
    """
    env = normalize(os.environ.get("PEKA_THEME"))
    if env:
        return env
    pinned = normalize(pinned)
    if pinned:
        return pinned
    edition_key = edition_key or os.environ.get("PEKA_EDITION_KEY")
    import fcntl
    lock_path = STATE + ".lock"
    try:
        lock_fh = open(lock_path, "w")
        fcntl.flock(lock_fh, fcntl.LOCK_EX)
    except OSError:
        lock_fh = None
    try:
        state = {}
        try:
            with open(STATE, encoding="utf-8") as fh:
                state = json.load(fh)
        except (OSError, ValueError, AttributeError):
            state = {}
        editions = state.get("editions") or {}
        if edition_key and normalize(editions.get(edition_key)):
            return editions[edition_key]
        last = normalize(state.get("last"))
        if not edition_key and last and \
                time.time() - float(state.get("last_at", 0)) < 600:
            return last
        try:
            idx = int(state.get("next", 0)) % len(ORDER)
        except (ValueError, AttributeError):
            idx = 0
        if ORDER[idx] == last:  # never repeat, even after state edits
            idx = (idx + 1) % len(ORDER)
        name = ORDER[idx]
        if advance:
            if edition_key:
                editions[edition_key] = name
                editions = dict(list(editions.items())[-50:])
            try:
                with open(STATE, "w", encoding="utf-8") as fh:
                    json.dump({"next": (idx + 1) % len(ORDER),
                               "last": name, "last_at": time.time(),
                               "editions": editions}, fh, indent=2)
            except OSError:
                pass
        return name
    finally:
        if lock_fh:
            fcntl.flock(lock_fh, fcntl.LOCK_UN)
            lock_fh.close()


if __name__ == "__main__":
    import sys
    print(pick_theme(sys.argv[1] if len(sys.argv) > 1 else None))


def character_name(pinned=None, edition_key=None):
    """Character asset filename for the edition theme (5-theme
    rotation, one edition one theme). Builders for story, katalog,
    komik, blog cover, and every other content type call this so
    they follow the same theme as the edition reel/carousel."""
    return THEMES[pick_theme(pinned, edition_key=edition_key)]["character"]


def theme(pinned=None, edition_key=None):
    """Full theme dict for the edition theme."""
    name = pick_theme(pinned, edition_key=edition_key)
    return dict(THEMES[name], name=name)

# Theme signature layouts (locked 31 Dec 2026, user: posisi antar
# konten sama, harus beda, unik antar tema). Each theme has its own
# layout signature readable at thumbnail size; theme x content-type
# must never look like the same template recolored.
THEME_SIGNATURES = {
    "anime-yellow": {"position": "right-panel", "panel_shape": "arch",
        "bg_pattern": "halftone", "decor": "sparkles",
        "text_align": "left", "kicker_style": "pill",
        "hook_style": "condensed-stack", "border_style": "thick-ink",
        "alt_position": "bottom-corner-right"},
    "anime-cyberpunk": {"position": "diagonal-panel",
        "panel_shape": "diagonal", "bg_pattern": "grid",
        "decor": "speedlines", "text_align": "right",
        "kicker_style": "tag", "hook_style": "outline-shadow",
        "border_style": "corner-marks", "alt_position": "peek-right"},
    "anime-kampus": {"position": "bottom-corner-right",
        "panel_shape": "ticket", "bg_pattern": "dots",
        "decor": "arrows", "text_align": "center",
        "kicker_style": "ribbon", "hook_style": "highlight-band",
        "border_style": "dashed", "alt_position": "bottom-center"},
    "anime-sakura": {"position": "left-panel", "panel_shape": "blob",
        "bg_pattern": "sparkles", "decor": "rings",
        "text_align": "right", "kicker_style": "underline",
        "hook_style": "split-lines", "border_style": "double",
        "alt_position": "peek-left"},
    "anime-astronaut": {"position": "float-near-number",
        "panel_shape": "circle-ring", "bg_pattern": "plain",
        "decor": "stars", "text_align": "center",
        "kicker_style": "burst", "hook_style": "big-number-first",
        "border_style": "none", "alt_position": "bottom-corner-left"},
}
