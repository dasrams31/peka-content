#!/usr/bin/env python3
"""Share a fresh Peka post to Instagram and Facebook Stories.

Standing rule (user order, 20 Dec 2026): every Peka edition that airs on
Instagram also gets an Instagram Story, and every edition that airs on the
Facebook Page also gets a Facebook Page Story, right after posting.

The story image is rendered locally (1080x1920): dark canvas, the edition
cover centered with rounded corners, a "POSTINGAN BARU" pill, the edition
title, and the community footer. Text is baked into the image so the direct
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
import textwrap
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

IG_ACCOUNT_ID = "17841426380826261"
FB_PAGE_ID = "1399217353266190"
W, H = 1080, 1920
BASE = (14, 14, 16)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 10)
GREY = (148, 163, 184)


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


def render_story(cover_path: Path, title: str, out_path: Path) -> Path:
    img = Image.new("RGB", (W, H), BASE)
    d = ImageDraw.Draw(img)
    # faint dot grid, same language as the community story
    for gx in range(38, W, 76):
        for gy in range(38, H, 76):
            d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(24, 24, 28))

    # pill
    pill_font = font("DejaVuSans-Bold", 40)
    pill_text = "POSTINGAN BARU"
    tw = d.textbbox((0, 0), pill_text, font=pill_font)[2]
    px0, py0 = (W - tw) // 2 - 44, 150
    px1, py1 = (W + tw) // 2 + 44, 150 + 92
    d.rounded_rectangle([px0, py0, px1, py1], radius=46, fill=YELLOW)
    d.text(((W - tw) / 2, py0 + 22), pill_text, font=pill_font, fill=(10, 10, 10))

    # cover, fit into 920x920 box, centered
    cover = Image.open(cover_path).convert("RGB")
    cover.thumbnail((920, 920), Image.LANCZOS)
    cover_r = rounded(cover, 36)
    cx = (W - cover_r.size[0]) // 2
    cy = 330 + (920 - cover_r.size[1]) // 2
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [cx, cy + 18, cx + cover_r.size[0], cy + cover_r.size[1] + 18],
        radius=36, fill=(0, 0, 0, 160))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    shadow.filter(ImageFilter.GaussianBlur(24))).convert("RGB"),
              (0, 0))
    img.paste(cover_r, (cx, cy), cover_r)
    d = ImageDraw.Draw(img)

    # title, wrapped, max 3 lines
    title_font = font("DejaVuSans-Bold", 58)
    lines = textwrap.wrap(title.strip(), width=26)[:3]
    y = 1330
    for line in lines:
        lw = d.textbbox((0, 0), line, font=title_font)[2]
        d.text(((W - lw) / 2, y), line, font=title_font, fill=WHITE)
        y += 76

    # footer
    foot_font = font("DejaVuSans-Bold", 44)
    foot = "@peka.ai.id"
    fw = d.textbbox((0, 0), foot, font=foot_font)[2]
    d.text(((W - fw) / 2, 1680), foot, font=foot_font, fill=YELLOW)
    sub_font = font("DejaVuSans", 38)
    sub = "Gabung komunitas: s.peka.ai.id/gabung"
    sw = d.textbbox((0, 0), sub, font=sub_font)[2]
    d.text(((W - sw) / 2, 1760), sub, font=sub_font, fill=GREY)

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
