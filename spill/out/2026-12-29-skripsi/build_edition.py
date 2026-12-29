#!/usr/bin/env python3
"""Build SPILL KHUSUS SKRIPSI 2026-12-29 (build only, no posting).

Special edition without a series number: series.txt stays 69 for the
21:30 ANTIGRAVITY slot. Star counts: qiuuuz/writie and
KalarisLabs/research-agent-skills re-verified via GitHub API during this
build; the other three hit the API rate limit and use the main agent's
check from this morning (2026-12-29).
"""
import json, random, sqlite3, string, os

OUT = "/home/hatch/workspace/peka-content/spill/out/2026-12-29-skripsi"
DATE = "2026-12-29"
AGENT = "SKRIPSI"
NEXT = "ANTIGRAVITY"
SLUG = "spill-repo-skill-skripsi-khusus-2026-12-29"
os.makedirs(OUT + "/carousel", exist_ok=True)
os.makedirs(OUT + "/threads-carousel", exist_ok=True)

REPOS = [
 dict(name="Nbill27/academic-writing-skills", stars=31, forks=2, lang="", lic="MIT",
  pushed="2026-11-16", display="31",
  install="npx skills add Nbill27/academic-writing-skills -g",
  desc="Bab I sampai V skripsi masih kamu kerjakan manual, sitasinya rawan dikarang AI? academic-writing-skills berisi 5 skill bahasa Indonesia buat outline, draft per bab, edit EYD V dan KBBI, sampai audit lawan pedoman kampus. Referensinya diverifikasi lewat Garuda, SINTA, OpenAlex, dan Crossref. Jalan di Claude Code, OpenCode, dan Codex. Disukai 31 orang, lisensi MIT.",
  cocok="Buat mahasiswa yang naskahnya jalan tapi butuh kerangka, bahasa, dan sitasi yang rapi sampai siap kumpul.",
  penjelasan="5 skill bahasa Indonesia buat outline, draft Bab I sampai V, edit EYD, dan audit pedoman kampus. Sitasinya dicek ke Garuda dan SINTA, bukan dikarang.",
  blog_extra="Cara pakainya secara umum: mulai dari skill outline buat mengunci kerangka dan celah penelitian, lalu draft menulis per bab dari bahanmu sendiri, bukan dari karangan bebas. Sesudah satu bab jadi, edit merapikan bahasa Indonesia akademiknya tanpa mengubah fakta, dan audit memeriksa naskah lawan pedoman kampus plus memverifikasi referensi ke Garuda, SINTA, OpenAlex, dan Crossref. Urutan itu penting: jangan lompat ke draft sebelum outline dan bahan buktinya beres, karena skill ini memang dirancang evidence-first. Repo ini kecil, 31 star, jadi baca dulu isi skill-nya sebelum kamu percaya penuh, dan tetap sesuaikan format akhir dengan pedoman kampusmu sendiri."),
 dict(name="Afiq222/astronot", stars=1, forks=None, lang="", lic="MIT",
  pushed="2026-12-24", display="1",
  install="npx skills add Afiq222/astronot -g",
  desc="Sudah nulis panjang, tapi belum pernah latihan ditanya dosen penguji? astronot berisi 13 skill bahasa Indonesia buat skripsi, TA, dan tesis: cari paper, nulis, telaah, cek kutipan, pangkas halaman, sampai latian sidang. Di mode latian, agent berperan jadi penguji dan mengejar jawabanmu dari isi naskahmu sendiri. Baru update 24 Desember 2026, lisensi MIT.",
  cocok="Buat yang naskahnya hampir jadi dan butuh simulasi sidang plus cek kutipan sebelum hari H.",
  penjelasan="13 skill bahasa Indonesia buat cari paper, cek kutipan, pangkas halaman, dan latian sidang. Agent-nya jadi dosen penguji yang mengejar jawabanmu.",
  blog_extra="Cara pakainya secara umum: pakai skill cari paper dan cek kutipan waktu Bab II masih dibangun, lalu simpan latian sidang buat fase akhir sesudah naskahmu stabil. Mode latian sidangnya membaca naskahmu dulu, menyusun bank soal per kategori seperti masalah, kebaruan, metode, dan keterbatasan, lalu simulasi tanya jawab satu pertanyaan per giliran dengan penilaian jawaban. Itu berguna buat menemukan bagian naskah yang kamu sendiri belum bisa jelaskan. Catatan jujurnya: repo ini baru 1 star dan masih sangat muda, jadi anggap sebagai alat bantu latihan, bukan patokan kebenaran. Pertanyaan penguji asli tetap bisa beda jauh dari simulasi mana pun."),
 dict(name="qiuuuz/writie", stars=8, forks=0, lang="Python", lic="MIT",
  pushed="2026-12-21", display="8",
  install="npx skills add qiuuuz/writie --all --global --copy",
  desc="Sitasi di daftar pustakamu beneran ada, atau cuma kelihatan meyakinkan? writie berisi 14 skill riset, termasuk skripsi-tesis-disertasi dan presentasi-sidang-poster. Dia mengecek DOI dan retraction asli lewat OpenAlex dan Crossref, mengaudit konsistensi statistik, lalu menerbitkan ke Word, Quarto, LaTeX, dan Typst. Update 21 Desember 2026, disukai 8 orang, lisensi MIT.",
  cocok="Buat yang daftar pustakanya panjang dan butuh cek DOI, retraction, dan format akhir dalam satu paket.",
  penjelasan="14 skill riset dengan cek DOI dan retraction asli, audit statistik, dan output Word sampai Typst. Ada skill khusus skripsi dan presentasi sidang.",
  blog_extra="Cara pakainya secara umum: jalankan cek sitasi dulu ke daftar pustakamu, karena di situlah kerusakan paling sering bersembunyi, DOI yang tidak resolve, paper yang sudah ditarik, atau metadata yang tidak cocok. Sesudah itu audit statistiknya memeriksa konsistensi angka yang kamu laporkan, dan skill skripsinya membantu menyusun naskah sampai format akhir di Word, Quarto, LaTeX, atau Typst. Repo ini juga kecil, 8 star, jadi perlakukan hasil ceknya sebagai daftar temuan yang tetap kamu verifikasi sendiri ke sumber aslinya. Keunggulannya ada di cakupan: sitasi, statistik, dan penerbitan naskah ditangani satu paket, bukan tiga alat terpisah."),
 dict(name="KalarisLabs/research-agent-skills", stars=344, forks=77, lang="Python", lic="MIT",
  pushed="2026-12-28", display="344",
  install="npx skills add KalarisLabs/research-agent-skills --skill literature-review",
  desc="Bab II kamu isinya ringkasan paper satu satu, belum jadi sintesis? research-agent-skills mengklaim 250 skill riset buat agent, dan yang paling kepakai buat skripsi adalah literature-review. Pencariannya dicatat dalam log, sitasinya diverifikasi, dan sumber karangan dilarang. Update 28 Desember 2026, disukai 344 orang, lisensi MIT.",
  cocok="Buat yang kajian pustakanya butuh log pencarian rapi dan sitasi yang bisa ditelusur balik.",
  penjelasan="Klaimnya 250 skill riset, yang paling kepakai literature-review dengan log pencarian dan sitasi terverifikasi. Sumber karangan dilarang di workflow-nya.",
  blog_extra="Cara pakainya secara umum: jangan pasang semuanya sekaligus, ambil skill literature-review dulu lalu jalankan buat satu tema Bab II yang paling berantakan. Workflow-nya memaksa pencarian dicatat, sumber yang dikutip harus benar benar dibuka, dan bibliografi diverifikasi sebelum ditulis jadi sintesis. Itu beda penting dibanding minta agent menulis kajian pustaka dari ingatannya, yang hasilnya sering rapi tapi sitasinya fiktif. Angka 250 skill itu klaim repo-nya, jadi nilai sendiri mana yang benar benar kepakai buat topikmu. Repo ini yang paling aktif di edisi ini, update 28 Desember 2026, dan bahasanya Inggris, jadi hasil akhirnya tetap perlu kamu tulis ulang dengan bahasamu sendiri."),
 dict(name="lingzhi227/agent-research-skills", stars=515, forks=None, lang="",
  lic="tidak jelas, cek lisensi dulu sebelum pakai komersial",
  pushed="2026-02-27", display="515",
  install="npx skills add lingzhi227/agent-research-skills --skill data-analysis",
  desc="Data Bab IV sudah ada, tapi bingung pilih uji statistik yang benar? agent-research-skills kuat di olah data: memilih uji, melaporkan p-value, effect size, dan confidence interval, dengan review kode 4 putaran. Disukai 515 orang, yang terbesar di edisi ini. Catatan jujur: lisensinya tidak jelas dan terakhir update Februari 2026, jadi cek dulu sebelum pakai komersial.",
  cocok="Buat yang datanya sudah terkumpul dan butuh analisis statistik yang bisa dipertanggungjawabkan di sidang.",
  penjelasan="Kuat di olah data statistik: pilih uji, p-value, effect size, dan confidence interval. Lisensinya tidak jelas, cek dulu sebelum pakai komersial.",
  blog_extra="Cara pakainya secara umum: kasih data dan hipotesisnya, lalu skill data-analysis menyusun kode analisis dengan pemilihan uji yang disesuaikan jenis datanya, misalnya t-test buat dua kelompok normal dan Mann-Whitney buat yang tidak normal. Laporannya wajib menyertakan p-value, effect size, dan confidence interval, bukan cuma angka rata rata, dan kodenya direview 4 putaran sebelum hasil dipakai. Itu format yang memang ditanya penguji di sidang. Dua catatan jujur yang tidak boleh dilewatkan: lisensi repo ini tidak jelas, jadi cek dulu sebelum pemakaian komersial, dan update terakhirnya Februari 2026, paling tua di edisi ini. Buat skripsi pribadi dia tetap layak dicoba, tapi jangan jadikan satu satunya patokan metode."),
]

