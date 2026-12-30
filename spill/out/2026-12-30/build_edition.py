#!/usr/bin/env python3
import json, random, sqlite3, string, os
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-30"; DATE="2026-12-30"; EP=70; AGENT="CLAUDE"; NEXT="HERMES"; SLUG="spill-repo-skill-claude-edisi-70"
os.makedirs(OUT+"/carousel",exist_ok=True)
REPOS=[
 dict(name="getagentseal/codeburn",stars=12222,forks=966,lang="TypeScript",lic="MIT",pushed="2026-12-30",display="12RB",
  install="npx codeburn",
  desc="Kuota Claude Code kamu habis di tengah sesi, tapi tokennya lari ke mana nggak pernah kelihatan? codeburn alat lokal gratis buat melacak pemakaian token dan biaya AI coding di 37 tool dan agent, termasuk Claude Code, Cursor, Codex, dan Gemini. Rinciannya bisa dilihat per model, per proyek, dan per tugas, jadi kamu tahu sesi mana yang paling boros. Datanya diproses lokal di komputermu. Repo terbesar edisi ini, disukai 12.222 orang, lisensi MIT.",
  cocok="Buat pengguna Claude Code yang pengin tahu token dan biayanya habis di model, proyek, atau tugas yang mana.",
  penjelasan="codeburn lacak token dan biaya Claude Code plus 36 tool lain, per model, proyek, dan tugas. Semua lokal, gratis.",
  blog_extra="Cara pakainya secara umum: jalankan codeburn dari terminal, lalu buka rinciannya per model, per proyek, dan per tugas buat melihat sesi mana yang paling banyak menghabiskan token. Dari situ kamu bisa memutuskan tugas seperti apa yang layak memakai model besar, dan tugas mana yang cukup model kecil. Karena alat ini membaca data pemakaian lokal, perhatikan file sesi apa saja yang dia baca sebelum membagikan tangkapan layarnya ke orang lain. Angka biayanya adalah estimasi dari pemakaian token, jadi cocokkan dengan tagihan atau panel langgananmu sebelum dijadikan patokan uang. Butuh Node.js versi 22.15 ke atas menurut README-nya."),
 dict(name="Maciek-roboblog/Claude-Code-Usage-Monitor",stars=8838,forks=474,lang="Python",lic="MIT",pushed="2026-12-30",display="9RB",
  install="uv tool install claude-monitor",
  desc="Kamu baru tahu limit Claude Code habis setelah agent berhenti di tengah tugas? Claude-Code-Usage-Monitor memantau pemakaian Claude Code secara real-time, lengkap dengan prediksi dan peringatan sebelum limit tercapai. Jadi kamu bisa memperlambat, memecah tugas, atau menunggu reset dengan sadar, bukan kaget. Alat ini dibangun pakai Python dan dipasang sebagai tool terminal. Disukai 8.838 orang, lisensi MIT.",
  cocok="Buat pengguna Claude Code yang sering kena limit mendadak dan pengin peringatan sebelum kuotanya benar benar habis.",
  penjelasan="Claude-Code-Usage-Monitor pantau pemakaian Claude Code real-time, ada prediksi dan peringatan sebelum limit habis.",
  blog_extra="Cara pakainya secara umum: pasang monitornya sebagai tool terminal, jalankan di jendela terpisah selama sesi Claude Code, dan perhatikan prediksi serta peringatannya saat pemakaian mendekati limit. Kalau peringatan muncul di tengah tugas besar, kamu bisa memilih menyelesaikan bagian terpenting dulu atau memecah sisanya ke sesi berikutnya. Prediksi tetap perkiraan dari pola pemakaian, jadi jangan perlakukan angkanya sebagai janji sisa kuota yang persis. Bandingkan sesekali dengan panel pemakaian resmi akunmu supaya kamu tahu seberapa dekat perkiraannya."),
 dict(name="realiti4/claude-swap",stars=5552,forks=607,lang="Python",lic="MIT",pushed="2026-12-29",display="6RB",
  install="uv tool install claude-swap",
  desc="Akun Claude Code kamu lebih dari satu, tapi ganti akunnya masih logout login manual tiap kena rate limit? claude-swap alat buat berpindah antar banyak akun Claude Code, dengan rotasi otomatis saat rate limit, dashboard pemakaian, dan sesi paralel. Jadi satu akun mentok, akun lain bisa mengambil alih tanpa kamu bongkar login dari awal. Dashboardnya membantu melihat akun mana yang masih lega. Disukai 5.552 orang, lisensi MIT.",
  cocok="Buat pengguna Claude Code berakun banyak yang capek ganti login manual tiap satu akun kena rate limit.",
  penjelasan="claude-swap pindah antar akun Claude Code otomatis saat rate limit, ada dashboard pemakaian dan sesi paralel.",
  blog_extra="Cara pakainya secara umum: pasang claude-swap, daftarkan akun Claude Code yang kamu pakai, lalu cek dashboard pemakaiannya buat melihat akun mana yang masih lega sebelum sesi panjang. Rotasi otomatisnya bekerja saat rate limit tercapai, dan sesi paralelnya berguna kalau kamu menjalankan beberapa tugas sekaligus. Karena alat ini menyentuh akun dan sesi login, unduh hanya dari repo resminya, baca cara dia menyimpan kredensial, dan jangan bagikan tangkapan layar dashboard akunmu. Uji dulu rotasinya di tugas kecil supaya kamu paham kapan dia berpindah akun."),
 dict(name="Javis603/token-monitor",stars=5172,forks=495,lang="JavaScript",lic="MIT",pushed="2026-12-30",display="5RB",
  install="brew install --cask token-monitor",
  desc="Tool AI coding kamu banyak, Claude Code, Codex, Cursor, OpenCode, Antigravity, sisanya nggak pernah kelihatan dalam satu layar? token-monitor aplikasi desktop local-first yang melacak token, biaya, limit, dan sesi di 59 tool AI coding lebih. Ada sinkronisasi antar perangkat, jadi pemakaian di laptop dan komputer lain bisa kelihatan bareng. Datanya mulai dari perangkatmu sendiri, tanpa hub tambahan. Disukai 5.172 orang, lisensi MIT.",
  cocok="Buat yang memakai banyak tool AI coding sekaligus dan pengin satu layar buat token, biaya, dan limit semuanya.",
  penjelasan="token-monitor lacak token, biaya, limit, dan sesi 59 tool AI coding lebih dalam satu aplikasi desktop lokal.",
  blog_extra="Cara pakainya secara umum: pasang aplikasinya, jalankan, lalu pilih tool AI coding yang kamu pakai supaya token, biaya, limit, dan sesinya mulai terlacak dari perangkatmu. Dengan 59 tool lebih yang didukung, kamu bisa membandingkan tool mana yang paling boros dalam seminggu pemakaian nyata. Sinkronisasi antar perangkatnya opsional dan berguna kalau kamu bergantian memakai laptop dan komputer lain, tapi baca dulu data apa yang ikut tersinkron sebelum mengaktifkannya. Angka biayanya estimasi dari token, jadi cocokkan dengan panel langganan tiap layanan."),
 dict(name="edison7009/EchoBird",stars=3653,forks=413,lang="TypeScript",lic="MIT",pushed="2026-12-30",display="4RB",
  install="Download EchoBird dari halaman Releases",
  desc="Pasang Claude Code di komputer baru masih ribet, terus kuota tiap akun juga nggak kelihatan? EchoBird aplikasi desktop serba bisa buat pasang Claude Code, Codex CLI, DeepSeek, dan tool lain dalam satu klik. Di dalamnya ada kelola akun dan kuota AI, routing model pintar dengan auto-failover, input suara, dan jalanin LLM lokal. Tersedia buat Windows, macOS, dan Linux. Disukai 3.653 orang, lisensi MIT.",
  cocok="Buat yang pengin pasang Claude Code dan tool AI lain satu klik, sekalian kelola akun dan kuotanya dari satu aplikasi.",
  penjelasan="EchoBird pasang Claude Code satu klik, kelola akun dan kuota, routing model auto-failover, di Windows, Mac, Linux.",
  blog_extra="Cara pakainya secara umum: unduh EchoBird buat sistem operasimu dari halaman rilis resminya, lalu pakai panelnya buat memasang Claude Code atau tool AI lain tanpa menyusun konfigurasi satu satu. Setelah terpasang, kelola akun dan kuotanya dari aplikasi yang sama, dan routing model dengan auto-failover bisa mengambil alih saat satu model atau akun mentok. Karena aplikasi ini menulis konfigurasi tool dan menyentuh akun, unduh hanya dari repo resminya dan periksa perubahan konfigurasinya sebelum dipakai di komputer kerja utama. Fitur LLM lokalnya menarik buat yang pengin mencoba model di perangkat sendiri, tapi kecepatannya tergantung spek komputermu."),
]
for r in REPOS:
    assert "\u2014" not in r["desc"]+r["cocok"]+r["blog_extra"]+r["penjelasan"] and "\u2013" not in r["desc"]+r["cocok"]+r["blog_extra"]+r["penjelasan"]
    assert len(r["penjelasan"])<=260, r["name"]
