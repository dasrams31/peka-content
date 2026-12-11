#!/usr/bin/env python3
"""Post BLUEPRINT #04 (open-webui/open-webui).

Order: Threads carousel -> IG reel -> FB reel. Idempotent via
post-done.txt markers; a re-run never re-posts a step already marked.
If a publish command times out at the approval gate, verify LIVE
(profile-threads / IG posts / FB page posts list) before concluding:
a timed-out command may still have posted. Never blind-retry.
FB: one attempt only; on failure/hang + live check empty, write
FB_HELD and stop (the FB write gate has failed since 17 Nov 2026).

Usage: python3 post_blueprint04.py
Run from a session where the approval card surfaces. Writes
post-status.json at the end.
"""
import json
import subprocess
import sys
from pathlib import Path

OUT = Path("/home/hatch/workspace/peka-content/blueprint/out/2026-12-11-open-webui")
CAROUSEL = OUT / "carousel"
SLIDES = [CAROUSEL / f"blueprint-0{i}.png" for i in range(1, 6)]
REEL = OUT / "blueprint-reel.mp4"
COVER = OUT / "blueprint-reel-cover.jpg"
DONE_FILE = OUT / "post-done.txt"
STATUS_FILE = OUT / "post-status.json"
THR = "17841417164011141"
IG = "17841426380826261"
FB = "1399217353266190"
HOOK = "Disukai 160 ribu orang"


def done_markers():
    if DONE_FILE.exists():
        return set(DONE_FILE.read_text().splitlines())
    return set()


def log(line):
    with DONE_FILE.open("a") as f:
        f.write(line + "\n")
    print(line, flush=True)


def done_has(prefix):
    return any(m.startswith(prefix) for m in done_markers())


def done_value(prefix):
    for m in done_markers():
        if m.startswith(prefix):
            return m.split(" ", 1)[1] if " " in m else ""
    return ""


