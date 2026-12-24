#!/usr/bin/env python3
import json, os, shutil, sys
OUT = "/home/hatch/workspace/peka-content/spill/out/2026-12-24"
SLUG = "spill-repo-skill-opencode-edisi-64"
repos = json.load(open(f"{OUT}/repos.json"))
def read(name):
    p = f"{OUT}/{name}"
    return open(p).read().strip() if os.path.exists(p) else ""
links = {"threads": read("threads-url.txt"), "facebook": read("facebook-url.txt"), "instagram": read("instagram-url.txt")}
parts = ["<p>SPILL REPO edisi #64 giliran OpenCode. Lima repo malam ini bukan lima koleksi skill murni, tapi lima repo OpenCode paling relevan yang segar dan belum pernah tayang, dengan pain yang sama: OpenCode lupa konteks tiap ganti sesi, jawab pakai data lama, dan kuota konteks habis dimakan skill yang nggak kepakai. Ada pencarian web lewat MCP, memori antar sesi, toolkit 31 skill, pembuat skill yang terukur, dan preload skill berbatas token. Data star, fork, bahasa, dan lisensi di bawah ini dicek dari halaman repo GitHub malam ini. GitHub API lagi kena rate limit pas edisi ini disusun, jadi tanggal update terakhir yang belum terverifikasi ditulis apa adanya, nggak dikarang.</p>"]
for r in repos:
    code = r["shortlink"].rsplit("/", 1)[-1]
    pushed = r["pushed"] if r["pushed"] else "belum terverifikasi malam ini"
    stars = f"{r['stars']:,}".replace(",", ".")
    forks = f"{r['forks']:,}".replace(",", ".")
    parts.append(f"<h3>{r['name']}</h3>")
    parts.append(f"<p>{r['desc']}</p>")
    parts.append(f"<p>{r['blog_extra']}</p>")
    parts.append(f'<p>Link repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    parts.append(f"<p>SPEK: {stars} star. {forks} fork. bahasa utama {r['lang']}. lisensi {r['lic']}. update terakhir {pushed}.</p>")
    parts.append(f"<p>Cocok buat: {r['cocok']}</p>")
parts.append("<p>Itu lima repo OpenCode edisi #64. Besok edisi #65 giliran Antigravity, jam 21:30 WIB seperti biasa. Semua skill dan repo yang pernah tayang di seri ini bisa kamu cari lagi di tools.peka.ai.id. Follow @peka.ai.id kalau kontennya kepakai, biar edisi besok nggak kelewat.</p>")
post = {
 "slug": SLUG,
 "title": "Spill Repo Skill OpenCode Edisi #64: OpenCode nggak lupa konteks lagi, plus pencarian web dan 31 skill",
 "date": "2026-12-24", "datetime": "2026-12-24 21:30",
 "excerpt": "Lima repo OpenCode segar: Exa MCP Server buat pencarian web, memori antar sesi, toolkit 31 skill, pembuat skill 14 tool, dan preload skill berbatas token.",
 "image": SLUG + ".png",
 "images": [SLUG + ".png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
 "body_html": "\n".join(parts),
 "tags": ["AI Agent", "OpenCode"],
 "links": links,
}
blob = json.dumps(post, ensure_ascii=False)
assert "\u2014" not in blob and "\u2013" not in blob
assert "github.com" not in post["body_html"]
json.dump(post, open(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json", "w"), ensure_ascii=False, indent=1)
for i in range(1, 9):
    dst = f"/home/hatch/workspace/peka-content/images/{SLUG}.png" if i == 1 else f"/home/hatch/workspace/peka-content/images/{SLUG}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png", dst)
print("blog ok", links)
