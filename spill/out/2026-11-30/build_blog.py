#!/usr/bin/env python3
"""Build the long-form blog JSON for SPILL #41 ANTIGRAVITY (2026-11-30)."""
import json
import shutil
import os

BLOG_DIR = "/home/hatch/workspace/peka-content/blog"
IMG_DIR = "/home/hatch/workspace/peka-content/images"
OUT = "/home/hatch/workspace/peka-content/spill/out/2026-11-30"
SLUG = "spill-repo-skill-antigravity-edisi-41"

THREADS = open(os.path.join(OUT, "threads-url.txt")).read().strip()
IG = open(os.path.join(OUT, "instagram-url.txt")).read().strip() if os.path.exists(os.path.join(OUT, "instagram-url.txt")) else ""

BODY = """
<p>Edisi ke-41 SPILL REPO balik lagi, kali ini giliran ANTIGRAVITY. Google Antigravity makin ramai dipakai sebagai IDE agent, dan edisi ini ada 5 repo GitHub berisi skill siap pakai buat bikin agent Antigravity kamu kerja lebih rapi, lebih pinter riset, sampai bisa bikin plugin sendiri, semuanya segar dan belum pernah tayang di edisi SPILL sebelumnya.</p>
<p>Semua repo di bawah ini sudah diverifikasi langsung dari GitHub API hari ini, 30 November 2026. Link tiap repo sudah dipendekkan lewat s.peka.ai.id, dan semua repo juga sudah ditambahkan ke katalog di tools.peka.ai.id supaya gampang dicari lagi nanti.</p>
<h3>1. vudovn/ag-kit</h3>
<p>Link: <a href="https://s.peka.ai.id/EHglIl">https://s.peka.ai.id/EHglIl</a></p>
<p>AG Kit itu paket lengkap buat engineering agent di Google Antigravity, isinya rules, skill, agent spesialis, workflow, memori, sampai pengaman bawaan. Sekali pasang, kamu dapat 20 agent spesialis, 47 skill, dan 13 workflow yang saling nyambung, jadi agent kamu nggak cuma bisa ngoding tapi juga ngatur tugas dan ngecek hasil kerjanya sendiri. Ada memory persisten biar konteks project nggak hilang tiap sesi, plus hook pengaman yang ngeblok perintah berbahaya kayak hapus file sistem. Cara pakainya gampang: pasang paketnya, terus agent Antigravity kamu langsung kerja pakai kontrak workspace yang rapi, dengan routing cerdas yang milihin agent spesialis sesuai tugas. Ini repo paling besar di edisi ini, dan update terakhirnya hari ini juga.</p>
<p><strong>SPEK:</strong> 8247 star di GitHub, bahasa utama TypeScript, lisensi MIT, update terakhir 2026-11-30.</p>
<p><strong>Cocok buat:</strong> Kamu yang pakai Antigravity dan mau agent kamu kerja rapi kayak tim engineering beneran, bukan asal nebak.</p>
<h3>2. google-deepmind/science-skills</h3>
<p>Link: <a href="https://s.peka.ai.id/apMdS2">https://s.peka.ai.id/apMdS2</a></p>
<p>Science Skills itu 40 skill riset sains resmi dari Google DeepMind buat agent AI, dibikin supaya workflow riset ilmiah jalan lebih cepat dan lebih hemat token. Skill-nya ngajarin agent cara nyari literatur, ngecek sumber, sampai nyusun temuan jadi jawaban yang bisa dicek ulang. Semuanya open source dan dirancang buat kerja bareng Antigravity, jadi kamu tinggal pasang terus panggil skill yang sesuai topik riset kamu. Bedanya sama skill riset generik: skill ini datang dari tim yang bikin modelnya, dan strukturnya rapi buat grounding yang lebih kuat. Hasilnya agent kamu nggak cuma jawab dari hafalan, tapi riset beneran pakai sumber yang jelas. Ini repo paling resmi di edisi ini.</p>
<p><strong>SPEK:</strong> 3559 star di GitHub, bahasa utama Python, lisensi Apache-2.0, update terakhir 2026-11-30.</p>
<p><strong>Cocok buat:</strong> Kamu yang riset sains atau skripsi dan mau agent yang jawabannya pakai sumber, bukan asal karang.</p>
<h3>3. omer-metin/skills-for-antigravity</h3>
<p>Link: <a href="https://s.peka.ai.id/U8qbNh">https://s.peka.ai.id/U8qbNh</a></p>
<p>Skills for Antigravity itu koleksi 462+ skill siap pakai buat Antigravity, dari development, AI, sampai bisnis dan game dev. Tiap skill isinya pengetahuan spesialis yang bikin agent kamu langsung ngerti konteks bidangnya, nggak perlu dijelasin dari nol tiap kali. Cara pakainya simpel banget: salin skill yang kamu butuhin ke folder skill Antigravity, global atau per project, terus agent kamu bisa langsung bacain. Koleksinya gede banget, jadi hampir semua kebutuhan ada: React, Python, Docker, marketing, sampai biotech. Skill-nya dikonversi dari dataset skill production-grade dan dirapiin formatnya, jadi tinggal pakai. Hasilnya agent kamu kerja kayak dibantuin ahli di bidangnya, bukan generalis yang nebak-nebak.</p>
<p><strong>SPEK:</strong> 242 star di GitHub, bahasa utama Python, lisensi Apache-2.0, update terakhir 2026-11-30.</p>
<p><strong>Cocok buat:</strong> Kamu yang mau Antigravity kamu langsung jago di banyak bidang tanpa setup ribet.</p>
<h3>4. RobinaMirbahar/My-antigravity-research-skills</h3>
<p>Link: <a href="https://s.peka.ai.id/CwxAnf">https://s.peka.ai.id/CwxAnf</a></p>
<p>My Antigravity Research Skills itu plugin riset dari Google Developer Expert, isinya 8 skill riset yang dibuka bertahap sesuai kebutuhan. Skill-nya ngajarin agent cara baca paper, ngecek angka statistik, sampai verifikasi DOI biar kutipannya beneran ada. Ada juga server MCP yang ngecek klaim ilmiah secara otomatis, plus simulator paper interaktif yang bisa dibuka di browser. Cara pakainya: pasang plugin-nya di Antigravity, terus kasih paper atau tabel benchmark ke agent kamu, dan biarin dia ngecek tiap angka sebelum nyimpulin. Ini repo paling teliti di edisi ini, karena tiap klaim dicek, bukan cuma diringkas. Hasilnya riset kamu lebih bisa dipertanggungjawabkan, karena tiap angka sudah dicek, bukan sekadar diringkas.</p>
<p><strong>SPEK:</strong> 3 star di GitHub, bahasa utama Python, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang sering kerja sama paper ilmiah dan mau agent yang ngecek datanya, bukan cuma ngeringkas.</p>
<h3>5. RobinaMirbahar/antigravity-science-plugin-cookbook</h3>
<p>Link: <a href="https://s.peka.ai.id/HXWV6e">https://s.peka.ai.id/HXWV6e</a></p>
<p>Antigravity Science Plugin Cookbook itu buku resep buat kamu yang mau bikin plugin Antigravity sendiri, khususnya buat dunia sains. Isinya contoh dan panduan lengkap: cara nulis skill PEP 723, lifecycle hook, sampai sidecar 3D Mol* buat nampilin molekul. Tiap contoh dijelasin langkah demi langkah, jadi kamu bisa ngikutin sambil ngebangun plugin kamu sendiri. Repo ini juga nunjukin cara plugin Science Skills dari DeepMind disusun, jadi kamu belajar dari contoh yang sudah jalan. Repo ini masih baru dan belum banyak yang tahu, tapi isinya langsung praktik. Hasilnya kamu nggak cuma pakai plugin orang lain, tapi bisa bikin plugin sendiri yang kepakai di Antigravity.</p>
<p><strong>SPEK:</strong> 0 star di GitHub, bahasa utama HTML, lisensi MIT, update terakhir 2026-11-17.</p>
<p><strong>Cocok buat:</strong> Kamu yang mau naik level dari pemakai plugin jadi pembuat plugin Antigravity.</p>
<p>Itu dia 5 repo skill Antigravity edisi #41. Kalau kamu pakai Antigravity tiap hari, ag-kit dan koleksi 462+ skill dari omer-metin yang paling langsung kepakai: satu bikin kerja agent disiplin kayak tim engineering, satu lagi bikin agent kamu langsung jago di banyak bidang. Edisi besok, #42, giliran CLAUDE jam 21:30 WIB, dan semua skill di seri ini bisa kamu cari lagi di tools.peka.ai.id.</p>
""".strip()

