#!/usr/bin/env python3
import json, os, random, sqlite3, string, subprocess, sys
sys.path.insert(0, "/home/hatch/workspace/peka-content/brand")
from peka_themes import pick_theme
from peka_variants import pick_variant

SLUG = "office-365-gratis-buat-mahasiswa-email-kampus"
DATE = "2027-01-02"
OFFICIAL = "https://www.microsoft.com/education/products/office"
OUT = f"/home/hatch/workspace/peka-content/bansos/out/{DATE}-{SLUG}"
os.makedirs(OUT, exist_ok=True)
key = f"{DATE}-{SLUG}"
theme = pick_theme(edition_key=key)
if isinstance(theme, dict):
    theme = theme.get("name") or theme.get("theme_name")
variant = pick_variant("bansos", edition_key=key)
print("theme", theme)
print("variant", json.dumps(variant))

# admin shortlink, reuse if already created
pre = os.path.join(OUT, "preshortlink.txt")
if os.path.exists(pre) and open(pre).read().strip():
    short = open(pre).read().strip()
    if not short.startswith("https://"):
        short = "https://s.peka.ai.id/" + short
else:
    db = sqlite3.connect("/home/hatch/workspace/peka-shortlink/data/shortlink.db")
    while True:
        code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
        try:
            db.execute("INSERT INTO links (user_id, ip_hash, code, target_url, title, is_active, clicks) VALUES (1, ?, ?, ?, ?, 1, 0)",
                       ("12ca17b49af2289436f303e0166030a2", code, OFFICIAL, "Office 365 Education gratis mahasiswa"))
            db.commit(); break
        except sqlite3.IntegrityError:
            continue
    short = f"https://s.peka.ai.id/{code}"
    open(pre, "w").write(short + "\n")
print("shortlink", short)
json.dump({OFFICIAL: short}, open(os.path.join(OUT, "shortlinks.json"), "w"), indent=2)
open(os.path.join(OUT, "comment-link.txt"), "w").write(short + "\n")

syarat = [
    "Gratis selama masih mahasiswa aktif",
    "Wajib email kampus yang eligible",
    "Word, Excel, PowerPoint versi web",
    "Bukan aplikasi desktop penuh",
]
steps = [
    "Buka halaman Office 365 Education",
    "Masukkan email kampusmu",
    "Verifikasi dari inbox kampus",
    "Login, buka Word atau Excel",
]
catch = ("Jujur: yang gratis ini Office 365 A1 versi web, bukan aplikasi desktop penuh. "
         "Kampusmu harus eligible dan email kampusnya harus bisa menerima email dari luar. "
         "Verifikasi kadang instan, kadang bisa sampai sebulan kalau institusinya perlu dicek. "
         "Begitu kamu lulus atau tidak lagi terdaftar, dokumen cuma bisa dilihat dan layanan online dari email kampus berhenti.")
spec = {
    "band": "OFFICE 365 - CEK EMAIL KAMPUSMU",
    "catch": catch,
    "category": "Kuliah / Skripsi / Mahasiswa",
    "fields": {"deadline": "Tidak dicantumkan resmi", "nilai": "Gratis selama kuliah",
               "sumber": "microsoft.com", "untuk": "Mahasiswa + guru eligible"},
    "out_dir": OUT,
    "program": "Office 365 Gratis Mahasiswa",
    "shortlink": short, "shortlink_label": "Link klaim: ",
    "stamp": "100% GRATIS", "steps": steps, "syarat": syarat,
    "theme_name": theme, "variant": variant,
}
json.dump(spec, open(os.path.join(OUT, "spec.json"), "w"), indent=2, ensure_ascii=False)
reel = {
    "program": "Office 365 Gratis Mahasiswa",
    "headline": ["OFFICE 365", "GRATIS", "BUAT MAHASISWA"],
    "headline_hl": 1,
    "nilai": "Word, Excel, PowerPoint, Teams versi web, $0",
    "syarat": syarat, "steps": steps,
    "closing": ["Versi web, bukan desktop penuh.", "Cek email kampusmu eligible atau nggak."],
    "closing_q": "Email kampusmu masih aktif?",
    "shortlink": short, "shortlink_label": "LINK KLAIM: ",
    "theme_name": theme, "variant": variant,
}
json.dump(reel, open(os.path.join(OUT, "bansos-reel-spec.json"), "w"), indent=2, ensure_ascii=False)

# music: exactly one pick, reuse on rerun
track_file = os.path.join(OUT, "track.txt")
if os.path.exists(track_file) and open(track_file).read().strip():
    track = open(track_file).read().strip()
else:
    track = subprocess.check_output(["/home/hatch/workspace/peka-content/brand/music/pick_reel_track.sh"], text=True).strip()
    open(track_file, "w").write(track + "\n")
title = os.path.basename(track).replace("-kevin-macleod.mp3", "").replace("-", " ").title()
print("track", track, title)