for r in REPOS:
    blob = r["desc"] + r["cocok"] + r["blog_extra"] + r["penjelasan"]
    assert "\u2014" not in blob and "\u2013" not in blob, r["name"]
    assert len(r["penjelasan"]) <= 260, r["name"]

# --- admin shortlinks (user_id 1, direct DB, never guest API) ---
con = sqlite3.connect("/home/hatch/workspace/peka-shortlink/data/shortlink.db")
shortlinks = {}
for r in REPOS:
    url = f"https://github.com/{r['name']}"
    row = con.execute("SELECT code FROM links WHERE target_url=? AND user_id=1", (url,)).fetchone()
    if row:
        code = row[0]
    else:
        while True:
            code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
            if not con.execute("SELECT 1 FROM links WHERE code=?", (code,)).fetchone():
                break
        con.execute(
            "INSERT INTO links (user_id, ip_hash, code, target_url, title, is_active, clicks) "
            "VALUES (1,'12ca17b49af2289436f303e0166030a2',?,?,?,1,0)",
            (code, url, r["name"]))
        con.commit()
    r["shortlink"] = f"https://s.peka.ai.id/{code}"
    shortlinks[url] = r["shortlink"]
con.close()
json.dump(shortlinks, open(f"{OUT}/shortlinks.json", "w"), indent=1)
json.dump(REPOS, open(f"{OUT}/repos.json", "w"), indent=1, ensure_ascii=False)
print("shortlinks", shortlinks)

