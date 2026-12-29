#!/usr/bin/env python3
"""Blog payload for SPILL KHUSUS SKRIPSI 2026-12-29. BUILD ONLY.

Writes blog-payload.json + blog.md inside the edition folder. It does NOT
publish and does NOT copy anything into the blog repo; the main agent
publishes after platform links exist (fill links.threads/facebook/
instagram first, then copy carousel slides to the blog images dir using
the names in payload["images"]).
"""
import json, os

OUT = "/home/hatch/workspace/peka-content/spill/out/2026-12-29-skripsi"
SLUG = "spill-repo-skill-skripsi-khusus-2026-12-29"
repos = json.load(open(f"{OUT}/repos.json"))


def read(n):
    p = f"{OUT}/{n}"
    return open(p).read().strip() if os.path.exists(p) else ""


links = {"threads": read("threads-url.txt"), "facebook": read("facebook-url.txt"),
         "instagram": read("instagram-url.txt")}

parts = [
    "<p>SPILL REPO edisi khusus hari ini temanya skripsi. Bab I sampai V, lima repo "
    "skill gratis, dan benang merahnya satu: sitasinya dicek, bukan dikarang. Tiga "
    "repo pertama bahasa Indonesia dan memang dibuat buat mahasiswa sini, dari outline "
    "dan draft per bab, latian sidang jadi dosen penguji, sampai cek DOI dan retraction "
    "asli. Dua sisanya global: literature review dengan log pencarian terverifikasi, "
    "dan olah data statistik buat Bab IV. Data star, fork, bahasa, lisensi, dan update "
    "terakhir di bawah ini dicek dari GitHub pada 29 Desember 2026. Catatan jujur di "
    "depan: tiga repo Indonesia ini masih kecil star-nya, jadi baca dulu isi skill-nya "
    "sebelum percaya penuh, dan satu repo di edisi ini lisensinya tidak jelas.</p>"
]
for r in repos:
    code = r["shortlink"].rsplit("/", 1)[-1]
    parts.append(f"<h3>{r['name']}</h3>")
    parts.append(f"<p>{r['desc']}</p>")
    parts.append(f"<p>{r['blog_extra']}</p>")
    parts.append(f"<p>Perintah pasangnya ada di slide dan video edisi ini: <code>{r['install']}</code></p>")
    parts.append(f'<p>Link repo: <a href="{r["shortlink"]}">s.peka.ai.id/{code}</a></p>')
    spek = [f"{r['stars']} star"]
    if r.get("forks") is not None:
        spek.append(f"{r['forks']} fork")
    if r.get("lang"):
        spek.append(f"bahasa utama {r['lang']}")
    spek.append(f"lisensi {r['lic']}")
    spek.append(f"update terakhir {r['pushed']}")
    parts.append(f"<p>SPEK: {'. '.join(spek)}.</p>")
    parts.append(f"<p>Cocok buat: {r['cocok']}</p>")

parts.append(
    "<p>Urutan coba yang masuk akal buat satu skripsi utuh: kunci outline dan bahan "
    "bukti dulu pakai academic-writing-skills, bangun Bab II dari paper yang benar "
    "benar kamu buka pakai astronot atau literature-review dari research-agent-skills, "
    "cek DOI dan daftar pustaka pakai writie, olah data Bab IV pakai data-analysis, "
    "terakhir latian sidang pakai astronot sesudah naskah stabil. Skill-nya membantu "
    "proses, penilaian tetap di tanganmu dan dosen pembimbing, dan format akhir tetap "
    "ikut pedoman kampusmu.</p>"
)
parts.append(
    "<p>Itu lima repo skill skripsi edisi khusus hari ini. Malam ini jam 21:30 WIB "
    "SPILL REPO lanjut seperti biasa, giliran Antigravity. Semua skill dan repo yang "
    "pernah tayang di seri ini bisa kamu cari lagi di tools.peka.ai.id. Follow "
    "@peka.ai.id kalau kontennya kepakai, biar edisi berikutnya nggak kelewat.</p>"
)

post = {
    "slug": SLUG,
    "title": "Spill Repo Skill Skripsi Edisi Khusus: Bab I sampai V, sitasi dicek bukan dikarang",
    "date": "2026-12-29",
    "datetime": "2026-12-29 10:30",
    "excerpt": "Lima repo skill gratis buat skripsi: academic-writing-skills buat Bab I sampai V, astronot buat latian sidang, writie cek DOI, research-agent-skills buat literature review, dan agent-research-skills buat olah data.",
    "image": SLUG + ".png",
    "images": [SLUG + ".png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": "\n".join(parts),
    "tags": ["AI Agent", "Skripsi"],
    "links": links,
}
blob = json.dumps(post, ensure_ascii=False)
assert "\u2014" not in blob and "\u2013" not in blob
assert "github.com" not in post["body_html"], "blog body must use shortlinks only"
json.dump(post, open(f"{OUT}/blog-payload.json", "w"), ensure_ascii=False, indent=1)

md = [f"# {post['title']}", "", post["excerpt"], ""]
for r in repos:
    md += [f"## {r['name']}", "", r["desc"], "", r["blog_extra"], "",
           f"Link repo: {r['shortlink']}", "", f"Cocok buat: {r['cocok']}", ""]
open(f"{OUT}/blog.md", "w").write("\n".join(md))
words = len(post["body_html"].split())
print("blog payload ok, words~", words, "links", links)
