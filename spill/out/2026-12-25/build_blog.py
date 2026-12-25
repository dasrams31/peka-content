import json, os, shutil
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-25"; SLUG="spill-repo-skill-antigravity-edisi-65"
repos=json.load(open(f"{OUT}/repos.json"))
def read(n):
    p=f"{OUT}/{n}"; return open(p).read().strip() if os.path.exists(p) else ""
links={"threads":read("threads-url.txt"),"facebook":read("facebook-url.txt"),"instagram":read("instagram-url.txt")}
parts=["<p>SPILL REPO edisi #65 giliran Antigravity. Lima repo malam ini bukan lima koleksi skill murni, tapi lima repo Antigravity paling relevan yang segar dan belum pernah tayang, dengan pain yang sama: kuota model bawaan habis di tengah kerja, agent langsung ngoding tanpa rencana, dan hasil kerjanya belum tentu bener. Ada plugin bawa model sendiri, alat spesifikasi sebelum ngoding, putaran review, delegasi ke Codex lokal, dan daftar kurasi plugin. Data star, fork, bahasa, lisensi, dan update terakhir di bawah ini dicek dari GitHub API malam ini.</p>"]
for r in repos:
    code=r["shortlink"].rsplit("/",1)[-1]
    parts.append(f"<h3>{r['name']}</h3>"); parts.append(f"<p>{r['desc']}</p>"); parts.append(f"<p>{r['blog_extra']}</p>")
    parts.append(f'<p>Link repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    parts.append(f"<p>SPEK: {r['stars']} star. {r['forks']} fork. bahasa utama {r['lang']}. lisensi {r['lic']}. update terakhir {r['pushed']}.</p>")
    parts.append(f"<p>Cocok buat: {r['cocok']}</p>")
parts.append("<p>Itu lima repo Antigravity edisi #65. Besok edisi #66 giliran Claude, jam 21:30 WIB seperti biasa. Semua skill dan repo yang pernah tayang di seri ini bisa kamu cari lagi di tools.peka.ai.id. Follow @peka.ai.id kalau kontennya kepakai, biar edisi besok nggak kelewat.</p>")
post={"slug":SLUG,"title":"Spill Repo Skill Antigravity Edisi #65: kuota habis tetap jalan, plus rencana sebelum ngoding","date":"2026-12-25","datetime":"2026-12-25 21:30","excerpt":"Lima repo Antigravity segar: agy-byom bawa model sendiri, Spectra buat spesifikasi, titstack putaran review, delegasi Codex lokal, dan daftar kurasi plugin.","image":SLUG+".png","images":[SLUG+".png"]+[f"{SLUG}-{i}.png" for i in range(2,9)],"body_html":"\n".join(parts),"tags":["AI Agent","Antigravity"],"links":links}
blob=json.dumps(post,ensure_ascii=False); assert "\u2014" not in blob and "\u2013" not in blob and "github.com" not in post["body_html"]
json.dump(post,open(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json","w"),ensure_ascii=False,indent=1)
for i in range(1,9):
    dst=f"/home/hatch/workspace/peka-content/images/{SLUG}.png" if i==1 else f"/home/hatch/workspace/peka-content/images/{SLUG}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png",dst)
print("blog ok",links)