# --- tools.json (before posting, no duplicates, special edition) ---
tp = "/home/hatch/workspace/peka-tools/tools.json"
data = json.load(open(tp))
names = {t["name"] for t in data["tools"]}
for r in REPOS:
    if r["name"] in names:
        print("tools skip", r["name"])
        continue
    owner, repo = r["name"].split("/")
    tags = ["Skripsi", "Skill"] + ([r["lang"]] if r["lang"] else [])
    data["tools"].append({
        "name": r["name"], "owner": owner, "repo": repo,
        "url": f"https://github.com/{r['name']}",
        "stars": r["stars"], "stars_display": r["display"],
        "forks": r["forks"], "language": r["lang"], "license": r["lic"],
        "desc": r["desc"], "cocok": r["cocok"],
        "category": "Skripsi", "agent": "Skripsi",
        "edition": None, "edition_label": "Edisi Khusus Skripsi",
        "date": DATE, "blog": SLUG, "tags": tags, "origin": "SPILL",
    })
data["generated"] = DATE
json.dump(data, open(tp, "w"), indent=1, ensure_ascii=False)
print("tools", len(data["tools"]))

# --- carousel + reel specs (no episode number) ---
spec = {"agent": AGENT, "next": NEXT, "episode": None,
        "repos": [{"name": r["name"], "stars": r["display"], "desc": r["desc"],
                   "cocok": r["cocok"], "shortlink": r["shortlink"],
                   "install": r["install"]} for r in REPOS],
        "out_dir": f"{OUT}/carousel"}
json.dump(spec, open(f"{OUT}/spec.json", "w"), indent=1, ensure_ascii=False)
reel = {"agent": AGENT, "episode": None, "next": NEXT,
        "repos": [{"name": r["name"], "stars": r["display"], "install": r["install"],
                   "penjelasan": r["penjelasan"], "cocok": r["cocok"],
                   "shortlink": r["shortlink"]} for r in REPOS]}
json.dump(reel, open(f"{OUT}/reel-spec.json", "w"), indent=1, ensure_ascii=False)

