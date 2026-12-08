#!/usr/bin/env python3
"""Create admin-owned shortlinks for SPILL #49 (Antigravity, 2026-12-08).
Direct DB insert into s.peka.ai.id links table, user_id 1 (admin).
"""
import json
import secrets
import sqlite3
import string
from pathlib import Path

DB = "/home/hatch/workspace/peka-shortlink/data/shortlink.db"
OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-08")
ALPHABET = string.ascii_letters + string.digits

REPOS = [
    "Bhanunamikaze/Agentic-SEO-Skill",
    "zou172866/Antigravity-agy-dart",
    "Anarcadia/chuanban-antigravity-theme-patch",
    "0x0funky/agent-sprite-forge",
    "TheAutomatic/antigravity-context-autofix",
]

conn = sqlite3.connect(DB)
cur = conn.cursor()

def make_code(target):
    for _ in range(20):
        code = "".join(secrets.choice(ALPHABET) for _ in range(6))
        cur.execute("SELECT 1 FROM links WHERE code = ?", (code,))
        if cur.fetchone() is None:
            break
    else:
        raise SystemExit("could not find a unique code")
    cur.execute(
        "INSERT INTO links (user_id, ip_hash, code, target_url, is_active, clicks)"
        " VALUES (1, '12ca17b49af2289436f303e0166030a2', ?, ?, 1, 0)",
        (code, target),
    )
    conn.commit()
    return code

data = {}
for repo in REPOS:
    long_url = f"https://github.com/{repo}"
    code = make_code(long_url)
    data[long_url] = f"https://s.peka.ai.id/{code}"
    print(repo, "->", data[long_url])

(OUT / "shortlinks.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
print("saved", OUT / "shortlinks.json")