def run(cmd, label, timeout=300):
    print(f">>> {label} (timeout {timeout}s)", flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        print(f"TIMEOUT {label} after {timeout}s", flush=True)
        return None
    if r.returncode != 0:
        print(f"FAILED {label}\nSTDOUT: {r.stdout}\nSTDERR: {r.stderr}",
              file=sys.stderr, flush=True)
        return None
    print(f"<<< {label} OK: {r.stdout.strip()[:300]}", flush=True)
    return r.stdout.strip()


def read_caption(name):
    return (OUT / name).read_text().strip()


def threads_live_check():
    """Return (url, post_id) of the new carousel if live, else (None, None)."""
    out = run(["/opt/hatch/bin/threads-cli", "profile-threads",
               "--account-id", THR, "--first", "5"], "THREADS_LIVE_CHECK",
              timeout=120)
    if not out:
        return None, None
    try:
        data = json.loads(out)
    except ValueError:
        return None, None
    posts = data.get("posts", data if isinstance(data, list) else [])
    for p in posts:
        text = p.get("text", "") or p.get("caption", "") or ""
        if HOOK in text:
            return p.get("url", ""), str(p.get("id", p.get("post_id", "")))
    return None, None


def ig_live_check():
    """Best-effort: list recent IG media, match the reel by caption hook."""
    out = run(["/opt/hatch/bin/instagram-cli", "posts", "--account-id", IG],
              "IG_LIVE_CHECK", timeout=120)
    if not out:
        return None, None
    if HOOK in out:
        try:
            data = json.loads(out)
            items = data.get("posts", data if isinstance(data, list) else [])
            for it in items:
                cap = it.get("caption", "") or ""
                if HOOK in cap:
                    return it.get("url", ""), str(it.get("id", it.get("media_fbid", "")))
        except ValueError:
            pass
        return "HOOK_FOUND_UNRESOLVED", ""
    return None, None


def fb_live_check():
    """Return True if the new FB post is visible in the recent Page posts."""
    out = run(["/opt/hatch/bin/facebook-cli", "pages", "posts", "list",
               "--page-id", FB, "--limit", "5"], "FB_LIVE_CHECK", timeout=120)
    if not out:
        return False
    return HOOK in out


def main():
    for s in SLIDES:
        assert s.exists(), f"missing slide {s}"
    assert REEL.exists() and COVER.exists(), "missing reel/cover"
    for c in ["caption-threads.txt", "caption-ig.txt", "caption-fb.txt"]:
        assert (OUT / c).exists(), f"missing {c}"
    text = read_caption("caption-threads.txt")
    assert len(text) <= 500, f"Threads caption {len(text)} chars > 500"
    assert "http" not in text, "no link allowed in Threads caption"
    assert text.splitlines()[-1] == "#AI", "closing tag must be #AI"

    status = {
        "edition": 4,
        "episode": "BLUEPRINT edisi 04",
        "repo": "open-webui/open-webui",
        "shortlink": "https://s.peka.ai.id/5eLM8G",
        "music": "Electrodoodle by Kevin MacLeod",
        "status": "PARTIAL",
        "threads": {"status": "PENDING"},
        "instagram": {"status": "PENDING"},
        "facebook": {"status": "PENDING"},
        "tiktok": {"status": "MANUAL_USER", "caption": "caption-tiktok.txt",
                   "reel": "blueprint-reel.mp4"},
    }

    # --- Threads carousel ---
    if done_has("THREADS_ROOT_OK"):
        status["threads"] = {"status": "LIVE",
                             "url": done_value("THREADS_ROOT_OK"),
                             "post_id": done_value("THREADS_ROOT_ID")}
    else:
        cmd = ["/opt/hatch/bin/threads-cli", "publish-post", "--account-id", THR]
        for s in SLIDES:
            cmd += ["--media-item", json.dumps({"file": str(s)})]
        cmd += ["--text", text]
        res = run(cmd, "THREADS_ROOT", timeout=600)
        root_id, root_url = None, None
        if res:
            try:
                root_id = json.loads(res)["post_id"]
            except (ValueError, KeyError):
                pass
            if root_id:
                rout = run(["/opt/hatch/bin/threads-cli", "post",
                            "--account-id", THR, "--post-id", root_id],
                           f"THREADS_RESOLVE {root_id}", timeout=120)
                try:
                    root_url = json.loads(rout)["posts"][0]["url"]
                except (ValueError, KeyError, IndexError, TypeError):
                    root_url = root_id
        if not root_id:
            print("Threads publish returned nothing; verifying live...", flush=True)
            root_url, root_id = threads_live_check()
        if root_id:
            log(f"THREADS_ROOT_OK {root_url or root_id}")
            log(f"THREADS_ROOT_ID {root_id}")
            status["threads"] = {"status": "LIVE", "url": root_url or root_id,
                                 "post_id": root_id}
        else:
            status["threads"] = {"status": "FAILED",
                                 "detail": "publish timed out/failed and live "
                                 "profile-threads check found no new post; "
                                 "no blind retry, retry only from chat"}
            STATUS_FILE.write_text(json.dumps(status, indent=2, ensure_ascii=False))
            print("THREADS NOT LIVE - stopping, no blind retry", flush=True)
            sys.exit(3)

    # --- IG reel ---
    if done_has("IG_OK"):
        status["instagram"] = {"status": "LIVE",
                               "url": done_value("IG_OK"),
                               "media_fbid": done_value("IG_MEDIA")}
    else:
        cmd = ["/opt/hatch/bin/instagram-cli", "post-feed", "--account-id", IG,
               "--file", str(REEL), "--cover", str(COVER),
               "--caption", read_caption("caption-ig.txt")]
        res = run(cmd, "IG_REEL", timeout=300)
        media, ig_url = "", ""
        if res:
            try:
                media = json.loads(res).get("media_fbid", "")
            except ValueError:
                media = ""
            if media:
                uout = run(["/opt/hatch/bin/instagram-cli", "post",
                            "--account-id", IG, "--id", media], "IG_RESOLVE",
                           timeout=120)
                try:
                    ig_url = json.loads(uout).get("url", "")
                except ValueError:
                    ig_url = ""
        if not media:
            print("IG publish returned no media id; verifying live...", flush=True)
            ig_url, media = ig_live_check()
        if media:
            log(f"IG_OK {ig_url or media}")
            log(f"IG_MEDIA {media}")
            status["instagram"] = {"status": "LIVE", "url": ig_url or media,
                                   "media_fbid": media}
        else:
            status["instagram"] = {"status": "FAILED",
                                   "detail": "publish timed out/failed and live "
                                   "IG check found no new reel; no blind retry"}
            STATUS_FILE.write_text(json.dumps(status, indent=2, ensure_ascii=False))
            print("IG NOT LIVE - stopping, no blind retry", flush=True)
            sys.exit(3)

    # --- FB reel (one attempt; gate 403 since 17 Nov 2026) ---
    if done_has("FB_OK"):
        status["facebook"] = {"status": "LIVE", "url": done_value("FB_OK")}
    elif done_has("FB_HELD"):
        status["facebook"] = {"status": "HELD",
                              "detail": "FB_HELD marker from an earlier "
                              "attempt; skipped, no blind retry"}
        print("FB held per FB_HELD marker, skipping", flush=True)
    else:
        cmd = ["/opt/hatch/bin/facebook-cli", "pages", "posts", "create",
               "--page-id", FB, "--text", read_caption("caption-fb.txt"),
               "--privacy", "PUBLIC", "--file", str(REEL)]
        res = run(cmd, "FB_REEL", timeout=300)
        pid, fb_url = "", ""
        if res:
            try:
                data = json.loads(res)
                pid = data.get("post_id", "")
                fb_url = data.get("post_url", "")
            except ValueError:
                pass
            if pid and not fb_url:
                rout = run(["/opt/hatch/bin/facebook-cli", "post", "read",
                            "--post-id", pid], "FB_RESOLVE", timeout=120)
                try:
                    fb_url = json.loads(rout).get("url", "")
                except ValueError:
                    fb_url = ""
        if pid:
            log(f"FB_OK {fb_url or pid}")
            log(f"FB_POST_ID {pid}")
            status["facebook"] = {"status": "LIVE", "url": fb_url or pid,
                                  "post_id": pid}
        else:
            live = fb_live_check()
            if live:
                status["facebook"] = {"status": "LIVE_UNRESOLVED",
                                      "detail": "publish returned nothing but "
                                      "the hook text is visible in recent Page "
                                      "posts; URL not resolved"}
                log("FB_OK LIVE_UNRESOLVED")
            else:
                log("FB_HELD gate-403-or-timeout, live Page posts list shows "
                    "no new post; held for manual retry from chat")
                status["facebook"] = {"status": "FAILED",
                                      "detail": "FB attempt failed/timed out; "
                                      "live Page posts list shows no new post; "
                                      "held, no blind retry"}

    live_all = all(status[k]["status"] == "LIVE"
                   for k in ("threads", "instagram", "facebook"))
    status["status"] = "LIVE" if live_all else "PARTIAL"
    if not live_all:
        status["bookkeeping"] = ("HELD: series.txt NOT bumped, posted.log / "
                                 "repos/posted.log / performance.log NOT "
                                 "appended, channel broadcast NOT sent. Per "
                                 "body step 8-9 these wait until all links verify.")
    STATUS_FILE.write_text(json.dumps(status, indent=2, ensure_ascii=False))
    print(json.dumps(status, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
