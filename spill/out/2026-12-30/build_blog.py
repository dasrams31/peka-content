#!/usr/bin/env python3
import json, os, shutil
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-30"; SLUG="spill-repo-skill-claude-edisi-70"
repos=json.load(open(f"{OUT}/repos.json"))
def read(n):
    p=f"{OUT}/{n}"; return open(p).read().strip() if os.path.exists(p) else ""
links={"threads":read("threads-url.txt"),"facebook":read("facebook-url.txt"),"instagram":read("instagram-url.txt")}
parts=["<p>SPILL REPO edisi #70 giliran Claude. Catatan jujur dulu: lima repo malam ini bukan lima koleksi skill murni, ini repo Claude Code paling relevan buat pain yang paling sering kejadian, kuota habis di tengah sesi tanpa tahu tokennya lari ke mana. Isinya alat lacak token dan biaya, monitor pemakaian dengan peringatan sebelum limit, rotasi akun otomatis saat rate limit, satu layar limit 59 tool lebih, dan pasang Claude Code satu klik sekalian kelola kuota. Data star, fork, bahasa, lisensi, dan update terakhir di bawah ini dicek dari GitHub API malam ini.</p>"]
for r in repos:
    code=r["shortlink"].rsplit("/",1)[-1]
    lang=r["lang"] if r["lang"] else "tidak terisi"
    parts.append(f"<h3>{r['name']}</h3>"); parts.append(f"<p>{r['desc']}</p>"); parts.append(f"<p>{r['blog_extra']}</p>")
    parts.append(f'<p>Link repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    parts.append(f"<p>SPEK: {r['stars']} star. {r['forks']} fork. bahasa utama {lang}. lisensi {r['lic']}. update terakhir {r['pushed']}.</p>")
    parts.append(f"<p>Cocok buat: {r['cocok']}</p>")
parts.append("<p>Itu lima repo Claude edisi #70. Besok edisi #71 giliran Hermes, jam 21:30 WIB seperti biasa. Semua skill dan repo yang pernah tayang di seri ini bisa kamu cari lagi di tools.peka.ai.id. Follow @peka.ai.id kalau kontennya kepakai, biar edisi besok nggak kelewat.</p>")
post={"slug":SLUG,"title":"Spill Repo Skill Claude Edisi #70: kuota Claude Code kelihatan, token lari ke mana ketahuan","date":"2026-12-30","datetime":"2026-12-30 21:30","excerpt":"Lima repo Claude Code segar buat pain kuota: codeburn lacak token 37 tool, monitor pemakaian dengan peringatan limit, claude-swap rotasi akun, token-monitor, dan EchoBird.","image":SLUG+".png","images":[SLUG+".png"]+[f"{SLUG}-{i}.png" for i in range(2,9)],"body_html":"\n".join(parts),"tags":["AI Agent","Claude"],"links":links}
blob=json.dumps(post,ensure_ascii=False); assert "\u2014" not in blob and "\u2013" not in blob and "github.com" not in post["body_html"]
json.dump(post,open(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json","w"),ensure_ascii=False,indent=1)
for i in range(1,9):
    dst=f"/home/hatch/workspace/peka-content/images/{SLUG}.png" if i==1 else f"/home/hatch/workspace/peka-content/images/{SLUG}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png",dst)
print("blog ok",links)