hook = "Office 365 gratis buat mahasiswa, Word sampai Teams."
body = ("Masih nulis skripsi dan bikin PPT sidang pakai aplikasi bajakan? Mahasiswa di institusi yang eligible bisa dapat Office 365 Education A1 gratis: Word, Excel, PowerPoint, OneNote, Teams, plus Copilot Chat versi web.\n"
        "Cara ceknya gampang: buka halaman Office 365 Education, masukkan email kampusmu, verifikasi dari inbox kampus, lalu login dan buka Word atau Excel. Microsoft bilang ini bukan trial, gratis selama kamu masih terdaftar.\n"
        "Jujur: ini versi web, bukan aplikasi desktop penuh. Kampusmu harus eligible, email kampusnya harus bisa menerima email dari luar, dan verifikasi kadang instan kadang bisa sampai sebulan. Begitu lulus, dokumen cuma bisa dilihat dan layanan online dari email kampus berhenti, jadi jangan simpan satu-satunya salinan skripsimu di sana.\n")
q = "Email kampusmu masih aktif, atau udah hangus duluan?"
open(os.path.join(OUT, "caption-threads.txt"), "w").write(
    hook + "\n" + body + "Linknya ada di slide terakhir.\n" + q + " #AI\n")
open(os.path.join(OUT, "caption-reel-ig.txt"), "w").write(
    hook + "\n" + body + "Save dulu, share ke teman sekelas yang email kampusnya masih aktif. " + q +
    f" Linknya ada di akhir video. Music: {title} by Kevin MacLeod #AI #Mahasiswa #Kuliah #Skripsi #Office365 #Gratis\n")
open(os.path.join(OUT, "caption-reel-fb.txt"), "w").write(
    hook + "\n" + body + "Save dulu, share ke teman sekelas yang email kampusnya masih aktif. " + q +
    f" Linknya ada di akhir video. Music: {title} by Kevin MacLeod\n")
open(os.path.join(OUT, "caption-reel-tiktok.txt"), "w").write(
    hook + "\n" + "Word, Excel, PowerPoint, OneNote, Teams versi web gratis selama masih mahasiswa, asal kampusmu eligible. Masukkan email kampusmu buat cek, verifikasi dari inbox kampus, lalu login.\n"
    "Jujur: ini versi web, bukan desktop penuh, dan berhenti sesudah lulus.\n"
    "Linknya ada di akhir video.\n" + q + f" Music: {title} by Kevin MacLeod #fyp #AI #Mahasiswa #Kuliah #Skripsi #Gratis\n")

blog = {
    "slug": SLUG,
    "title": "Office 365 Gratis buat Mahasiswa, Cek Email Kampusmu Dulu",
    "date": DATE, "datetime": f"{DATE} 20:00",
    "excerpt": "Mahasiswa di institusi yang eligible bisa dapat Office 365 Education A1 gratis selama masih terdaftar: Word, Excel, PowerPoint, OneNote, Teams, dan Copilot Chat versi web. Ceknya cukup pakai email kampus.",
    "image": f"{SLUG}.png",
    "images": [f"{SLUG}.png", f"{SLUG}-2.png", f"{SLUG}-3.png"],
    "tags": ["Bansos", "AI", "Mahasiswa", "Kuliah"],
    "links": {},
    "body_html": (
        "<p>Office 365 gratis buat mahasiswa, Word sampai Teams. Buat kamu yang masih nulis skripsi dan bikin PPT sidang, ini layak dicek sebelum bayar langganan sendiri.</p>\n"
        "<p>Microsoft menulis mahasiswa dan guru di institusi yang eligible bisa daftar Office 365 Education gratis, dan ini bukan trial. Isinya Word, Excel, PowerPoint, OneNote, Microsoft Teams, plus alat kelas tambahan. Di halaman Microsoft Education, paket gratisnya disebut Office 365 A1 dan isinya versi web dari Word, Excel, PowerPoint, OneNote, Teams, dan Microsoft 365 Copilot Chat.</p>\n"
        f"<p><strong>Cara ceknya:</strong> buka <a href=\"{short}\">halaman resmi Office 365 Education</a>, masukkan email kampusmu, lalu verifikasi dari inbox kampus dan login buat membuka Word atau Excel. Emailnya harus email resmi dari kampus dan bisa menerima email dari luar, bukan email pribadi.</p>\n"
        "<p><strong>Yang wajib kamu tahu:</strong> yang gratis ini versi web, bukan aplikasi desktop penuh. Kampusmu harus termasuk institusi yang eligible. Verifikasi kadang instan lewat proses otomatis, tapi kalau institusinya perlu dicek, Microsoft bilang bisa sampai sebulan. Paketnya berlaku selama kamu masih terdaftar di institusi yang qualified dan kelayakanmu bisa diverifikasi ulang kapan saja.</p>\n"
        "<p>Begitu masa berlakunya habis, misalnya sesudah lulus, aplikasi masuk mode fungsi terbatas: dokumen masih bisa dilihat tapi tidak bisa diedit atau dibuat baru, dan layanan online dari email kampus seperti Office versi web dan OneDrive berhenti. Jadi jangan simpan satu-satunya salinan skripsimu di akun kampus, unduh cadangannya ke tempat lain sebelum lulus.</p>\n"
        "<p>Email kampusmu masih aktif, atau udah hangus duluan? Tulis di komentar, sekalian sebut kampusmu eligible atau mentok di langkah verifikasi.</p>\n"
        "<p>Arsip semua bansos yang pernah dibagikan Peka ada di bansos.peka.ai.id.</p>"
    ),
}
json.dump(blog, open(os.path.join(OUT, "blog-draft.json"), "w"), indent=2, ensure_ascii=False)
print("OUT", OUT)
