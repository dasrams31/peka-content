#!/usr/bin/env python3
"""Post one prepared bansos edition (ticket 3 slides + animated reel).

Usage: post_bansos.py <out_dir> <official_url> <slug> <date YYYY-MM-DD> [--no-threads]

Order (locked rules):
1. Use the pre-made admin shortlink in <out_dir>/preshortlink.txt when
   present (created directly in the s.peka.ai.id database as an
   admin-owned link, user_id 1). Otherwise shorten the official URL
   via s.peka.ai.id. If shortening fails, STOP before posting
   anything. Never publish the long URL in a caption, comment, or
   blog post.
2. Post Threads carousel (3 slides), IG reel, FB reel. The cron
   attempts Threads from the worker first; a failed Threads publish
   is SOFT (record PENDING, continue) and the worker retries once
   after a live profile-threads check — if it still fails, the channel
   broadcast is HELD and the main agent posts Threads from chat, then
   broadcasts with the Threads link (user order 30 Nov 2026: the
   broadcast must always carry the Threads link). --no-threads skips
   the Threads step entirely (manual runs only); with the flag the
   staged package (3 slides + caption-threads.txt) is posted from
   chat. A failed FB publish (gate 403 since 17 Nov) is also SOFT:
   record the failure and continue, never kill IG/blog/logs.
3. NO link reply/comment on ANY platform (no-link rule, 31 Okt 2026,
   extended to IG/FB/TikTok): the shortlink is printed ON the last
   slide and in the reel's closing scene, and the captions point to
   it. The comment text is kept only as a file record.
4. Copy slides to peka-content/images/, write the blog JSON, append logs.
Prints a summary for the cron report. Exits non-zero only on shortlink
or IG failure.
"""
import json
import os
import shutil
import subprocess
import sys
import urllib.request

OUT, OFFICIAL, SLUG, DATE = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
NO_THREADS = len(sys.argv) > 5 and sys.argv[5] == "--no-threads"
HOME = "/home/hatch"
PC = f"{HOME}/workspace/peka-content"


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print(f"FAILED: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}", file=sys.stderr)
        sys.exit(3)
    return r.stdout.strip()


def run_soft(cmd, label, timeout=None):
    """Run cmd; return stdout on success, None on failure (warn, continue).

    Used for Threads and FB: both fail in known, non-fatal ways from a
    worker session (Threads media check, FB 403 gate). A soft failure
    must never kill the rest of the edition (IG, blog, logs). A timeout
    is also soft: the FB step can hang at the gate for hours and must
    not stall blog/logs (observed repeatedly since 2026-11-17).
    """
    try:
        r = subprocess.run(cmd, capture_output=True, text=True,
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f"SOFT-FAILED {label} timeout {timeout}s", file=sys.stderr)
        return None
    if r.returncode != 0:
        print(f"SOFT-FAILED {label}\n{r.stdout}\n{r.stderr}", file=sys.stderr)
        return None
    return r.stdout.strip()


