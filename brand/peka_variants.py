#!/usr/bin/env python3
"""Anti-monoton variation system for ALL Peka content (user lock
31 Dec 2026 21:54 WIB, reinforced same night: every Peka content
without exception - every pillar, carousel, reel, story, katalog,
komik, blog cover, spotlight, TikTok package, and every active or
inactive builder that can still be used).

One edition keeps ONE combination across every destination; the next
edition gets a different combination. A combination is:

  position     where the character stands (right/left panel, bottom
               center, bottom corner, floating near the number,
               peeking from an edge/card, diagonal panel)
  expression   smile, surprised, thinking, excited, proud, focused,
               confused, wink (real assets where they exist, safe
               fallback to the theme character otherwise - never a
               fake claim)
  gaze         toward hook, toward viewer, up at the number, side
  panel_shape  arch, blob, diagonal, burst, ticket, circle-ring,
               shelf, none-float
  scale        panel width factor (compact / standard / hero)
  kicker_pos   top-left, top-center, above-number, rotated-edge
  number_pos   left, center, right-of-kicker, bottom-band
  card_style   flat, sticker, terminal, notebook, ticket, shelf,
               chat, grid, calendar, price-tag, stairs, split
  footer_pos   bottom-left, bottom-center, bottom-right (clear of
               the character, join footer stays readable)

pick_variant(content_type, edition_key, pinned) is deterministic per
edition_key (same edition re-renders identically) and rotates across
editions/days: a state file remembers the last combination per
content type and globally, and the picker never repeats the previous
combination for that type nor the immediately previous global one.
Specs pin the returned dict as "variant" so re-renders never drift.

CONTENT_TEMPLATES gives every content type a locked signature look
so SPILL never looks like Bansos never looks like Prompt, on top of
the rotating combination and the 5 outfit themes.
"""
import hashlib
import json
import os
import time

BRAND = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BRAND, "variant-rotation.json")
EXPRESSIONS_DIR = os.path.join(BRAND, "expressions")

POSITIONS = ["right-panel", "left-panel", "bottom-center",
             "bottom-corner-right", "bottom-corner-left",
             "float-near-number", "peek-right", "peek-left",
             "diagonal-panel"]
EXPRESSIONS = ["smile", "surprised", "thinking", "excited", "proud",
               "focused", "confused", "wink"]
GAZES = ["hook", "viewer", "number", "side"]
PANEL_SHAPES = ["arch", "blob", "diagonal", "burst", "ticket",
                "circle-ring", "shelf", "none-float"]
SCALES = ["compact", "standard", "hero"]
KICKER_POS = ["top-left", "top-center", "above-number", "rotated-edge"]
NUMBER_POS = ["left", "center", "right-of-kicker", "bottom-band"]
FOOTER_POS = ["bottom-left", "bottom-center", "bottom-right"]
# Text + decor variation (user addition 31 Dec 2026: text and every
# other design element also varies, locked for all content).
TEXT_ALIGNS = ["left", "center", "right", "staggered"]
HOOK_STYLES = ["condensed-stack", "big-number-first", "highlight-band",
               "outline-shadow", "sticker-pop", "split-lines"]
TYPE_SCALES = ["standard", "hero-number", "compact-dense", "poster"]
KICKER_STYLES = ["pill", "ribbon", "stamp", "tag", "underline", "burst"]
NUMBER_STYLES = ["accent-solid", "outline", "highlight-marker",
                 "circle-badge", "shadow-pop"]
HIGHLIGHTS = ["stabilo", "underline-brush", "box", "none"]
OUTLINE_SHADOWS = ["hard-shadow", "soft-shadow", "outline", "flat"]
BUBBLE_STYLES = ["speech", "sticker", "burst", "tag", "none"]
BORDER_STYLES = ["thick-ink", "double", "dashed", "corner-marks", "none"]
BG_PATTERNS = ["halftone", "speedlines", "sparkles", "grid",
               "diagonal-stripes", "dots", "plain"]
DECORS = ["sparkles", "speedlines", "stars", "hearts-none", "arrows",
          "confetti", "rings"]

# BANNED expression assets (user lock 1 Jan 2027, second complaint:
# "karakter Peka ancur"): brand/expressions/anime-yellow-*.png have a
# deformed elongated banana-like mascot P and broken antenna. They
# must NEVER be used by any builder again. Folder renamed
# expressions-BANNED-do-not-use/. Only the five clean approved theme
# characters below may appear, mascot proportional as in the
# user-approved grid-zigzag. New pose art may only be activated
# after zoom-checking mascot, antenna, and hands.
EXPRESSION_ASSETS = {}
BANNED_EXPRESSION_DIR = "expressions-BANNED-do-not-use"
CLEAN_POSE_ASSETS = {
    "anime-yellow": "peka-anime-character-fullbody-adult-tall.png",
    "anime-cyberpunk": "peka-anime-character-cyberpunk.png",
    "anime-kampus": "peka-anime-character-kampus.png",
    "anime-sakura": "peka-anime-character-sakura.png",
    "anime-astronaut": "peka-anime-character-astronaut.png",
}
# Clean pose per expression role: sakura points up, astronaut
# thumbs-up/floating, kampus/yellow/cyberpunk hug the proportional
# mascot. Pose change comes from these approved assets only.
EXPRESSION_POSE_THEME = {
    "surprised": "anime-astronaut", "excited": "anime-sakura",
    "focused": "anime-sakura", "proud": "anime-astronaut",
    "wink": "anime-astronaut", "thinking": "anime-cyberpunk",
    "confused": "anime-kampus", "smile": "anime-yellow",
}