con=sqlite3.connect("/home/hatch/workspace/peka-shortlink/data/shortlink.db"); shortlinks={}
for r in REPOS:
    url=f"https://github.com/{r['name']}"
    row=con.execute("SELECT code FROM links WHERE target_url=? AND user_id=1",(url,)).fetchone()
    if row: code=row[0]
    else:
        while True:
            code="".join(random.choices(string.ascii_letters+string.digits,k=6))
            if not con.execute("SELECT 1 FROM links WHERE code=?",(code,)).fetchone(): break
        con.execute("INSERT INTO links (user_id, ip_hash, code, target_url, title, is_active, clicks) VALUES (1,'12ca17b49af2289436f303e0166030a2',?,?,?,1,0)",(code,url,r["name"])); con.commit()
    r["shortlink"]=f"https://s.peka.ai.id/{code}"; shortlinks[url]=r["shortlink"]
con.close()
json.dump(shortlinks,open(f"{OUT}/shortlinks.json","w"),indent=1)
json.dump(REPOS,open(f"{OUT}/repos.json","w"),indent=1,ensure_ascii=False)
print("shortlinks",shortlinks)
tp="/home/hatch/workspace/peka-tools/tools.json"; data=json.load(open(tp)); names={t["name"] for t in data["tools"]}
for r in REPOS:
    if r["name"] in names: print("tools skip",r["name"]); continue
    owner,repo=r["name"].split("/")
    tags=["Claude","Skill"]+([r["lang"]] if r["lang"] else [])
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"Claude","agent":"Claude","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":tags,"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
reel={"agent":AGENT,"episode":EP,"next":NEXT,"repos":[{"name":r["name"],"stars":r["display"],"install":r["install"],"penjelasan":r["penjelasan"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS]}
json.dump(reel,open(f"{OUT}/reel-spec.json","w"),indent=1,ensure_ascii=False)
hook="Kuota Claude Code kamu habis di tengah sesi, tokennya lari ke mana nggak kelihatan?"
threads=(f"SPILL REPO #70: SKILL CLAUDE. {hook} codeburn, disukai 12.222 orang, lacak token dan biaya 37 tool AI coding per model, proyek, dan tugas. Mulai dari buka rinciannya, lihat sesi mana yang paling boros. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #70: SKILL CLAUDE. Yang paling kepakai malam ini codeburn, disukai 12.222 orang. Dia melacak token dan biaya Claude Code plus 36 tool AI coding lain, rinciannya per model, per proyek, dan per tugas, semuanya lokal. Langkah pertamanya gampang: buka rinciannya, lihat sesi mana yang paling boros, baru putuskan tugas mana yang cukup model kecil.\n\nEmpat repo lainnya ada buat peringatan sebelum limit Claude Code habis, rotasi akun otomatis saat rate limit, satu layar token dan limit 59 tool lebih, dan pasang Claude Code satu klik sekalian kelola kuota. Catatan jujur: edisi ini bukan lima koleksi skill murni, ini repo Claude Code paling relevan buat pain kuota dan install.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
