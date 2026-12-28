import json, os, shutil
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-28"; SLUG="spill-repo-skill-opencode-edisi-68"
repos=json.load(open(f"{OUT}/repos.json"))
def read(n):
    p=f"{OUT}/{n}"; return open(p).read().strip() if os.path.exists(p) else ""
links={"threads":read("threads-url.txt"),"facebook":read("facebook-url.txt"),"instagram":read("instagram-url.txt")}
parts=["<p>SPILL REPO edisi #68 giliran OpenCode. Lima repo malam ini nyentuh pain yang nyambung satu sama lain: kuota habis di tengah sesi tanpa tahu sisa dan kapan resetnya, konteks sesi panjang yang penuh sampai agent lupa keputusan awal, token kebuang buat baca file utuh, catatan Obsidian yang nggak bisa dibaca agent, dan sesi paralel yang cuma bisa dipantau dari laptop. Semuanya repo segar buat OpenCode dan agent sejenisnya, dan data star, fork, bahasa, lisensi, serta update terakhir di bawah ini dicek dari GitHub API malam ini.</p>"]
for r in repos:
    code=r["shortlink"].rsplit("/",1)[-1]
    lang=r["lang"] if r["lang"] else "tidak terisi"
    parts.append(f"<h3>{r['name']}</h3>"); parts.append(f"<p>{r['desc']}</p>"); parts.append(f"<p>{r['blog_extra']}</p>")
    parts.append(f'<p>Link repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    parts.append(f"<p>SPEK: {r['stars']} star. {r['forks']} fork. bahasa utama {lang}. lisensi {r['lic']}. update terakhir {r['pushed']}.</p>")
    parts.append(f"<p>Cocok buat: {r['cocok']}</p>")
parts.append("<p>Itu lima repo OpenCode edisi #68. Besok edisi #69 giliran Antigravity, jam 21:30 WIB seperti biasa. Semua skill dan repo yang pernah tayang di seri ini bisa kamu cari lagi di tools.peka.ai.id. Follow @peka.ai.id kalau kontennya kepakai, biar edisi besok nggak kelewat.</p>")
post={"slug":SLUG,"title":"Spill Repo Skill OpenCode Edisi #68: sisa kuota kelihatan, plus memori konteks","date":"2026-12-28","datetime":"2026-12-28 21:30","excerpt":"Lima repo OpenCode segar: opencode-quota tampilkan rate limit dan timer reset, magic-context memori konteks, jcodemunch-mcp hemat token, obsidian-copilot, dan agent-of-empires.","image":SLUG+".png","images":[SLUG+".png"]+[f"{SLUG}-{i}.png" for i in range(2,9)],"body_html":"\n".join(parts),"tags":["AI Agent","OpenCode"],"links":links}
blob=json.dumps(post,ensure_ascii=False); assert "\u2014" not in blob and "\u2013" not in blob and "github.com" not in post["body_html"]
json.dump(post,open(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json","w"),ensure_ascii=False,indent=1)
for i in range(1,9):
    dst=f"/home/hatch/workspace/peka-content/images/{SLUG}.png" if i==1 else f"/home/hatch/workspace/peka-content/images/{SLUG}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png",dst)
print("blog ok",links)
