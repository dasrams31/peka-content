import json, secrets, sqlite3, string
from pathlib import Path
DB = "/home/hatch/workspace/peka-shortlink/data/shortlink.db"
OUT = Path("/home/hatch/workspace/peka-content/special/out/2026-12-31-tutup-tahun")
BLOG_LONG = "https://blog.peka.ai.id/p/2026-dalam-angka-spill-70-prompt-46-linimasa-p97"
ALPHABET = string.ascii_letters + string.digits
conn = sqlite3.connect(DB)
cur = conn.cursor()
def make_code(target):
    cur.execute("SELECT code FROM links WHERE target_url=? AND user_id=1 AND is_active=1 ORDER BY id LIMIT 1", (target,))
    row = cur.fetchone()
    if row:
        return row[0]
    for _ in range(20):
        code = "".join(secrets.choice(ALPHABET) for _ in range(6))
        cur.execute("SELECT 1 FROM links WHERE code=?", (code,))
        if cur.fetchone() is None:
            break
    cur.execute("INSERT INTO links (user_id, ip_hash, code, target_url, is_active, clicks) VALUES (1,'12ca17b49af2289436f303e0166030a2',?,?,1,0)", (code, target))
    conn.commit()
    return code
data = {"blog": f"https://s.peka.ai.id/{make_code(BLOG_LONG)}", "blog_long": BLOG_LONG}
(OUT / "shortlinks.json").write_text(json.dumps(data, indent=1) + "\n")
print(json.dumps(data, indent=1))