post = {
    "slug": SLUG,
    "title": "Spill Repo Skill Antigravity Edisi #41: 47 Skill, 40 Skill Sains DeepMind, dan 462+ Skill buat Antigravity",
    "date": "2026-11-30",
    "datetime": "2026-11-30 21:30",
    "excerpt": "Lima repo skill Antigravity: ag-kit dengan 47 skill dan 20 agent spesialis, 40 skill riset sains resmi dari Google DeepMind, koleksi 462+ skill, plugin riset 8 skill, plus cookbook buat bikin plugin sendiri.",
    "image": SLUG + ".png",
    "images": [SLUG + ".png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": BODY,
    "tags": ["AI Agent", "Antigravity"],
    "links": {"threads": THREADS, "facebook": "", "instagram": IG},
}

blob = json.dumps(post, ensure_ascii=False)
assert "\u2014" not in blob and "\u2013" not in blob, "dash terlarang ditemukan"
with open(os.path.join(BLOG_DIR, SLUG + ".json"), "w") as fh:
    json.dump(post, fh, ensure_ascii=False, indent=2)

for i in range(1, 9):
    src = os.path.join(OUT, "carousel", f"repo-0{i}.png")
    dst = os.path.join(IMG_DIR, SLUG + (".png" if i == 1 else f"-{i}.png"))
    shutil.copy(src, dst)
print("blog written:", SLUG, "| body words ~", len(BODY.split()))
print("images copied: 8 | threads:", THREADS, "| ig:", IG or "(kosong)")
