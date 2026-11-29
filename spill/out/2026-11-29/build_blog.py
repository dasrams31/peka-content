#!/usr/bin/env python3
"""Build the long-form blog JSON for SPILL #40 OPENCODE (2026-11-29, LIBUR blog-only)."""
import json
import shutil
import os

BLOG_DIR = "/home/hatch/workspace/peka-content/blog"
IMG_DIR = "/home/hatch/workspace/peka-content/images"
OUT = "/home/hatch/workspace/peka-content/spill/out/2026-11-29"
SLUG = "spill-repo-skill-opencode-edisi-40"

BODY = """
<p>Edisi ke-40 SPILL REPO balik lagi, kali ini giliran OPENCODE. OpenCode makin ramai dipakai sebagai agent coding open source, dan edisi ini ada 5 repo GitHub berisi skill siap pakai buat bikin agent kamu kerja lebih disiplin, lebih hemat, dan lebih ngerti tugasnya, semuanya segar dan belum pernah tayang di edisi SPILL sebelumnya.</p>
<p>Semua repo di bawah ini sudah diverifikasi langsung dari GitHub API hari ini, 29 November 2026. Link tiap repo sudah dipendekkan lewat s.peka.ai.id, dan semua repo juga sudah ditambahkan ke katalog di tools.peka.ai.id supaya gampang dicari lagi nanti.</p>
<h3>1. backnotprop/pstack</h3>
<p>Link: <a href="https://s.peka.ai.id/MQx0KD">https://s.peka.ai.id/MQx0KD</a></p>
<p>pstack itu paket skill dan prinsip buat engineering bareng AI yang ketat dan disiplin. Isinya ngajarin agent kamu kerja kayak engineer senior: nulis rencana dulu sebelum ngoding, ngecek asumsi, sampai ngetes hasil kerjanya sendiri. Skill-nya jalan di Claude, Codex, dan Pi, jadi satu paket bisa kepakai di banyak agent. Prinsip intinya sederhana tapi ngaruh besar: agent nggak boleh langsung ngoding sebelum rencananya jelas, dan tiap hasil kerja harus bisa dicek ulang. Cara pakainya gampang: pasang paket skill-nya ke agent kamu, terus panggil skill yang sesuai tiap kali mulai tugas baru. Hasilnya kode yang keluar lebih gampang dicek, lebih jarang ngawur, dan gampang dilanjutin orang lain. Ini repo paling besar di edisi ini, dan update terakhirnya hari ini juga.</p>
<p><strong>SPEK:</strong> 5411 star di GitHub, bahasa utama TypeScript, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang mau agent ngoding kamu kerja disiplin kayak engineer senior, bukan asal jadi.</p>
<h3>2. lennney/stop-that-shit</h3>
<p>Link: <a href="https://s.peka.ai.id/BENcPZ">https://s.peka.ai.id/BENcPZ</a></p>
<p>Stop That Shit itu Hook plus Skill Guard buat AI coding agent di Codex dan GPT. Tugasnya satu: nyegah agent ngelakuin hal yang nggak kamu minta, kayak nambahin hash, checksum, atau ngelebarin tugas sendiri di luar perintah. Kalau kamu pernah ngalamin agent yang tiba-tiba nambahin validasi aneh atau ngubah scope tugas tanpa disuruh, guard ini yang ngejagain. Guard-nya jalan di banyak platform, jadi perilakunya keawasin tiap kali agent kerja. Cara pakainya: pasang hook dan skill-nya, terus biarin dia ngawasin tiap langkah agent kamu. Hasilnya kerja agent lebih hemat token, lebih jarang revisi, dan nggak ada lagi kejutan di luar scope.</p>
<p><strong>SPEK:</strong> 4132 star di GitHub, bahasa utama JavaScript, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang agent-nya sering nambah-nambahin kerjaan sendiri di luar perintah.</p>
<h3>3. ljagiello/ctf-skills</h3>
<p>Link: <a href="https://s.peka.ai.id/6dZe3g">https://s.peka.ai.id/6dZe3g</a></p>
<p>CTF Skills itu kumpulan skill agent buat nyelesaiin tantangan CTF, dari web exploitation, binary pwn, crypto, reverse engineering, forensik, sampai OSINT. Tiap skill ngajarin agent langkah demi langkah cara nyerang satu kategori soal, jadi agent kamu nggak cuma nebak tapi ngikutin metode yang bener. Misalnya buat soal web, agent diajarin cara nyari celah input dan ngetes payload; buat soal crypto, diajarin cara ngenalin pola enkripsi yang lemah. Cara pakainya: panggil skill yang cocok sama kategori soalnya, terus agent kerja pakai tool yang tepat buat soal itu. Cocok buat latihan, lomba CTF, atau belajar keamanan sambil praktek langsung. Hasilnya agent kamu bisa bantu mecahin soal yang tadinya mentok berjam-jam.</p>
<p><strong>SPEK:</strong> 3815 star di GitHub, bahasa utama Python, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang main CTF atau belajar keamanan dan mau agent yang ngerti cara mecahin soalnya.</p>
<h3>4. Weizhena/Deep-Research-skills</h3>
<p>Link: <a href="https://s.peka.ai.id/ObHMly">https://s.peka.ai.id/ObHMly</a></p>
<p>Deep Research Skills itu skill riset mendalam yang terstruktur buat Claude Code, OpenCode, dan Codex, dengan kamu tetap pegang kendali di tiap langkah. Skill ini ngajarin agent cara nyusun pertanyaan riset, nyari sumber, ngecek kredibilitasnya, terus nyusun hasilnya jadi laporan yang rapi. Bedanya sama riset sekali jalan: ada human-in-the-loop, jadi agent berhenti di titik penting buat nanya arah ke kamu sebelum lanjut. Kamu tinggal kasih topik, terus ikutin alurnya sampai laporan jadi. Ini repo yang paling relevan buat edisi OpenCode kali ini karena OpenCode disebut langsung sebagai salah satu agent yang didukung. Hasilnya riset yang dalam tapi tetap sesuai maunya kamu, bukan laporan ngawur hasil sekali jalan.</p>
<p><strong>SPEK:</strong> 2624 star di GitHub, bahasa utama Python, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang sering riset topik berat dan mau laporan rapi tanpa kehilangan kendali.</p>
<h3>5. Besty0728/Unity-Skills</h3>
<p>Link: <a href="https://s.peka.ai.id/7u1YqW">https://s.peka.ai.id/7u1YqW</a></p>
<p>Unity Skills itu skill automasi AI yang dirancang khusus buat Unity. Isinya ngajarin agent kamu cara kerja di proyek game Unity, dari nulis script, ngatur scene, sampai ngetes fitur di dalam engine. Selama ini agent umum sering bingung sama struktur proyek Unity, dan skill ini yang nutupin celah itu. Cara pakainya: pasang skill-nya ke agent kamu, terus minta bantu tugas Unity kayak biasa, dari bikin script gameplay sampai ngeberesin scene. Cocok buat game dev solo atau tim kecil yang mau ngoding game lebih cepat tanpa kehilangan kendali. Hasilnya workflow Unity kamu lebih kencang, dan agent jadi partner ngoding yang ngerti dunia game.</p>
<p><strong>SPEK:</strong> 1978 star di GitHub, bahasa utama C#, lisensi MIT, update terakhir 2026-11-29.</p>
<p><strong>Cocok buat:</strong> Kamu yang bikin game di Unity dan mau agent yang ngerti cara kerja engine-nya.</p>
<p>Itu dia 5 repo skill OpenCode edisi #40. Kalau kamu pakai OpenCode tiap hari, pstack dan Deep Research Skills yang paling langsung kepakai: satu bikin kerja agent disiplin, satu lagi bikin riset kamu rapi dan terkendali. Edisi besok, #41, giliran ANTIGRAVITY jam 21:30 WIB, dan semua skill di seri ini bisa kamu cari lagi di tools.peka.ai.id.</p>
""".strip()

post = {
    "slug": SLUG,
    "title": "Spill Repo Skill OpenCode Edisi #40: Kerja Disiplin, Guard Anti-Ngawur, CTF, Riset Mendalam, dan Unity buat OpenCode",
    "date": "2026-11-29",
    "datetime": "2026-11-29 21:30",
    "excerpt": "Lima repo skill OpenCode: pstack buat kerja disiplin kayak engineer senior, Stop That Shit buat nyegah agent ngawur, CTF Skills buat mecahin soal keamanan, Deep Research Skills buat riset terkendali, plus Unity Skills buat game dev.",
    "image": SLUG + ".png",
    "images": [SLUG + ".png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": BODY,
    "tags": ["AI Agent", "OpenCode"],
    "links": {"threads": "", "facebook": "", "instagram": ""},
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
print("images copied: 8")
