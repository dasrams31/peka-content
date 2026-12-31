#!/usr/bin/env python3
"""Share a fresh Peka post to Instagram and Facebook Stories.

Standing rule (user order, 20 Dec 2026): every Peka edition that airs on
Instagram also gets an Instagram Story, and every edition that airs on the
Facebook Page also gets a Facebook Page Story, right after posting.

The story image is rendered locally (1080x1920) in the reference card
layout (31 Dec 2026, see ANIME-DESIGN-SYSTEM.md): yellow canvas,
tall adult full-body anime character panel (long cream skirt,
hugging the P mascot,
head to shoes) on the right over a cream curved shape, pill, title,
edition cover, and footer narrowed to the left column, small real
logo tile bottom left. Text is baked into the image so the direct
post-story path works without the story editor.

Usage:
  share_story.py --cover <image> --title "<edition title>" \
      --edition-dir <dir> [--ig] [--fb] [--dry-run]

Idempotent per edition directory: successful platforms are recorded in
<edition-dir>/story-done.json and skipped on re-runs. Failures are soft:
the script prints STORY_FAIL lines and still exits 0 so an edition pipeline
is never killed by a story problem. Approval cards may still appear for
the underlying CLI writes; that is the platform gate, not an error.
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

def _theme_character_name():
    """5-theme + anti-monoton variant expression character (31 Dec 2026): same theme as the
    edition reel/carousel, halo-cleaned asset."""
    import sys as _sys
    _sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import variant_character_name
    return variant_character_name("story")



IG_ACCOUNT_ID = "17841426380826261"
FB_PAGE_ID = "1399217353266190"
W, H = 1080, 1920
BASE = (255, 208, 48)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 10)
GREY = (60, 45, 0)
ORANGE = (255, 107, 0)
BLACK = (17, 17, 17)
CREAM = (255, 246, 220)
# 5-theme rotation colours (31 Dec 2026): story/katalog follow the
# same edition theme as reel/carousel.
try:
    import sys as _sys2
    _sys2.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_themes import theme as _edition_theme
    _t = _edition_theme()
    def _hex(s):
        s = s.lstrip("#")
        return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
    BASE = YELLOW = _hex(_t["bg"])
    ORANGE = _hex(_t["accent"])
    BLACK = _hex(_t["text"])
    CREAM = _hex(_t["text"]) if CREAM == (17, 17, 17) else _hex(_t["panel"])
    GREY = _hex(_t["dim"])
except Exception:
    pass
CHARACTER_PANEL = ("/home/hatch/workspace/peka-content/brand/" +
                   _theme_character_name())
LOGO_TILE = "/home/hatch/workspace/peka-content/brand/peka-avatar-1080.png"


def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}.ttf", size)


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([0, 0, img.size[0], img.size[1]], radius=radius, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img, (0, 0))
    out.putalpha(mask)
    return out


def character_panel(img, height, left):
    """Tall adult full-body character panel on the right over a cream curved
    shape, like the Selamat Menyambut 2027 reference card. The asset
    is already transparent (long cream skirt, hugging the P mascot, head
    to shoes). Full bleed (user order 31 Dec 2026): the shoes are
    anchored at the canvas bottom edge, never cut by the footer;
    title, cover, and footer stay in the left column, clear of the
    figure; the mascot bowl bleeds off the right edge."""
    fig = Image.open(CHARACTER_PANEL).convert("RGBA")
    fig = fig.crop(fig.getchannel("A").getbbox())
    fw = int(fig.width * height / fig.height)
    fig = fig.resize((fw, height), Image.LANCZOS)
    top = H + 6 - height
    d = ImageDraw.Draw(img)
    d.ellipse([left + 40, top + height * 0.30, W + 320, H + 300],
              fill=CREAM)
    img.paste(fig, (left, top), fig)
    return ImageDraw.Draw(img)


def _wrap_px(d, text, fnt, max_w):
    lines, cur = [], ""
    for wd in text.split():
        trial = (cur + " " + wd).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def render_story(cover_path: Path, title: str, out_path: Path) -> Path:
    img = Image.new("RGB", (W, H), BASE)
    # Anti-monoton variant (31 Dec 2026): background pattern, decor,
    # border, character position/expression, signature motif.
    import sys as _s3
    _s3.path.insert(0, "/home/hatch/workspace/peka-content/brand")
    from peka_variants import (process_variant, draw_background,
                               paste_character, draw_motif)
    from peka_themes import theme as _th
    _variant = process_variant("story")
    _raw = _th()
    draw_background(img, _variant, _raw)
    d = ImageDraw.Draw(img)
    # halftone dots and sparkles on the text side
    for gx in range(30, W, 64):
        for gy in range(30, H, 64):
            d.ellipse([gx - 3, gy - 3, gx + 3, gy + 3], fill=(255, 190, 20))
    for sx, sy, r in [(90, 90, 22), (640, 120, 18), (80, 1650, 20),
                      (600, 560, 16)]:
        d.polygon([(sx, sy - r), (sx + r // 4, sy - r // 4), (sx + r, sy),
                   (sx + r // 4, sy + r // 4), (sx, sy + r),
                   (sx - r // 4, sy + r // 4), (sx - r, sy),
                   (sx - r // 4, sy - r // 4)], fill=ORANGE)
    d.ellipse([-300, 1680, 260, 2200], fill=CREAM)

    # Variant character position/expression, clear of the cover card
    _kind, _boundary = paste_character(img, _raw, _variant, width_factor=1.7)
    draw_motif(ImageDraw.Draw(img, "RGBA"), _variant, _raw,
               (70, 1560, 430, 1780), scale=0.55)
    d = ImageDraw.Draw(img)
    _tx = 400 if _kind == "left" else 70

    # pill, top left, small branding
    pill_font = font("DejaVuSans-Bold", 26)
    pill_text = "POSTINGAN BARU"
    tw = d.textbbox((0, 0), pill_text, font=pill_font)[2]
    d.rounded_rectangle([_tx, 140, _tx + tw + 56, 200], radius=30, fill=BLACK)
    d.text((_tx + 28, 154), pill_text, font=pill_font, fill=YELLOW)

    # title, left column, clear of the character head
    for title_sz in (54, 48, 42):
        title_font = font("DejaVuSans-Bold", title_sz)
        lines = _wrap_px(d, title.strip(), title_font, 560)
        if len(lines) <= 3:
            break
    y = 250
    for line in lines[:3]:
        d.text((_tx, y), line, font=title_font, fill=BLACK)
        y += int(title_sz * 1.25)
    d.rounded_rectangle([_tx, y + 14, _tx + 230, y + 30], radius=8, fill=ORANGE)

    # edition cover card, left column, over the panel edge
    cover = Image.open(cover_path).convert("RGB")
    cover.thumbnail((520, 520), Image.LANCZOS)  # clear of the character hair
    cover_r = rounded(cover, 36)
    cx, cy = _tx, 700
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [cx, cy + 18, cx + cover_r.size[0], cy + cover_r.size[1] + 18],
        radius=36, fill=(255, 107, 0, 255))
    img.paste(Image.alpha_composite(
        img.convert("RGBA"),
        shadow.filter(ImageFilter.GaussianBlur(24))).convert("RGB"), (0, 0))
    img.paste(cover_r, (cx, cy), cover_r)
    d = ImageDraw.Draw(img)

    # footer, bottom left: small logo tile plus handle and gabung line,
    # clear of the character torso
    logo = Image.open(LOGO_TILE).convert("RGB").resize((56, 56), Image.LANCZOS)
    logo_mask = Image.new("L", (56, 56), 0)
    ImageDraw.Draw(logo_mask).rounded_rectangle(
        [0, 0, 55, 55], radius=18, fill=255)
    img.paste(logo, (_tx, 1340), logo_mask)
    d = ImageDraw.Draw(img)
    d.text((_tx + 72, 1352), "@peka.ai.id", font=font("DejaVuSans-Bold", 29),
           fill=BLACK)
    sub_font = font("DejaVuSans", 25)
    d.text((_tx, 1436), "Gabung komunitas:", font=sub_font, fill=GREY)
    d.text((_tx, 1474), "s.peka.ai.id/gabung", font=sub_font, fill=GREY)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG")
    return out_path


def run(cmd):
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except subprocess.TimeoutExpired:
        # A timeout is an unknown outcome, not a failure: on 20 Dec 2026 all
        # four FB stories that timed out here were in fact live on the Page.
        return None, "timeout after 600s, outcome unknown"
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cover", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--edition-dir", required=True)
    ap.add_argument("--ig", action="store_true", help="share to Instagram story")
    ap.add_argument("--fb", action="store_true", help="share to Facebook Page story")
    ap.add_argument("--dry-run", action="store_true", help="render only, do not post")
    args = ap.parse_args()

    edition_dir = Path(args.edition_dir)
    cover = Path(args.cover)
    if not cover.exists():
        print(f"STORY_FAIL cover missing: {cover}")
        return 0

    story_img = edition_dir / "story-share-1080x1920.png"
    render_story(cover, args.title, story_img)
    print(f"STORY_IMAGE {story_img}")
    if args.dry_run:
        print("STORY_DRY_RUN rendered only")
        return 0

    stamp_path = edition_dir / "story-done.json"
    stamp = {}
    if stamp_path.exists():
        try:
            stamp = json.loads(stamp_path.read_text())
        except Exception:
            stamp = {}

    def save_stamp():
        stamp_path.write_text(json.dumps(stamp, indent=2))

    def share(platform, cmd):
        if stamp.get(platform):
            print(f"STORY_{platform.upper()}_SKIP already shared")
            return
        pending_key = f"{platform}_pending"
        if stamp.get(pending_key):
            # A previous attempt timed out with an unknown outcome; the story
            # may already be live, so never post it again blind.
            print(f"STORY_{platform.upper()}_SKIP previous attempt outcome "
                  "unknown, verify live before any retry")
            return
        stamp[pending_key] = {"at": datetime.now(timezone.utc).isoformat()}
        save_stamp()
        code, out = run(cmd)
        if code == 0:
            stamp.pop(pending_key, None)
            stamp[platform] = {"at": datetime.now(timezone.utc).isoformat(),
                               "result": out.strip()[-500:]}
            save_stamp()
            print(f"STORY_{platform.upper()}_OK")
        elif code is None:
            print(f"STORY_{platform.upper()}_UNKNOWN {out}; pending stamp "
                  "kept, do not retry without a live check")
        else:
            stamp.pop(pending_key, None)
            save_stamp()
            print(f"STORY_FAIL {platform} exit={code} {out.strip()[-400:]}")

    if args.ig:
        share("ig", ["/opt/hatch/bin/instagram-cli", "post-story",
                     "--account-id", IG_ACCOUNT_ID,
                     "--file", str(story_img)])

    if args.fb:
        share("fb", ["/opt/hatch/bin/facebook-cli", "pages", "stories",
                     "create", "--page-id", FB_PAGE_ID,
                     "--file", str(story_img)])

    return 0


if __name__ == "__main__":
    sys.exit(main())
