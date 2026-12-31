#!/usr/bin/env python3
"""Share a fresh Peka post to Instagram and Facebook Stories.

Standing rule (user order, 20 Dec 2026): every Peka edition that airs on
Instagram also gets an Instagram Story, and every edition that airs on the
Facebook Page also gets a Facebook Page Story, right after posting.

The story image is rendered locally (1080x1920) in the reference card
layout (31 Dec 2026, see ANIME-DESIGN-SYSTEM.md): yellow canvas, large
anime character panel on the right over a cream curved shape, pill,
title, edition cover, and footer narrowed to the left column, small
real logo tile bottom left. Text is baked into the image so the direct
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

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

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
CHARACTER_PANEL = "/home/hatch/workspace/peka-content/brand/peka-anime-character.png"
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


_keyed_cache = {}


def _keyed_character(path, flip=False):
    """Character figure cut out of its yellow background by flood-fill
    keying from the borders, so the asset yellow blends into the canvas
    and enclosed yellow (the P mascot body) survives."""
    key = (path, flip)
    if key in _keyed_cache:
        return _keyed_cache[key]
    im = Image.open(path).convert("RGB")
    r, g, b = im.split()
    mask = r.point(lambda v: 255 if v > 225 else 0)
    mask = ImageChops.darker(mask, g.point(lambda v: 255 if v > 185 else 0))
    mask = ImageChops.darker(mask, b.point(lambda v: 255 if v < 125 else 0))
    mask = ImageChops.darker(
        mask, ImageChops.subtract(r, b).point(lambda v: 255 if v > 125 else 0))
    w, h = im.size
    for xy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
               (w // 2, 0), (0, h // 2), (w - 1, h // 2), (w // 2, h - 1)]:
        if mask.getpixel(xy) == 255:
            ImageDraw.floodfill(mask, xy, 128)
    alpha = mask.point(lambda v: 0 if v == 128 else 255)
    alpha = alpha.filter(ImageFilter.MinFilter(7)).filter(
        ImageFilter.GaussianBlur(1.0))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    out = out.crop(out.getchannel("A").getbbox())
    if flip:
        out = ImageOps.mirror(out)
    _keyed_cache[key] = out
    return out


def character_panel(img, height, overflow=275):
    """Large character panel on the right over a cream curved shape,
    like the Selamat Menyambut 2027 reference card. Flipped so she
    waves on the right and points at the cover on the left. Full bleed
    (user order 31 Dec 2026): the figure bottom is anchored to the
    canvas bottom edge, never cut by the footer; footer and cover stay
    in the left column."""
    top = H - height
    fig = _keyed_character(CHARACTER_PANEL, flip=True)
    fw = int(fig.width * height / fig.height)
    fig = fig.resize((fw, height), Image.LANCZOS)
    x = W - fw + overflow
    d = ImageDraw.Draw(img)
    d.ellipse([x + fw * 0.28, top + height * 0.38,
               W + fw * 0.50, top + height * 1.24], fill=CREAM)
    img.paste(fig, (x, top), fig)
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

    # large character panel, right side, behind the cover card
    d = character_panel(img, 1240, overflow=340)

    # pill, top left, small branding
    pill_font = font("DejaVuSans-Bold", 26)
    pill_text = "POSTINGAN BARU"
    tw = d.textbbox((0, 0), pill_text, font=pill_font)[2]
    d.rounded_rectangle([70, 140, 70 + tw + 56, 200], radius=30, fill=BLACK)
    d.text((98, 154), pill_text, font=pill_font, fill=YELLOW)

    # title, left column, clear of the character head
    for title_sz in (54, 48, 42):
        title_font = font("DejaVuSans-Bold", title_sz)
        lines = _wrap_px(d, title.strip(), title_font, 620)
        if len(lines) <= 3:
            break
    y = 250
    for line in lines[:3]:
        d.text((70, y), line, font=title_font, fill=BLACK)
        y += int(title_sz * 1.25)
    d.rounded_rectangle([70, y + 14, 300, y + 30], radius=8, fill=ORANGE)

    # edition cover card, left column, over the panel edge
    cover = Image.open(cover_path).convert("RGB")
    cover.thumbnail((520, 520), Image.LANCZOS)  # clear of the character hair
    cover_r = rounded(cover, 36)
    cx, cy = 70, 700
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
    img.paste(logo, (70, 1340), logo_mask)
    d = ImageDraw.Draw(img)
    d.text((142, 1352), "@peka.ai.id", font=font("DejaVuSans-Bold", 29),
           fill=BLACK)
    sub_font = font("DejaVuSans", 25)
    d.text((70, 1436), "Gabung komunitas:", font=sub_font, fill=GREY)
    d.text((70, 1474), "s.peka.ai.id/gabung", font=sub_font, fill=GREY)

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