# Locked signature per content type. motif = deterministic drawn
# element, card_style default, character role, preferred pools.
CONTENT_TEMPLATES = {
    "spill":        {"signature": "terminal repo card", "motif": "terminal",
                     "card_style": "terminal", "role": "presenter pointing at repo card",
                     "expressions": ["excited", "proud", "surprised", "wink"]},
    "bansos":       {"signature": "ticket with stamp", "motif": "ticket-stamp",
                     "card_style": "ticket", "role": "holding the claim ticket",
                     "expressions": ["surprised", "excited", "smile", "wink"]},
    "prompt":       {"signature": "notebook paper", "motif": "notebook",
                     "card_style": "notebook", "role": "writing the prompt",
                     "expressions": ["thinking", "focused", "smile", "wink"]},
    "hm":           {"signature": "breaking news bar", "motif": "breaking-bar",
                     "card_style": "flat", "role": "news anchor",
                     "expressions": ["surprised", "focused", "excited", "proud"]},
    "bandingin":    {"signature": "versus split screen", "motif": "versus-split",
                     "card_style": "split", "role": "referee between two sides",
                     "expressions": ["thinking", "focused", "proud", "wink"]},
    "coba-dulu":    {"signature": "lab checklist", "motif": "checklist",
                     "card_style": "sticker", "role": "tester with checklist",
                     "expressions": ["focused", "thinking", "excited", "smile"]},
    "gratisan-ai":  {"signature": "price tag zero", "motif": "price-tag",
                     "card_style": "price-tag", "role": "showing the zero price tag",
                     "expressions": ["surprised", "excited", "wink", "smile"]},
    "gratisan-mahasiswa": {"signature": "campus notebook", "motif": "campus",
                     "card_style": "notebook", "role": "campus guide",
                     "expressions": ["smile", "excited", "wink", "proud"]},
    "komik":        {"signature": "comic dialog panels", "motif": "comic-burst",
                     "card_style": "sticker", "role": "reacting inside the panel",
                     "expressions": ["confused", "surprised", "excited", "smile"]},
    "katalog":      {"signature": "store shelf price rows", "motif": "shelf",
                     "card_style": "shelf", "role": "shopkeeper beside the shelf",
                     "expressions": ["smile", "wink", "proud", "excited"]},
    "tutorial":     {"signature": "step stairs", "motif": "stairs",
                     "card_style": "flat", "role": "climbing the steps",
                     "expressions": ["focused", "excited", "proud", "smile"]},
    "tutorial-mirror": {"signature": "step stairs mirror", "motif": "stairs",
                     "card_style": "flat", "role": "climbing the steps",
                     "expressions": ["focused", "thinking", "excited", "smile"]},
    "agent-tutorial": {"signature": "step stairs agent", "motif": "stairs",
                     "card_style": "terminal", "role": "agent operator",
                     "expressions": ["focused", "proud", "excited", "wink"]},
    "tanya-jawab":  {"signature": "chat bubbles", "motif": "chat-bubbles",
                     "card_style": "chat", "role": "answering the chat",
                     "expressions": ["thinking", "smile", "wink", "focused"]},
    "blueprint":    {"signature": "technical blueprint grid", "motif": "blueprint-grid",
                     "card_style": "grid", "role": "presenting the blueprint",
                     "expressions": ["focused", "proud", "thinking", "excited"]},
    "weekly-ai":    {"signature": "magazine calendar cover", "motif": "calendar",
                     "card_style": "calendar", "role": "magazine cover host",
                     "expressions": ["proud", "smile", "excited", "wink"]},
    "model-watch":  {"signature": "radar launch pad", "motif": "radar",
                     "card_style": "terminal", "role": "watching the radar",
                     "expressions": ["surprised", "focused", "excited", "thinking"]},
    "story":        {"signature": "poster sticker story", "motif": "starburst",
                     "card_style": "sticker", "role": "poster guide",
                     "expressions": ["excited", "wink", "smile", "surprised"]},
    "blog-cover":   {"signature": "magazine poster cover", "motif": "halftone-poster",
                     "card_style": "flat", "role": "cover host",
                     "expressions": ["proud", "excited", "smile", "wink"]},
    "spotlight":    {"signature": "store spotlight beam", "motif": "spotlight",
                     "card_style": "shelf", "role": "presenting under spotlight",
                     "expressions": ["proud", "excited", "wink", "smile"]},
    "tiktok":       {"signature": "same edition poster", "motif": "same-edition",
                     "card_style": "sticker", "role": "same as edition",
                     "expressions": ["excited", "surprised", "wink", "smile"]},
    "carousel":     {"signature": "poster carousel", "motif": "halftone-poster",
                     "card_style": "sticker", "role": "poster guide",
                     "expressions": ["smile", "excited", "wink", "surprised"]},
    "reel":         {"signature": "poster reel", "motif": "halftone-poster",
                     "card_style": "sticker", "role": "poster guide",
                     "expressions": ["excited", "smile", "surprised", "wink"]},
    "giveaway":     {"signature": "gift burst", "motif": "starburst",
                     "card_style": "sticker", "role": "presenting the gift",
                     "expressions": ["excited", "surprised", "wink", "smile"]},
    "jualan-prompt": {"signature": "notebook price tag", "motif": "price-tag",
                     "card_style": "notebook", "role": "selling the prompt pack",
                     "expressions": ["wink", "proud", "excited", "smile"]},
    "info-card":    {"signature": "info poster card", "motif": "halftone-poster",
                     "card_style": "flat", "role": "info guide",
                     "expressions": ["smile", "focused", "wink", "proud"]},
    "community-story": {"signature": "community poster", "motif": "chat-bubbles",
                     "card_style": "chat", "role": "welcoming the community",
                     "expressions": ["smile", "excited", "wink", "proud"]},
    "special":      {"signature": "special poster", "motif": "starburst",
                     "card_style": "sticker", "role": "special edition host",
                     "expressions": ["excited", "proud", "smile", "wink"]},
}
ALIASES = {"spill-repo": "spill", "ai-pekan-ini": "weekly-ai",
           "gratisan": "gratisan-ai", "katalog-telegram": "katalog",
           "share-story": "story", "komik-peka": "komik",
           "prompt-harian": "prompt", "hallmark": "hm",
           "naskah": "prompt", "log-peka": "info-card"}


