#!/usr/bin/env python3
"""Create admin-owned shortlinks for the AI Pekan Ini #05 edition
(Nano Banana 3 buat foto produk). Direct DB insert into s.peka.ai.id
links table, user_id 1 (admin).
"""
import json
import secrets
import sqlite3
import string
from pathlib import Path

DB = "/home/hatch/workspace/peka-shortlink/data/shortlink.db"
OUT = Path("/home/hatch/workspace/peka-content/weekly-ai/out/2026-12-13-nano-banana-3-foto-produk")
TARGETS = {
    "blog": "https://blog.peka.ai.id/p/ai-pekan-ini-nano-banana-3-foto-produk",
    "source": "https://gemini.google.com",
    "nb3": "https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/",
    "help": "https://support.google.com/gemini/answer/14286560",
}
ALPHABET = string.ascii_letters + string.digits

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
for name, target in TARGETS.items():
    code = make_code(target)
    data[name] = f"https://s.peka.ai.id/{code}"
    data[name + "_long"] = target

(OUT / "shortlinks.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(data, indent=1, ensure_ascii=False))
