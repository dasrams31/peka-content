#!/usr/bin/env python3
"""SPILL #50 blog (2026-12-10): copy slides + write blog JSON.
Data verified via GitHub API 2026-12-10. No em/en-dash anywhere."""
import json
import shutil
from pathlib import Path

OUT = Path("/home/hatch/workspace/peka-content/spill/out/2026-12-10")
IMG = Path("/home/hatch/workspace/peka-content/images")
SLUG = "spill-repo-skill-claude-edisi-50"

# copy slides: repo-01.png -> <slug>.png, repo-02.png -> <slug>-2.png, ...
for i in range(1, 9):
    src = OUT / "carousel" / f"repo-{i:02d}.png"
    dst = IMG / (f"{SLUG}.png" if i == 1 else f"{SLUG}-{i}.png")
    shutil.copy2(src, dst)
    print("copied", dst.name)

body = (
    "<p>Edisi ke-50 SPILL Repo Skill giliran Claude. Lima repo kali ini semuanya skill siap pakai buat Claude Code, "
    "dan semuanya masih segar, belum pernah tayang di edisi SPILL mana pun. Ada skill yang ngubah naskah jadi video animasi, "
    "skill yang bikin presentasi dari perintah teks, skill trading saham, skill riset media sosial, sampai skill nulis paper riset. "
    "Semuanya open source, dan semuanya nyambung sama kerjaan sehari-hari: bikin konten, bikin deck, mantau pasar, riset tren, "
    "sampai nulis paper. Semua data di bawah diverifikasi langsung dari GitHub pada 10 Desember 2026.</p>"
    "<h3>1. kaomei/stickman-video-director</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/h5MIGK\">s.peka.ai.id/h5MIGK</a></p>"
    "<p>Skill buat Claude Code, Codex, dan agent lain yang ngubah naskah apa pun jadi video animasi stickman. Ada 20 lebih gaya animasi, "
    "lengkap dengan voiceover, caption, dan efek suara, jadi videonya langsung siap tayang. Cocok buat konten faceless di YouTube, Shorts, "
    "dan TikTok tanpa perlu muncul di depan kamera. Cara kerjanya: kamu kasih naskah, agent-nya yang ngatur adegan, gerakan, sampai timing suaranya. "
    "Hasilnya video animasi yang konsisten dan gampang diulang buat seri konten. Gratis dan open source di bawah lisensi MIT.</p>"
    "<p>Cara pakainya: Buka Claude Code, aktifkan skill ini, lalu ketik naskah video yang mau kamu buat dan pilih gaya animasinya. "
    "Biarkan agent-nya ngatur adegan, gerakan, voiceover, dan caption-nya. Setelah videonya jadi, unduh dan upload ke YouTube, Shorts, atau TikTok.</p>"
    "<p>SPEK: 11.053 star, 1.839 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: kreator konten faceless yang mau produksi video animasi stickman dari naskah tanpa ribet.</p>"
    "<h3>2. chuspeeism/dashi-ppt-skill</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/pW5W70\">s.peka.ai.id/pW5W70</a></p>"
    "<p>Skill AI yang bikin presentasi langsung dari perintah teks, lengkap dengan beberapa tema visual yang bisa dipilih. Hasilnya bisa diedit "
    "langsung di browser, lalu diekspor ke HTML, PDF, atau PPTX sesuai kebutuhan. Kamu tinggal jelasin isi presentasinya, agent-nya yang nyusun "
    "slide, layout, dan tampilannya. Cocok buat yang sering bikin deck dadakan buat kerja, kuliah, atau pitching. Nggak perlu lagi mulai dari slide "
    "kosong atau utak-atik template manual. Semua hasil akhirnya rapi dan siap presentasi.</p>"
    "<p>Cara pakainya: Buka Claude Code, aktifkan skill ini, lalu jelasin topik dan isi presentasi yang kamu mau. Pilih tema visualnya, lalu edit "
    "hasilnya langsung di browser kalau ada yang kurang pas. Kalau sudah rapi, ekspor ke PPTX atau PDF buat dipresentasikan.</p>"
    "<p>SPEK: 11.741 star, 967 fork, bahasa utama JavaScript, lisensi AGPL-3.0, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: pekerja dan mahasiswa yang butuh presentasi rapi dalam waktu singkat.</p>"
    "<h3>3. tradermonty/claude-trading-skills</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/D4PF5Y\">s.peka.ai.id/D4PF5Y</a></p>"
    "<p>Kumpulan skill Claude Code buat investor dan trader saham. Isinya analisis pasar, charting teknikal, kalender ekonomi, screener saham, "
    "sampai pengembangan strategi trading. Kamu bisa minta agent-nya ngecek kondisi pasar hari ini, bandingin beberapa saham, atau nyusun rencana "
    "trading berdasarkan data. Semua analisisnya berbasis data pasar nyata, bukan sekadar opini model. Cocok buat yang aktif mantau portofolio dan "
    "mau riset lebih cepat sebelum ambil keputusan. Skill ini ngebantu kerja riset yang biasanya makan waktu berjam-jam jadi hitungan menit.</p>"
    "<p>Cara pakainya: Buka Claude Code, aktifkan skill ini, lalu minta agent-nya ngecek kondisi pasar hari ini atau bandingin beberapa saham yang "
    "kamu pantau. Baca analisisnya, cek chart dan kalender ekonominya, baru ambil keputusan. Ulangi risetnya tiap kali sebelum buka posisi baru.</p>"
    "<p>SPEK: 10.495 star, 1.553 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: investor dan trader saham yang mau riset pasar lebih cepat langsung dari Claude Code.</p>"
    "<h3>4. ScrapeCreators/social-media-research-skills</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/GwRf56\">s.peka.ai.id/GwRf56</a></p>"
    "<p>Skill riset media sosial buat agent AI yang jalan di Claude Code, Cursor, Codex, sampai Gemini CLI. Dia bisa nyari postingan outlier, "
    "ngulik komentar, ngebongkar strategi kompetitor, sampai mantau tren dan iklan di TikTok, Instagram, YouTube, Reddit, X, dan LinkedIn. Kamu "
    "tinggal kasih topik atau akun, agent-nya yang ngumpulin data dan nyusun temuannya jadi laporan. Cocok buat kreator, marketer, dan tim konten "
    "yang butuh riset cepat sebelum bikin konten. Datanya diambil dari platform beneran, jadi insight-nya bisa langsung dipakai buat strategi.</p>"
    "<p>Cara pakainya: Buka Claude Code, Cursor, atau Codex, aktifkan skill ini, lalu kasih topik atau akun yang mau kamu riset. Biarkan agent-nya "
    "ngumpulin postingan outlier, komentar, dan strategi kompetitor, lalu baca laporannya dan pakai temuannya buat nyusun konten berikutnya.</p>"
    "<p>SPEK: 9.236 star, 370 fork, bahasa utama Python, lisensi MIT, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: kreator dan marketer yang butuh riset medsos cepat sebelum bikin konten.</p>"
    "<h3>5. Master-cai/Research-Paper-Writing-Skills</h3>"
    "<p>Repo: <a href=\"https://s.peka.ai.id/ewJDij\">s.peka.ai.id/ewJDij</a></p>"
    "<p>Paket skill buat nulis paper riset di bidang ML, CV, dan NLP, disusun dari catatan terbuka Prof. Peng Sida. Skill ini ngebantu nyusun "
    "struktur paper, nulis bagian demi bagian, sampai ngecek konsistensi argumen dan sitasi. Cara kerjanya: kamu kasih topik dan draf awal, "
    "agent-nya yang bantu ngerapihin alur, bahasa akademik, dan format penulisannya. Cocok buat mahasiswa dan peneliti yang lagi nulis paper dan "
    "mau prosesnya lebih terarah. Skill ini jalan di Codex, Claude Code, dan Gemini, jadi bisa dipakai di agent favoritmu.</p>"
    "<p>Cara pakainya: Buka Codex, Claude Code, atau Gemini, aktifkan skill ini, lalu kasih topik dan draf awal paper kamu. Biarkan agent-nya "
    "ngebantu nyusun struktur dan nulis bagian demi bagian, lalu cek konsistensi argumen dan sitasinya sebelum kamu kirim ke jurnal atau konferensi.</p>"
    "<p>SPEK: 8.950 star, 412 fork, bahasa utama tidak tercatat di GitHub, lisensi MIT, terakhir diperbarui 10 Desember 2026.</p>"
    "<p>Cocok buat: mahasiswa dan peneliti ML, CV, dan NLP yang lagi nulis paper riset.</p>"
    "<p>Itu dia lima skill Claude Code edisi #50. Kalau kamu cuma mau coba satu, mulai dari stickman-video-director: ketik naskahmu di Claude Code, "
    "pilih gaya animasinya, dan videonya jadi sendiri. Edisi besok giliran HERMES, tayang jam 21:30. Semua skill dari semua edisi bisa dicari di tools.peka.ai.id.</p>"
)

assert "\u2014" not in body and "\u2013" not in body, "dash found in body"

doc = {
    "slug": SLUG,
    "title": "Spill Repo Skill Claude Edisi #50: Naskah Jadi Video Animasi, PPT Instan, sampai Riset Medsos",
    "date": "2026-12-10",
    "datetime": "2026-12-10 21:30",
    "excerpt": "Lima skill Claude Code: video animasi stickman dari naskah, presentasi dari perintah teks, skill trading saham, riset media sosial, sampai skill nulis paper riset.",
    "image": f"{SLUG}.png",
    "images": [f"{SLUG}.png"] + [f"{SLUG}-{i}.png" for i in range(2, 9)],
    "body_html": body,
    "tags": ["AI Agent", "Claude"],
    "links": {
        "threads": "https://www.threads.com/@peka.ai.id/post/DgxZR9JDpl-",
        "facebook": "",
        "instagram": "https://www.instagram.com/reel/Dgxak6lOo4M/",
    },
}

blog_path = Path(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json")
blog_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
print("saved", blog_path, "body chars:", len(body))
