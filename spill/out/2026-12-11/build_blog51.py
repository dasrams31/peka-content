#!/usr/bin/env python3
"""SPILL #51 blog (2026-12-11): copy slides + write blog JSON.
Data verified via GitHub API 2026-12-11. No em/en-dash anywhere."""
import json
import shutil
from pathlib import Path

OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-11")
IMG = Path("/home/hatch/workspace/peka-content/images")
SLUG = "spill-repo-skill-hermes-edisi-51"

# copy slides: repo-01.png -> <slug>.png, repo-02.png -> <slug>-2.png, ...
for i in range(1, 9):
    src = OUT / "carousel" / f"repo-{i:02d}.png"
    dst = IMG / (f"{SLUG}.png" if i == 1 else f"{SLUG}-{i}.png")
    shutil.copy2(src, dst)
    print("copied", dst.name)

body = (
    "<p>Edisi ke-51 SPILL Repo Skill giliran Hermes. Lima repo kali ini semuanya skill siap pakai buat Hermes Agent, "
    "dan semuanya masih segar, belum pernah tayang di edisi SPILL mana pun. Ada dashboard web buat ngendaliin agent dari browser, "
    "skill yang ngajarin agent nulis prompt analitis sendiri, skill orkestrasi multi-agent, skill self-evolving yang belajar dari wiki, "
    "sampai skill yang bikin bot spesialis baru. Semuanya open source, dan semuanya nyambung sama kerjaan sehari-hari: mantau agent, "
    "bagi kerjaan besar ke beberapa agent, sampai bangun tim bot sendiri. Semua data di bawah diverifikasi langsung dari GitHub pada 11 Desember 2026.</p>"
    "<h3>1. Cranot/super-hermes</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/90qM5S\">s.peka.ai.id/90qM5S</a></p>"
    "<p>Skill yang ngajarin Hermes Agent nulis prompt analitisnya sendiri, jadi agent-nya makin jago mikir sebelum eksekusi. Kamu nggak perlu lagi nulis prompt panjang manual buat tiap analisis, agent-nya yang nyusun kerangka berpikirnya dari skill ini. Cara kerjanya: pasang skill-nya ke Hermes Agent, lalu agent otomatis pakai pola prompt analitis setiap kali nerima tugas yang butuh penalaran. Hasilnya jawaban yang lebih terstruktur, lengkap dengan alasan di balik tiap kesimpulan. Skill ini ringan dan fokus ke satu hal, jadi gampang dipadukan sama skill lain di Hermes Agent. Gratis dan open source di bawah lisensi MIT.</p>"
    "<p>Cara pakainya: Buka Hermes Agent, aktifkan skill ini, lalu kasih tugas analisis ke agent kamu. Biarkan agent-nya nyusun kerangka berpikirnya sendiri sebelum ngasih jawaban. Baca jawabannya, cek alasan di balik tiap kesimpulan, lalu lanjut ke tugas berikutnya.</p>"
    "<p>SPEK: 525 star, 31 fork, bahasa utama PowerShell, lisensi MIT, terakhir diperbarui 8 Desember 2026.</p>"
    "<p>Cocok buat: pengguna Hermes Agent yang mau jawaban agent-nya lebih analitis dan terstruktur tanpa nulis prompt panjang manual.</p>"
    "<h3>2. JPeetz/Hermes-Studio</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/6plAdh\">s.peka.ai.id/6plAdh</a></p>"
    "<p>Dashboard web buat Hermes Agent yang bikin kamu bisa ngobrol, mantau memori, ngatur skill, sampai ngecek terminal, semua dari satu layar. Kamu nggak perlu lagi bolak-balik terminal buat lihat agent-nya lagi ngapain, semuanya tampil rapi di browser. Ada juga fitur approval, jadi tiap aksi penting agent bisa kamu setujui dulu sebelum jalan. Fitur orkestrasi multi-agent-nya bikin kamu bisa jalanin beberapa agent sekaligus dari satu tempat. Dashboard ini self-hosted, jadi datanya tetap di mesin kamu sendiri. Cocok buat yang udah jalanin Hermes Agent tiap hari dan pengin kendali yang lebih enak dilihat.</p>"
    "<p>Cara pakainya: Pasang Hermes-Studio di mesin kamu, buka dashboard-nya di browser, lalu hubungkan ke Hermes Agent yang udah jalan. Dari situ kamu bisa chat sama agent, cek memorinya, atur skill-nya, dan setujui aksi penting sebelum jalan.</p>"
    "<p>SPEK: 434 star, 91 fork, bahasa utama TypeScript, lisensi tidak tercatat di GitHub, terakhir diperbarui 9 Desember 2026.</p>"
    "<p>Cocok buat: pengguna Hermes Agent yang mau mantau dan ngendaliin agent-nya lewat dashboard web, bukan cuma terminal.</p>"
    "<h3>3. witt3rd/oh-my-hermes</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/ANDAmY\">s.peka.ai.id/ANDAmY</a></p>"
    "<p>Skill orkestrasi multi-agent buat Hermes Agent, terinspirasi oh-my-claudecode tapi dibangun ulang khusus buat Hermes. Kamu bisa jalanin beberapa agent sekaligus, masing-masing dengan peran dan tugasnya sendiri, lalu mereka kerja bareng dalam satu alur. Skill ini pakai primitif bawaan Hermes, jadi integrasinya rapi dan nggak maksa pola dari agent lain. Cara pakainya: pasang skill-nya, bagi tugas besar jadi peran-peran kecil, lalu biarin agent-agent itu saling lempar hasil. Hasilnya kerjaan kompleks kelar lebih cepat karena dikerjain bareng-bareng, bukan satu agent sendirian. Gratis dan open source di bawah lisensi MIT.</p>"
    "<p>Cara pakainya: Pasang skill ini di Hermes Agent, lalu bagi tugas besar jadi peran-peran kecil. Kasih tiap peran ke satu agent, biarin mereka saling lempar hasil, dan pantau progresnya sampai tugasnya kelar.</p>"
    "<p>SPEK: 412 star, 38 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 9 Desember 2026.</p>"
    "<p>Cocok buat: pengguna Hermes Agent yang mau bagi kerjaan besar ke beberapa agent sekaligus dalam satu alur.</p>"
    "<h3>4. ashutoshsinghpr7/wikiskill</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/OPAhdH\">s.peka.ai.id/OPAhdH</a></p>"
    "<p>Skill self-evolving buat Hermes Agent yang belajar dari wiki pengetahuannya sendiri, berbasis paper arXiv:2608.27454. Agent-nya nyimpen apa yang dia pelajari ke wiki internal, lalu skill berikutnya dibangun dari pengetahuan itu, jadi makin lama makin pinter. Cara kerjanya: tiap tugas yang selesai didokumentasikan rapi di wiki, lengkap dengan log run-nya, lalu skill baru diuji dengan gating terisolasi sebelum dipakai beneran. Hasilnya agent yang beneran berkembang dari pengalaman, bukan cuma ngulang pola yang sama. Implementasinya ngikutin Algorithm 1 dari paper-nya dengan setia, jadi buat yang suka riset, ini bahan belajar yang solid. Gratis dan open source di bawah lisensi MIT.</p>"
    "<p>Cara pakainya: Pasang skill ini di Hermes Agent, lalu pakai agent kamu seperti biasa. Tiap tugas yang selesai otomatis didokumentasikan ke wiki, dan skill baru yang lahir dari pengalaman itu diuji dulu sebelum dipakai beneran.</p>"
    "<p>SPEK: 297 star, 27 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: pengguna Hermes Agent yang pengin agent-nya belajar dan nambah skill sendiri dari pengalaman.</p>"
    "<h3>5. techjanitor/botmaker</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/hKSjEb\">s.peka.ai.id/hKSjEb</a></p>"
    "<p>Skill plus SOUL buat Hermes Agent yang tugasnya cuma satu: bikin bot spesialis lain. Kamu tinggal bilang mau bot buat peran apa, agent-nya yang nyusun persona, skill, dan cara kerja bot barunya. Cara kerjanya: BotMaker jadi bot induk yang ngerancang bot anak sesuai kebutuhan, lengkap dengan SOUL-nya biar kepribadiannya konsisten. Hasilnya kamu bisa punya tim bot spesialis tanpa harus nulis konfigurasi satu per satu dari nol. Cocok buat yang sering butuh bot baru buat tugas berbeda-beda dan mau prosesnya cepat. Gratis dan open source di bawah lisensi MIT.</p>"
    "<p>Cara pakainya: Buka Hermes Agent, aktifkan BotMaker, lalu bilang mau bot buat peran apa. Biarkan BotMaker nyusun persona, skill, dan cara kerja bot barunya, lalu pakai bot itu buat tugasnya.</p>"
    "<p>SPEK: 292 star, 15 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 7 Desember 2026.</p>"
    "<p>Cocok buat: pengguna Hermes Agent yang mau bikin bot spesialis baru dengan cepat tanpa nulis konfigurasi dari nol.</p>"
    "<p>Itu dia lima skill Hermes Agent edisi #51. Kalau kamu cuma mau coba satu, mulai dari Hermes-Studio: pasang dashboard-nya, buka di browser, dan chat sama agent kamu dari situ. Edisi besok giliran OPENCODE, tayang jam 21:30. Semua skill dari semua edisi bisa dicari di tools.peka.ai.id.</p>"
)

assert "\u2014" not in body and "\u2013" not in body, "dash found in body"

doc = {
    "slug": SLUG,
    "title": "Spill Repo Skill Hermes Edisi #51: Dashboard Web, Orkestrasi Multi-Agent, sampai Skill yang Belajar Sendiri",
    "date": "2026-12-11",
    "datetime": "2026-12-11 21:30",
    "excerpt": "Lima skill Hermes Agent: dashboard web buat ngendaliin agent, skill prompt analitis, orkestrasi multi-agent, skill self-evolving, sampai skill yang bikin bot spesialis baru.",
    "image": f"{SLUG}.png",
    "images": [f"{SLUG}.png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": body,
    "tags": ["AI Agent", "Hermes"],
    "links": {
        "threads": "https://www.threads.com/@peka.ai.id/post/Dgz9rG9Dyih",
        "facebook": "",
        "instagram": "https://www.instagram.com/reel/Dgz_gGpT8Cz/",
    },
}

blog_path = Path(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json")
blog_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
print("saved", blog_path, "body chars:", len(body))
