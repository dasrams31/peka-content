#!/usr/bin/env python3
"""Create admin-owned shortlinks for SPILL #52 (OPENCODE) in s.peka.ai.id DB."""
import json
import secrets
import sqlite3
import string

DB = "/home/hatch/workspace/peka-shortlink/data/shortlink.db"
OUT = "/home/hatch/workspace/peka-content/spill/out/2026-12-12/shortlinks.json"

REPOS = [
    "agent-sh/agentsys",
    "mohak34/opencode-notifier",
    "ianjwhite99/opencode-with-claude",
    "shekohex/opencode-pty",
    "ZaxbyHub/opencode-swarm",
]

ALPHABET = string.ascii_letters + string.digits

conn = sqlite3.connect(DB)
cur = conn.cursor()
existing = {row[0] for row in cur.execute("SELECT code FROM links")}
mapping = {}
for repo in REPOS:
    url = f"https://github.com/{repo}"
    row = cur.execute(
        "SELECT code FROM links WHERE target_url = ? AND user_id = 1", (url,)
    ).fetchone()
    if row:
        code = row[0]
    else:
        while True:
            code = "".join(secrets.choice(ALPHABET) for _ in range(6))
            if code not in existing:
                break
        cur.execute(
            "INSERT INTO links (user_id, ip_hash, code, target_url, title, is_active, clicks) "
            "VALUES (1, '12ca17b49af2289436f303e0166030a2', ?, ?, ?, 1, 0)",
            (code, url, repo),
        )
        existing.add(code)
    mapping[url] = f"https://s.peka.ai.id/{code}"
conn.commit()
conn.close()

with open(OUT, "w") as f:
    json.dump(mapping, f, indent=1, ensure_ascii=False)
print(json.dumps(mapping, indent=1, ensure_ascii=False))