def shorten(url):
    pre = os.path.join(OUT, "preshortlink.txt")
    if os.path.exists(pre):
        code = open(pre).read().strip()
        if code.startswith("https://"):
            return code
        if code:
            return f"https://s.peka.ai.id/{code}"
    req = urllib.request.Request(
        "http://127.0.0.1:8095/api/shorten",
        data=json.dumps({"url": url}).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except Exception as e:
        print(f"SHORTEN FAILED: {e} -- STOPPING, nothing posted", file=sys.stderr)
        sys.exit(2)
    code = data.get("code") or data.get("short") or ""
    if not code:
        print(f"SHORTEN FAILED: no code in {data} -- STOPPING", file=sys.stderr)
        sys.exit(2)
    return f"https://s.peka.ai.id/{code}"


def main():
    short = shorten(OFFICIAL)
    print(f"shortlink: {short}")
    comment = open(f"{OUT}/comment-link.txt").read().replace("__SHORTLINK__", short)
    open(f"{OUT}/comment-final.txt", "w").write(comment)

    threads_cap = open(f"{OUT}/caption-threads.txt").read().strip()
    ig_cap = open(f"{OUT}/caption-reel-ig.txt").read().strip()
    fb_cap = open(f"{OUT}/caption-reel-fb.txt").read().strip()

    # Threads carousel — skipped with --no-threads (worker sessions
    # cannot post Threads media; posted from the main chat session
    # instead). A failed publish without the flag is soft: record
    # PENDING and continue, never kill IG/blog/logs.
    t_link = ""
    if NO_THREADS:
        print("threads: SKIPPED (--no-threads, staged for main-chat post)")
    else:
        # Threads media check rejects edition-root files but accepts a
        # threads-carousel/ subfolder (observed 2026-12-08); prefer it.
        t_dir = f"{OUT}/threads-carousel" if os.path.isdir(
            f"{OUT}/threads-carousel") else OUT
        t_out = run_soft([
            "/opt/hatch/bin/threads-cli", "publish-post",
            "--account-id", "17841417164011141",
            "--media-item", f'{{"file":"{t_dir}/bansos-01.png"}}',
            "--media-item", f'{{"file":"{t_dir}/bansos-02.png"}}',
            "--media-item", f'{{"file":"{t_dir}/bansos-03.png"}}',
            "--text", threads_cap,
        ], "THREADS_PUBLISH", timeout=900)
        if t_out:
            try:
                t_id = json.loads(t_out)["post_id"]
                t_url = run_soft([
                    "/opt/hatch/bin/threads-cli", "post",
                    "--account-id", "17841417164011141", "--post-id", t_id,
                ], "THREADS_RESOLVE")
                t_link = json.loads(t_url)["posts"][0]["url"] if t_url else ""
            except (ValueError, KeyError, IndexError, TypeError):
                t_link = ""
        if t_link:
            print(f"threads: {t_link}")
        else:
            print("threads: FAILED in worker, PENDING re-run dari chat utama",
                  file=sys.stderr)

    # IG reel
    ig_out = run([
        "/opt/hatch/bin/instagram-cli", "post-feed",
        "--account-id", "17841426380826261",
        "--file", f"{OUT}/bansos-reel.mp4",
        "--cover", f"{OUT}/bansos-reel-cover.jpg",
        "--caption", ig_cap,
    ])
    ig_media = json.loads(ig_out).get("media_fbid", "")
    print(f"instagram media: {ig_media} (shortcode not returned by CLI)")

    # FB reel — soft-fail: the Page gate (HTTP 403 since 17 Nov) must
    # never kill the rest of the edition (blog, logs).
    fb_link = ""
    fb_post_id = ""
    fb_out = run_soft([
        "/opt/hatch/bin/facebook-cli", "pages", "posts", "create",
        "--page-id", "1399217353266190", "--privacy", "PUBLIC",
        "--text", fb_cap, "--file", f"{OUT}/bansos-reel.mp4",
    ], "FB_REEL", timeout=300)
    if fb_out:
        try:
            fb = json.loads(fb_out)
            fb_link = fb.get("post_url", "")
            fb_post_id = fb.get("post_id", "")
        except ValueError:
            pass
    print(f"facebook: {fb_link or 'FAILED (gate 403, tidak tayang, tanpa retry)'}")

    # No shortlink comment is posted anywhere (no-link rule, 31 Okt
    # 2026): the shortlink is printed on the last slide and in the
    # reel's closing scene; comment-final.txt stays as a file record.
    print("no link comment posted (no-link rule)")

    # Blog + images
    for i in range(1, 4):
        dst = f"{SLUG}.png" if i == 1 else f"{SLUG}-{i}.png"
        shutil.copy(f"{OUT}/bansos-0{i}.png", f"{PC}/images/{dst}")
    blog = json.load(open(f"{OUT}/blog-draft.json"))
    blog["links"] = {"threads": t_link, "facebook": fb_link, "instagram": ""}
    json.dump(blog, open(f"{PC}/blog/{SLUG}.json", "w"), indent=2, ensure_ascii=False)
    print(f"blog: https://blog.peka.ai.id/p/{SLUG}")

    with open(f"{PC}/bansos/posted.log", "a") as f:
        f.write(f"{DATE}|bansos|{SLUG}|{short}\n")
    with open(f"{PC}/posted.log", "a") as f:
        f.write(f"{DATE} 19:00|bansos|{SLUG}\n")
    threads_line = t_link if t_link else "PENDING re-run dari chat utama (Threads hanya diposting dari sesi chat)"
    with open(f"{OUT}/post-log.txt", "w") as f:
        f.write(f"threads: {threads_line}\ninstagram media: {ig_media}\nfacebook: {fb_link}\nshortlink: {short}\nblog: https://blog.peka.ai.id/p/{SLUG}\n")
    print("DONE")


if __name__ == "__main__":
    main()