# --- captions ---
hook = "Bab I sampai V skripsi, 5 repo skill gratis, sitasinya dicek bukan dikarang."
threads = (
    f"{hook} SPILL KHUSUS SKRIPSI. Yang paling kepakai academic-writing-skills, "
    "5 skill bahasa Indonesia buat outline, draft per bab, edit EYD, dan audit "
    "pedoman kampus. Mulai dari kunci outline dan bahan buktimu dulu, baru draft. "
    "Kamu tim nulis dulu atau cek sitasi dulu? "
    "Link tiap repo ada di slide-nya masing-masing. #AI"
)
assert len(threads) <= 500, len(threads)
assert "http" not in threads and threads.count("#AI") == 1
open(f"{OUT}/caption-threads.txt", "w").write(threads + "\n")

replies = [
    "Empat lainnya: astronot 13 skill buat cari paper sampai latian sidang jadi dosen penguji, writie cek DOI dan retraction asli, research-agent-skills buat literature review dengan log pencarian, dan agent-research-skills buat olah data statistik Bab IV.",
    "Catatan jujur: tiga repo Indonesia di edisi ini masih kecil star-nya, 31, 1, dan 8. Isinya lokal dan nyambung, tapi tetap baca skill-nya dulu sebelum percaya penuh. Yang 515 star lisensinya tidak jelas, cek dulu sebelum pakai komersial.",
    "Urutan coba yang masuk akal: kunci outline, bangun Bab II dari paper yang benar benar dibuka, cek sitasi, olah data, baru latian sidang. Skill-nya bantu proses, penilaian tetap di tanganmu dan dosen pembimbing.",
]
for t in replies:
    assert len(t) <= 500 and "http" not in t and "#AI" not in t
open(f"{OUT}/caption-threads-replies.txt", "w").write("\n\n".join(replies) + "\n")

fb = (
    f"{hook}\n\n"
    "SPILL KHUSUS SKRIPSI. Yang paling kepakai hari ini academic-writing-skills, "
    "5 skill bahasa Indonesia buat outline, draft Bab I sampai V, edit EYD V dan KBBI, "
    "sampai audit lawan pedoman kampus. Referensinya diverifikasi lewat Garuda, SINTA, "
    "OpenAlex, dan Crossref. Langkah pertamanya gampang: kunci outline dan bahan "
    "buktimu dulu, baru mulai draft per bab.\n\n"
    "Empat repo lainnya ada buat latian sidang jadi dosen penguji, cek DOI dan "
    "retraction asli, literature review dengan log pencarian, dan olah data statistik "
    "Bab IV lengkap dengan p-value dan effect size.\n\n"
    "Kamu tim nulis dulu atau cek sitasi dulu? "
    "Link tiap repo ada di slide-nya masing-masing. "
    "Share ke teman yang lagi skripsian.\n"
)
assert len(fb) <= 1024 and "#" not in fb and "http" not in fb, len(fb)
open(f"{OUT}/caption-facebook.txt", "w").write(fb)

ig = (
    f"{hook}\n\n"
    "SPILL KHUSUS SKRIPSI. Yang paling kepakai academic-writing-skills, 5 skill bahasa "
    "Indonesia buat outline, draft Bab I sampai V, edit EYD, dan audit pedoman kampus, "
    "sitasinya diverifikasi ke Garuda dan SINTA. Mulai dari kunci outline dan bahan "
    "buktimu dulu, baru draft. Ada juga 13 skill latian sidang, cek DOI dan retraction, "
    "literature review terverifikasi, dan olah data statistik Bab IV.\n\n"
    "Kamu tim nulis dulu atau cek sitasi dulu? "
    "Link tiap repo ada di videonya masing-masing.\n"
)
open(f"{OUT}/caption-reel-ig.txt", "w").write(ig)

tiktok = (
    f"{hook} SPILL KHUSUS SKRIPSI: academic-writing-skills buat Bab I sampai V, "
    "astronot buat latian sidang, writie buat cek DOI. "
    "Kamu tim nulis dulu atau cek sitasi dulu? "
    "Link tiap repo ada di videonya masing-masing.\n"
)
open(f"{OUT}/caption-tiktok.txt", "w").write(tiktok)
open(f"{OUT}/caption-reel-tiktok.txt", "w").write(tiktok)

for name in ["caption-threads.txt", "caption-facebook.txt", "caption-reel-ig.txt", "caption-tiktok.txt"]:
    txt = open(f"{OUT}/{name}").read()
    assert "\u2014" not in txt and "\u2013" not in txt, name
print("threads", len(threads), "fb", len(fb), "ig", len(ig))
print("OK")
