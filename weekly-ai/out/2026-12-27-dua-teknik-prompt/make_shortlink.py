#!/usr/bin/env python3
import json, secrets, sqlite3, string
from pathlib import Path
DB="/home/hatch/workspace/peka-shortlink/data/shortlink.db"
OUT=Path("/home/hatch/workspace/peka-content/weekly-ai/out/2026-12-27-dua-teknik-prompt")
TARGETS={
 "blog":"https://blog.peka.ai.id/p/ai-pekan-ini-dua-teknik-prompt",
 "anthropic":"https://www.anthropic.com/news/prompt-engineering-for-business-performance",
 "openai":"https://platform.openai.com/docs/guides/gpt-best-practices",
}
ALPHABET=string.ascii_letters+string.digits
conn=sqlite3.connect(DB); cur=conn.cursor()
def make(target):
 for _ in range(20):
  code="".join(secrets.choice(ALPHABET) for _ in range(6))
  cur.execute("SELECT 1 FROM links WHERE code=?", (code,))
  if cur.fetchone() is None: break
 cur.execute("INSERT INTO links (user_id, ip_hash, code, target_url, is_active, clicks) VALUES (1,'12ca17b49af2289436f303e0166030a2',?,?,1,0)",(code,target))
 conn.commit(); return code
data={}
for n,t in TARGETS.items():
 c=make(t); data[n]=f"https://s.peka.ai.id/{c}"; data[n+"_long"]=t
(OUT/"shortlinks.json").write_text(json.dumps(data,indent=1)+"\n")
print(json.dumps(data,indent=1))