def normalize_type(content_type):
    key = (content_type or "carousel").strip().lower().replace("_", "-")
    key = ALIASES.get(key, key)
    return key if key in CONTENT_TEMPLATES else "carousel"


def _seed_int(*parts):
    digest = hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()
    return int(digest[:12], 16)


def _combo(content_type, seed):
    tpl = CONTENT_TEMPLATES[content_type]
    pool = tpl["expressions"]
    return {
        "content_type": content_type,
        "signature": tpl["signature"],
        "motif": tpl["motif"],
        "role": tpl["role"],
        "position": POSITIONS[seed % len(POSITIONS)],
        "expression": pool[(seed // 9) % len(pool)],
        "gaze": GAZES[(seed // 36) % len(GAZES)],
        "panel_shape": PANEL_SHAPES[(seed // 144) % len(PANEL_SHAPES)],
        "scale": SCALES[(seed // 1152) % len(SCALES)],
        "kicker_pos": KICKER_POS[(seed // 3456) % len(KICKER_POS)],
        "number_pos": NUMBER_POS[(seed // 13824) % len(NUMBER_POS)],
        "card_style": tpl["card_style"],
        "footer_pos": FOOTER_POS[(seed // 55296) % len(FOOTER_POS)],
        "flip": bool((seed // 165888) % 2),
        "text_align": TEXT_ALIGNS[(seed // 331776) % len(TEXT_ALIGNS)],
        "hook_style": HOOK_STYLES[(seed // 1327104) % len(HOOK_STYLES)],
        "type_scale": TYPE_SCALES[(seed // 7962624) % len(TYPE_SCALES)],
        "kicker_style": KICKER_STYLES[(seed // 31850496) % len(KICKER_STYLES)],
        "number_style": NUMBER_STYLES[(seed // 191102976) % len(NUMBER_STYLES)],
        "highlight": HIGHLIGHTS[(seed // 955514880) % len(HIGHLIGHTS)],
        "outline_shadow": OUTLINE_SHADOWS[(seed // 3822059520) % len(OUTLINE_SHADOWS)],
        "bubble_style": BUBBLE_STYLES[(seed // 15288238080) % len(BUBBLE_STYLES)],
        "border_style": BORDER_STYLES[(seed // 76441190400) % len(BORDER_STYLES)],
        "bg_pattern": BG_PATTERNS[(seed // 382205952000) % len(BG_PATTERNS)],
        "decor": DECORS[(seed // 2675441664000) % len(DECORS)],
    }


def combo_id(variant):
    return "|".join(str(variant.get(k)) for k in
                    ("position", "expression", "panel_shape", "scale",
                     "kicker_pos", "number_pos", "footer_pos",
                     "text_align", "hook_style", "bg_pattern"))


def _load_state():
    try:
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError, AttributeError):
        return {}


def _save_state(state):
    try:
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=2)
    except OSError:
        pass


def pick_variant(content_type="carousel", edition_key=None, pinned=None,
                 advance=True):
    """Deterministic per edition, rotating across editions.

    pinned: a dict from a previous pick (spec "variant") or a
    position name; pinned always wins so re-renders never drift.
    edition_key: stable edition identifier (slug/date+series); the
    same key always yields the same combination. Without a key the
    current date plus a per-type counter rotates daily/per edition.
    The previous combination for this content type and the previous
    global combination are never repeated back to back.
    """
    content_type = normalize_type(content_type)
    env = os.environ.get("PEKA_VARIANT")
    if env and not pinned:
        pinned = env
    if isinstance(pinned, dict) and pinned.get("position"):
        out = dict(pinned)
        out.setdefault("content_type", content_type)
        tpl = CONTENT_TEMPLATES[normalize_type(out["content_type"])]
        for key in ("signature", "motif", "role", "card_style"):
            out.setdefault(key, tpl[key])
        return out
    state = _load_state()
    if edition_key:
        seed = _seed_int(content_type, edition_key)
    else:
        counter = int(state.get("counter", {}).get(content_type, 0))
        seed = _seed_int(content_type, time.strftime("%Y-%m-%d"), counter)
    variant = _combo(content_type, seed)
    if isinstance(pinned, str) and pinned in POSITIONS:
        variant["position"] = pinned
    last_type = state.get("last_by_type", {}).get(content_type)
    last_global = state.get("last_global")
    tries = 0
    # edition_key picks are purely deterministic (same edition
    # re-renders identically); unkeyed picks rotate and never
    # repeat the previous combination back to back.
    while not edition_key and combo_id(variant) in (last_type, last_global) and tries < 64:
        seed += 1
        variant = _combo(content_type, seed)
        if isinstance(pinned, str) and pinned in POSITIONS:
            variant["position"] = pinned
        tries += 1
    variant["edition_key"] = edition_key
    if advance and not edition_key:
        counters = state.get("counter", {})
        counters[content_type] = int(counters.get(content_type, 0)) + 1
        state["counter"] = counters
    if advance:
        state.setdefault("last_by_type", {})[content_type] = combo_id(variant)
        state["last_global"] = combo_id(variant)
        state["last_at"] = time.time()
        _save_state(state)
    return variant


def expression_asset(theme_name, expression, theme_character):
    """Theme character only. Banned expression art is never
    returned; per-slide/scene pose change comes from
    living_variant pose_theme / clean_pose_asset()."""
    return theme_character, False


def clean_pose_asset(expression):
    """Approved clean pose asset for an expression role."""
    pose_theme = EXPRESSION_POSE_THEME.get(expression, "anime-yellow")
    return CLEAN_POSE_ASSETS[pose_theme], True


def character_for(theme, variant):
    """(absolute path, is_expression_asset) for theme dict + variant."""
    if variant.get("pose_theme") in CLEAN_POSE_ASSETS:
        rel = CLEAN_POSE_ASSETS[variant["pose_theme"]]
        return os.path.join(BRAND, rel), True
    rel, is_expr = expression_asset(theme.get("name", "anime-yellow"),
                                    variant.get("expression", "smile"),
                                    theme["character"])
    return os.path.join(BRAND, rel), is_expr


# --- deterministic PIL helpers shared by builders -------------------

def _hex(color):
    color = color.lstrip("#")
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))


def draw_motif(draw, variant, theme, box, scale=1.0):
    """Draw the content-type signature motif inside box (x0,y0,x1,y1)
    with PIL ImageDraw. Deterministic, no text, anti-clash: callers
    place box in a decor zone clear of hook/prices/shortlink."""
    from PIL import ImageDraw  # noqa: F401  (type hint only)
    motif = variant.get("motif", "halftone-poster")
    x0, y0, x1, y1 = [int(v) for v in box]
    w, h = x1 - x0, y1 - y0
    accent = _hex(theme["accent"]); ink = _hex(theme["border"])
    card = _hex(theme["card"]); panel = _hex(theme["panel"])
    lw = max(3, int(6 * scale))
    if motif == "terminal":
        draw.rounded_rectangle(box, radius=int(28 * scale), fill=ink,
                               outline=accent, width=lw)
        for i, c in enumerate((accent, _hex(theme["accent2"]), panel)):
            cx = x0 + int((46 + i * 52) * scale)
            draw.ellipse([cx, y0 + int(28 * scale), cx + int(30 * scale),
                          y0 + int(58 * scale)], fill=c)
        for i in range(4):
            yy = y0 + int((110 + i * 52) * scale)
            draw.line([x0 + int(44 * scale), yy,
                       x0 + int((44 + (w / scale) * (0.72 - i * 0.13)) * scale), yy],
                      fill=accent if i == 0 else panel, width=lw)
    elif motif in ("ticket-stamp", "price-tag"):
        draw.rounded_rectangle(box, radius=int(30 * scale), fill=card,
                               outline=ink, width=lw)
        for yy in range(y0 + int(30 * scale), y1 - int(20 * scale),
                        int(44 * scale)):
            draw.ellipse([x1 - int(190 * scale), yy,
                          x1 - int(160 * scale), yy + int(30 * scale)],
                         fill=accent)
        cx, cy, r = x0 + int(120 * scale), y0 + int(110 * scale), int(72 * scale)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=accent,
                     width=max(lw, int(10 * scale)))
    elif motif in ("notebook", "campus"):
        draw.rounded_rectangle(box, radius=int(24 * scale), fill=card,
                               outline=ink, width=lw)
        for i in range(5):
            yy = y0 + int((70 + i * 56) * scale)
            draw.line([x0 + int(90 * scale), yy, x1 - int(50 * scale), yy],
                      fill=accent if i == 0 else _hex(theme["dim"]), width=lw)
        for i in range(5):
            yy = y0 + int((56 + i * 64) * scale)
            draw.ellipse([x0 + int(26 * scale), yy, x0 + int(58 * scale),
                          yy + int(32 * scale)], outline=ink, width=lw)
    elif motif == "breaking-bar":
        draw.rectangle([x0, y1 - int(110 * scale), x1, y1], fill=accent)
        draw.rectangle([x0, y1 - int(150 * scale), x0 + int(300 * scale),
                        y1 - int(110 * scale)], fill=ink)
        draw.polygon([(x1 - int(90 * scale), y0), (x1, y0),
                      (x1 - int(40 * scale), y0 + int(120 * scale))], fill=accent)
    elif motif == "versus-split":
        draw.polygon([(x0, y0), (x0 + w // 2 + int(60 * scale), y0),
                      (x0 + w // 2 - int(60 * scale), y1), (x0, y1)], fill=panel)
        draw.polygon([(x0 + w // 2 + int(60 * scale), y0), (x1, y0),
                      (x1, y1), (x0 + w // 2 - int(60 * scale), y1)],
                     fill=accent)
        cx, cy, r = x0 + w // 2, y0 + h // 2, int(84 * scale)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=card,
                     outline=ink, width=lw)
    elif motif == "checklist":
        # Rows fit inside the box height (blog cover zone is only 200px;
        # fixed 76px spacing overflowed past the card into the logo row).
        draw.rounded_rectangle(box, radius=int(28 * scale), fill=card,
                               outline=ink, width=lw)
        rows = 4
        row_h = (y1 - y0) / rows
        box_sz = min(int(60 * scale), int(row_h * 0.68))
        for i in range(rows):
            yy = int(y0 + i * row_h + (row_h - box_sz) / 2)
            bx = x0 + int(50 * scale)
            draw.rounded_rectangle([bx, yy, bx + box_sz, yy + box_sz],
                                   radius=max(4, box_sz // 5),
                                   outline=ink, width=lw)
            draw.line([bx + int(box_sz * 0.2), yy + int(box_sz * 0.53),
                       bx + int(box_sz * 0.45), yy + int(box_sz * 0.8),
                       bx + int(box_sz * 0.85), yy + int(box_sz * 0.2)],
                      fill=accent, width=max(lw, int(9 * scale)))
            draw.line([x0 + int(150 * scale), yy + box_sz // 2,
                       x1 - int(60 * scale), yy + box_sz // 2],
                      fill=_hex(theme["dim"]), width=lw)
    elif motif in ("comic-burst", "starburst", "spotlight"):
        import math
        cx, cy = x0 + w // 2, y0 + h // 2
        pts = []
        for i in range(24):
            ang = math.pi * i / 12
            rad = (min(w, h) / 2) * (1.0 if i % 2 == 0 else 0.72)
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=accent, outline=ink)
    elif motif == "shelf":
        for row in range(3):
            yy = y0 + int((90 + row * 120) * scale)
            draw.rectangle([x0, yy, x1, yy + int(22 * scale)], fill=ink)
            for i in range(4):
                bx = x0 + int((40 + i * ((w / scale - 120) / 4)) * scale)
                draw.rounded_rectangle([bx, yy - int(78 * scale),
                                        bx + int(90 * scale), yy],
                                       radius=int(14 * scale),
                                       fill=accent if (i + row) % 2 else panel,
                                       outline=ink, width=lw)
    elif motif == "stairs":
        steps = 5
        for i in range(steps):
            sx = x0 + int(w * i / steps); sy = y1 - int(h * (i + 1) / steps)
            draw.rectangle([sx, sy, x1, y1], fill=panel if i % 2 else accent,
                           outline=ink, width=lw)
    elif motif == "chat-bubbles":
        for i, (fx, fy, fw) in enumerate(((0.04, 0.08, 0.62),
                                          (0.34, 0.42, 0.62),
                                          (0.04, 0.72, 0.48))):
            bx, by = x0 + int(w * fx), y0 + int(h * fy)
            bw, bh = int(w * fw), int(h * 0.24)
            draw.rounded_rectangle([bx, by, bx + bw, by + bh],
                                   radius=int(36 * scale),
                                   fill=accent if i == 1 else card,
                                   outline=ink, width=lw)
            draw.polygon([(bx + int(50 * scale), by + bh),
                          (bx + int(90 * scale), by + bh),
                          (bx + int(56 * scale), by + bh + int(34 * scale))],
                         fill=accent if i == 1 else card, outline=ink)
    elif motif in ("blueprint-grid", "calendar", "radar"):
        draw.rounded_rectangle(box, radius=int(24 * scale), fill=panel,
                               outline=accent, width=lw)
        step = int(64 * scale)
        for xx in range(x0 + step, x1, step):
            draw.line([xx, y0, xx, y1], fill=accent, width=max(2, lw // 2))
        for yy in range(y0 + step, y1, step):
            draw.line([x0, yy, x1, yy], fill=accent, width=max(2, lw // 2))
        if motif == "calendar":
            draw.rectangle([x0, y0, x1, y0 + int(84 * scale)], fill=accent)
        if motif == "radar":
            cx, cy = x0 + w // 2, y0 + h // 2
            for r in (int(60 * scale), int(120 * scale), int(180 * scale)):
                draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                             outline=accent, width=lw)
            draw.line([cx, cy, cx + int(170 * scale), cy - int(90 * scale)],
                      fill=accent, width=max(lw, int(8 * scale)))
    else:  # halftone-poster / same-edition
        step = int(72 * scale)
        for yy in range(y0 + step // 2, y1, step):
            for xx in range(x0 + step // 2, x1, step):
                r = int(13 * scale)
                draw.ellipse([xx - r, yy - r, xx + r, yy + r],
                             fill=_hex(theme["halftone"]))


def paste_character(img, theme, variant, box=None, width_factor=1.0):
    """Paste the variant character into img (RGB) honoring position,
    scale, flip, and panel shape. Returns the text-safe boundary:
    ("right", x) text must end before x, ("left", x) text starts
    after x, or ("top", y) text stays above y (bottom positions).
    Panel shapes are drawn behind the character; the character is
    bottom-anchored and never cut by a footer line."""
    from PIL import Image, ImageDraw, ImageOps
    W, H = img.size
    path, _ = character_for(theme, variant)
    char = Image.open(path).convert("RGBA")
    char = char.crop(char.getchannel("A").getbbox())
    pos = variant.get("position", "right-panel")
    scale_name = variant.get("scale", "standard")
    factor = {"compact": 0.78, "standard": 1.0, "hero": 1.18}[scale_name] * width_factor
    flip = variant.get("flip") or pos in ("left-panel", "peek-left",
                                          "bottom-corner-left")
    if flip:
        char = ImageOps.mirror(char)
    draw = ImageDraw.Draw(img, "RGBA")
    panel = _hex(theme["panel"]); outline = _hex(theme["border"])
    accent = _hex(theme["accent"])
    shape = variant.get("panel_shape", "arch")

    def place(width, x, bottom=H):
        # ANTI-STRETCH / ANTI-CROP (locked 1 Jan 2027, user: karakter
        # hancur, nomor 9 ganti, lebih rapi): uniform contain only,
        # whole full-body character inside safe margins - head and
        # feet never cropped, never non-uniform resize, mascot keeps
        # its asset proportions. Height capped at 86% of canvas.
        margin_x, margin_top = W * 0.025, H * 0.045
        max_h = min(bottom - margin_top, H * 0.86)
        height = int(char.height * width / char.width)
        if height > max_h:
            height = int(max_h)
            width = int(char.width * height / char.height)
        x = max(margin_x, min(x, W - width - margin_x))
        resized = char.resize((int(width), height), Image.LANCZOS)
        img.paste(resized, (int(x), int(bottom - height)), resized)
        return height

    def panel_shape(x0, y0, x1, y1):
        if shape == "none-float":
            return
        if shape == "diagonal":
            draw.polygon([(x0 + (x1 - x0) * 0.35, y0), (x1, y0),
                          (x1, y1), (x0, y1)], fill=panel + (255,),
                         outline=outline + (255,))
        elif shape == "burst":
            import math
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            pts = []
            for i in range(28):
                ang = math.pi * i / 14
                rx = (x1 - x0) / 2 * (1.0 if i % 2 == 0 else 0.86)
                ry = (y1 - y0) / 2 * (1.0 if i % 2 == 0 else 0.92)
                pts.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))
            draw.polygon(pts, fill=panel + (255,), outline=outline + (255,))
        elif shape == "ticket":
            draw.rounded_rectangle([x0, y0, x1, y1], radius=int(W * 0.03),
                                   fill=panel + (255,), outline=outline + (255,),
                                   width=max(3, W // 400))
            for yy in range(int(y0 + H * 0.04), int(y1), int(H * 0.055)):
                draw.ellipse([x0 - W * 0.012, yy, x0 + W * 0.012,
                              yy + H * 0.024], fill=accent + (255,))
        elif shape == "circle-ring":
            draw.ellipse([x0, y0, x1, y1], fill=panel + (255,),
                         outline=accent + (255,), width=max(4, W // 160))
        elif shape == "shelf":
            draw.rounded_rectangle([x0, y0, x1, y1], radius=int(W * 0.02),
                                   fill=panel + (255,), outline=outline + (255,),
                                   width=max(3, W // 400))
            for i in range(1, 4):
                yy = y0 + (y1 - y0) * i / 4
                draw.line([x0, yy, x1, yy], fill=accent + (255,),
                          width=max(3, W // 300))
        else:  # arch / blob
            draw.ellipse([x0 - (x1 - x0) * 0.55, y0, x1 + (x1 - x0) * 0.25,
                          y1 + (y1 - y0) * 0.35], fill=panel + (255,),
                         outline=outline + (255,), width=max(3, W // 500))

    if pos in ("right-panel", "diagonal-panel"):
        width = W * 0.31 * factor
        x = W - width - W * 0.01
        panel_shape(x - W * 0.03, H * 0.16, W + W * 0.06, H)
        place(width, x)
        return ("right", int(x - W * 0.03))
    if pos == "left-panel":
        width = W * 0.31 * factor
        x = W * 0.01
        panel_shape(-W * 0.06, H * 0.16, x + width + W * 0.03, H)
        place(width, x)
        return ("left", int(x + width + W * 0.03))
    if pos == "bottom-center":
        # Center-bottom sits right of the hook/text column on every
        # canvas; a truly centered hero-scale character covered the
        # beat text on square carousel slides.
        width = min(W * 0.22 * factor, W * 0.25)
        x = W * 0.74 - width / 2
        panel_shape(x - W * 0.05, H * 0.52, x + width + W * 0.05, H)
        height = place(width, x)
        return ("top", int(H - height - H * 0.02))
    if pos in ("bottom-corner-right", "bottom-corner-left"):
        width = W * 0.22 * factor
        x = W - width - W * 0.02 if pos.endswith("right") else W * 0.02
        panel_shape(x - W * 0.03, H * 0.55, x + width + W * 0.03, H)
        place(width, x)
        return ("right", int(x - W * 0.03)) if pos.endswith("right") \
            else ("left", int(x + width + W * 0.03))
    if pos == "float-near-number":
        width = W * 0.24 * factor
        x = W - width - W * 0.04
        bottom = H * 0.72
        panel_shape(x - W * 0.04, bottom - H * 0.52, x + width + W * 0.04,
                    bottom + H * 0.03)
        place(width, x, bottom=bottom)
        return ("right", int(x - W * 0.04))
    if pos in ("peek-right", "peek-left"):
        width = W * 0.30 * factor
        # peek: inset at the edge, whole character, hook column clear
        # peek = inset at the edge, character still 100% whole
        x = W - width - W * 0.025 if pos == "peek-right" else W * 0.025
        place(width, x)
        return ("right", int(x - W * 0.02)) if pos == "peek-right" \
            else ("left", int(x + width + W * 0.02))
    width = W * 0.31 * factor
    x = W - width
    place(width, x)
    return ("right", int(x))


if __name__ == "__main__":
    import sys
    ctype = sys.argv[1] if len(sys.argv) > 1 else "carousel"
    key = sys.argv[2] if len(sys.argv) > 2 else None
    print(json.dumps(pick_variant(ctype, key), indent=2))


def draw_background(img, variant, theme):
    """Background pattern + decor + border for the variant, drawn
    deterministically on an RGB PIL image before text/character.
    Patterns stay low-contrast so hook text reads in 2 seconds."""
    from PIL import ImageDraw
    W, H = img.size
    d = ImageDraw.Draw(img, "RGBA")
    pattern = variant.get("bg_pattern", "halftone")
    dot = _hex(theme["halftone"]) + (110,)
    accent = _hex(theme["accent"]) + (160,)
    if pattern in ("halftone", "dots"):
        step = max(28, W // 28)
        for yy in range(step // 2, H, step):
            for xx in range(step // 2 + (step // 2 if (yy // step) % 2 else 0),
                            W, step):
                r = max(3, W // 220)
                d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=dot)
    elif pattern == "grid":
        step = max(36, W // 20)
        for xx in range(step, W, step):
            d.line([xx, 0, xx, H], fill=dot, width=max(2, W // 600))
        for yy in range(step, H, step):
            d.line([0, yy, W, yy], fill=dot, width=max(2, W // 600))
    elif pattern == "diagonal-stripes":
        step = max(60, W // 14)
        for xx in range(-H, W, step):
            d.line([xx, H, xx + H // 2, 0], fill=dot, width=max(6, W // 160))
    elif pattern == "speedlines":
        import math
        cx, cy = W * 0.82, H * 0.16
        for i in range(18):
            ang = math.pi * (0.55 + i / 22)
            r1, r2 = W * 0.16, W * 0.42
            d.line([cx + r1 * math.cos(ang), cy + r1 * math.sin(ang),
                    cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)],
                   fill=accent, width=max(3, W // 300))
    elif pattern == "sparkles":
        for i in range(26):
            x = (i * 379) % W; y = (i * 613) % H; r = max(8, W // 90)
            d.polygon([(x, y - r), (x + r // 3, y - r // 3), (x + r, y),
                       (x + r // 3, y + r // 3), (x, y + r),
                       (x - r // 3, y + r // 3), (x - r, y),
                       (x - r // 3, y - r // 3)], fill=accent)
    decor = variant.get("decor", "sparkles")
    if decor in ("stars", "confetti", "arrows", "rings"):
        for i in range(14):
            x = (i * 521 + 90) % W; y = (i * 887 + 70) % H
            r = max(10, W // 70)
            if decor == "rings":
                d.ellipse([x - r, y - r, x + r, y + r], outline=accent,
                           width=max(3, W // 320))
            elif decor == "arrows":
                d.line([x - r, y, x + r, y], fill=accent,
                       width=max(3, W // 280))
                d.polygon([(x + r, y), (x + r // 2, y - r // 2),
                           (x + r // 2, y + r // 2)], fill=accent)
            else:
                d.rectangle([x - r // 2, y - r // 2, x + r // 2, y + r // 2],
                            fill=accent)
    border = variant.get("border_style", "thick-ink")
    ink = _hex(theme["border"]) + (255,)
    m = max(10, W // 90)
    if border == "thick-ink":
        d.rectangle([m, m, W - m, H - m], outline=ink,
                    width=max(4, W // 220))
    elif border == "double":
        d.rectangle([m, m, W - m, H - m], outline=ink, width=max(3, W // 340))
        d.rectangle([m * 2, m * 2, W - m * 2, H - m * 2], outline=accent,
                    width=max(3, W // 340))
    elif border == "dashed":
        step = max(40, W // 24)
        for xx in range(m, W - m, step):
            d.line([xx, m, min(xx + step // 2, W - m), m], fill=ink,
                   width=max(4, W // 260))
            d.line([xx, H - m, min(xx + step // 2, W - m), H - m],
                   fill=ink, width=max(4, W // 260))
    elif border == "corner-marks":
        L = max(50, W // 14)
        for x, y, sx, sy in [(m, m, 1, 1), (W - m, m, -1, 1),
                             (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
            d.line([x, y, x + sx * L, y], fill=ink, width=max(5, W // 200))
            d.line([x, y, x, y + sy * L], fill=ink, width=max(5, W // 200))
    return img


def draw_kicker(draw, variant, theme, xy, text, font):
    """Kicker pill/ribbon/stamp/tag/underline/burst at xy; returns
    (width, height) used. Text optically centered, even tracking."""
    x, y = xy
    accent = _hex(theme["accent"]); ink = _hex(theme["border"])
    chip_bg = _hex(theme["chip_bg"]); chip_text = _hex(theme["chip_text"])
    tw = draw.textlength(text, font=font)
    ascent, descent = font.getmetrics()
    th = ascent + descent
    pad_x, pad_y = int(th * 0.55), int(th * 0.28)
    w, h = int(tw + pad_x * 2), int(th + pad_y * 2)
    style = variant.get("kicker_style", "pill")
    if style == "ribbon":
        draw.polygon([(x, y), (x + w, y), (x + w - pad_x // 2, y + h // 2),
                      (x + w, y + h), (x, y + h)], fill=chip_bg)
    elif style == "stamp":
        draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 5,
                               outline=accent, width=max(3, h // 9))
        chip_text = accent
    elif style == "tag":
        draw.polygon([(x, y), (x + w - h // 2, y), (x + w, y + h // 2),
                      (x + w - h // 2, y + h), (x, y + h)], fill=chip_bg)
        draw.ellipse([x + 14, y + h // 2 - 6, x + 26,
                      y + h // 2 + 6], fill=chip_text)
    elif style == "underline":
        draw.line([x, y + h, x + w, y + h], fill=accent,
                  width=max(4, h // 7))
        chip_text = ink
    elif style == "burst":
        import math
        w, h = int(w * 1.06), int(h * 1.55)
        cx, cy = x + w // 2, y + h // 2
        pts = []
        for i in range(20):
            ang = math.pi * i / 10
            rx = w / 2 * (1.0 if i % 2 == 0 else 0.9)
            ry = h / 2 * (1.0 if i % 2 == 0 else 0.78)
            pts.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))
        draw.polygon(pts, fill=chip_bg)
    else:  # pill
        draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2,
                               fill=chip_bg)
    draw.text((x + (w - tw) / 2 + (14 if style == "tag" else 0), y + pad_y - descent // 2), text,
              font=font, fill=chip_text)
    return w, h


def draw_highlight(draw, variant, theme, box):
    """Stabilo/underline/box highlight behind a hook line box."""
    style = variant.get("highlight", "stabilo")
    x0, y0, x1, y1 = box
    accent = _hex(theme["accent"])
    if style == "stabilo":
        draw.rounded_rectangle([x0 - 8, y0 + (y1 - y0) * 0.45, x1 + 8, y1],
                               radius=10, fill=accent)
    elif style == "underline-brush":
        draw.line([x0, y1, x1, y1], fill=accent,
                  width=max(5, (y1 - y0) // 7))
    elif style == "box":
        draw.rounded_rectangle(box, radius=12, outline=accent,
                               width=max(4, (y1 - y0) // 10))

_PROCESS_VARIANT = {}


def variant_character_name(content_type, edition_key=None,
                           pinned_variant=None, pinned_theme=None):
    """Character filename (relative to brand/) for this edition:
    variant expression asset when one exists for the theme, else
    the theme character. Cached per process so every slide/scene
    of one edition uses the same expression. Edition key defaults
    to PEKA_EDITION_KEY env so a whole edition pipeline can pin it.
    """
    from peka_themes import pick_theme, THEMES
    key = normalize_type(content_type)
    if key not in _PROCESS_VARIANT:
        _PROCESS_VARIANT[key] = pick_variant(
            key, edition_key or os.environ.get("PEKA_EDITION_KEY"),
            pinned=pinned_variant)
    variant = _PROCESS_VARIANT[key]
    theme_name = pick_theme(pinned_theme, edition_key=edition_key)
    rel, _ = expression_asset(theme_name, variant["expression"],
                             THEMES[theme_name]["character"])
    return rel


def process_variant(content_type):
    key = normalize_type(content_type)
    if key not in _PROCESS_VARIANT:
        _PROCESS_VARIANT[key] = pick_variant(
            key, os.environ.get("PEKA_EDITION_KEY"))
    return _PROCESS_VARIANT[key]


def apply_signature(img, content_type, theme_name=None, box=None):
    """Draw this edition's signature motif + border decor on a
    builder canvas (fixed-geometry builders whose text column is
    already locked). Motif sits in the top decor zone; callers with
    flexible geometry use paste_character/draw_background instead.
    Returns the variant used."""
    from PIL import ImageDraw
    from peka_themes import pick_theme, THEMES
    variant = process_variant(content_type)
    name = pick_theme(theme_name)
    theme = dict(THEMES[name], name=name)
    W, H = img.size
    if box is None:
        box = (int(W * 0.72), int(H * 0.025), int(W * 0.96), int(H * 0.115))
    draw_motif(ImageDraw.Draw(img, "RGBA"), variant, theme, box,
               scale=max(0.6, W / 2600))
    return variant


def apply_theme_signature(variant, theme_name, content_type=None):
    """Theme x content signature matrix (31 Dec 2026): theme fixes
    position/panel/pattern/decor/align/kicker/hook/border so themes
    differ at thumbnail size; content type keeps its own motif and
    shifts half the types to the theme alt position so consecutive
    editions never share a position."""
    from peka_themes import THEME_SIGNATURES
    sig = THEME_SIGNATURES.get(theme_name)
    if not sig:
        return variant
    v = dict(variant)
    for k in ("position", "panel_shape", "bg_pattern", "decor",
              "text_align", "kicker_style", "hook_style",
              "border_style"):
        v[k] = sig[k]
    if content_type and sum(content_type.encode()) % 2:
        v["position"] = sig["alt_position"]
    v["theme_signature"] = theme_name
    return v

# Living character (locked 31 Dec 2026, user pointing at SPILL #71:
# expression and position must differ like she is alive, all content).
# Expression follows scene/slide role, position moves between
# slides/scenes inside one edition, never one frozen asset in the
# same spot on every slide/scene.
ROLE_EXPRESSIONS = {
    "hook": ["surprised", "excited"],
    "problem": ["thinking", "confused"],
    "steps": ["focused", "thinking"],
    "result": ["proud", "smile"],
    "closing": ["wink", "excited"],
    "body": ["smile", "focused", "thinking", "excited"],
}
ROLE_GAZES = {"hook": "viewer", "problem": "side", "steps": "hook",
              "result": "number", "closing": "viewer", "body": "hook"}
POSITION_CYCLE = ["right-panel", "bottom-corner-right", "peek-right",
                  "float-near-number", "bottom-center",
                  "bottom-corner-left", "peek-left", "left-panel",
                  "diagonal-panel"]


def living_variant(base, idx, total, role=None):
    """Per-slide/scene variant: expression by role (hook surprised,
    problem thinking, steps focused, result proud, closing wink),
    position advances through the cycle offset from the edition
    base so consecutive slides/scenes never share position or
    expression. Theme signature pattern/decor/align stay."""
    if role is None:
        role = ("hook" if idx == 1 else
                "closing" if idx == total else
                "problem" if idx == 2 else
                "result" if idx == total - 1 and total > 3 else
                "steps")
    v = dict(base)
    exprs = ROLE_EXPRESSIONS.get(role, ROLE_EXPRESSIONS["body"])
    v["expression"] = exprs[(idx - 1) % len(exprs)]
    v["gaze"] = ROLE_GAZES.get(role, "hook")
    start = POSITION_CYCLE.index(base["position"]) \
        if base.get("position") in POSITION_CYCLE else 0
    # step 2 through the cycle: adjacent slides land far apart
    v["position"] = POSITION_CYCLE[(start + (idx - 1) * 2)
                                   % len(POSITION_CYCLE)]
    v["role"] = role
    v["slide"] = idx
    # One edition one theme (locked 31 Dec 2026): when the edition
    # theme is known, the character outfit stays that theme on every
    # slide/scene; living motion comes from position/flip/scale.
    # The old pose cycle rotated outfits (sakura/astronaut) inside a
    # kampus edition, so the edition outfit never appeared at all.
    edition_theme = base.get("theme_signature") or base.get("theme_name")
    if edition_theme in CLEAN_POSE_ASSETS:
        v["pose_theme"] = edition_theme
        return v
    # Clean pose cycle fallback (banned expression art never used):
    # sakura pointing, astronaut thumbs-up, kampus, cyberpunk, yellow.
    pose_cycle = ["anime-sakura", "anime-astronaut", "anime-kampus",
                  "anime-cyberpunk", "anime-yellow"]
    if role in ("steps", "result"):
        v["pose_theme"] = "anime-sakura" if idx % 2 else "anime-astronaut"
    elif role == "closing":
        v["pose_theme"] = "anime-astronaut"
    else:
        v["pose_theme"] = pose_cycle[(idx - 1) % len(pose_cycle)]
    return v


def living_sequence(base, total, roles=None):
    return [living_variant(base, i + 1, total,
                           roles[i] if roles and i < len(roles) else None)
            for i in range(total)]
