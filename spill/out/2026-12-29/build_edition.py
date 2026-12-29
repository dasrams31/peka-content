#!/usr/bin/env python3
import json, random, sqlite3, string, os
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-29"; DATE="2026-12-29"; EP=69; AGENT="ANTIGRAVITY"; NEXT="CLAUDE"; SLUG="spill-repo-skill-antigravity-edisi-69"
os.makedirs(OUT+"/carousel",exist_ok=True)
REPOS=[
 dict(name="jlcodes99/cockpit-tools",stars=22975,forks=2121,lang="Rust",lic="tidak terisi",pushed="2026-12-28",display="23RB",
  install="brew install --cask cockpit-tools",
  desc="Akun Antigravity kamu banyak, tapi kuotanya habis satu satu tanpa kelihatan sisa mana yang masih aman? cockpit-tools pengelola akun AI IDE buat Antigravity, Codex, GitHub Copilot, Windsurf, Kiro, Cursor, Gemini CLI, dan CodeBuddy. Di dalamnya ada ganti akun, pantau kuota, bangun otomatis, dan kelola banyak instance sekaligus. Jadi sebelum sesi panjang, kamu bisa cek akun mana yang kuotanya paling lega. Repo terbesar edisi ini, disukai 22.975 orang, dibangun pakai Rust.",
  cocok="Buat pengguna Antigravity yang punya banyak akun dan capek menebak akun mana yang kuotanya masih tersisa.",
  penjelasan="cockpit-tools kelola akun Antigravity dan AI IDE lain dari satu tempat. Kuota tiap akun kelihatan sebelum kamu mulai sesi panjang.",
  blog_extra="Cara pakainya secara umum: pasang aplikasinya, daftarkan akun Antigravity yang kamu pakai, lalu buka panel kuotanya dan urutkan akun dari yang sisa kuotanya paling lega sebelum mulai sesi panjang. Karena alat ini menyentuh akun dan sesi login, perlakukan seperti alat sensitif: unduh hanya dari repo resminya, baca dulu cara dia menyimpan kredensial, dan jangan bagikan tangkapan layar panel akunmu. Fitur bangun otomatis dan multi-instance-nya berguna kalau kamu menjalankan banyak sesi sekaligus, tapi uji dulu di satu akun sebelum dipakai ke semua akun. Lisensinya tidak terisi di GitHub API, jadi perhatikan syarat pakainya dari repo-nya langsung."),
 dict(name="elvisc06/antigravity-context-viewer",stars=4306,forks=220,lang="JavaScript",lic="MIT",pushed="2026-12-29",display="4RB",
  install="npx skills add elvisc06/antigravity-context-viewer -g",
  desc="Konteks Antigravity kamu penuh di tengah tugas, terus kuota 5 jam dan 7 hari ikut habis tanpa peringatan? antigravity-context-viewer menampilkan isi context window secara real-time buat Antigravity Desktop dan CLI. Dia juga melacak kuota model 5H dan 7D, bisa ganti akun otomatis, dan mencatat kecepatan generate plus analitik token 52 minggu. Antarmukanya mendukung 21 bahasa. Disukai 4.306 orang, lisensi MIT.",
  cocok="Buat pengguna Antigravity yang sering kena konteks penuh dan limit 5 jam di tengah jalan tanpa tahu penyebabnya.",
  penjelasan="antigravity-context-viewer tampilkan konteks dan kuota 5H/7D secara real-time. Kamu tahu kapan harus compact sebelum kena limit.",
  blog_extra="Cara pakainya secara umum: pasang viewer-nya, buka satu sesi Antigravity yang biasanya panjang, lalu pantau context window dan kuota 5H/7D-nya sambil bekerja. Dari situ kamu bisa belajar pola: tugas seperti apa yang paling cepat menghabiskan konteks, dan kapan waktu yang pas buat compact atau mulai sesi baru. Analitik token 52 minggunya membantu melihat kebiasaan pemakaianmu dalam jangka panjang, bukan cuma sesi hari ini. Fitur ganti akun otomatisnya sebaiknya kamu pahami dulu cara kerjanya sebelum diaktifkan, supaya tidak kaget saat akun berpindah di tengah tugas."),
 dict(name="nguyenphutrong/quotio",stars=4941,forks=337,lang="Rust",lic="MIT",pushed="2026-12-29",display="5RB",
  install="brew install --cask nguyenphutrong/tap/quotio",
  desc="Langganan AI kamu berserakan di Claude, Gemini, OpenAI, Qwen, dan Antigravity, sisanya nggak pernah kelihatan dalam satu layar? Quotio aplikasi menu bar macOS native yang menyatukan semua langganan itu. Kuotanya dilacak real-time, dan ada auto-failover pintar buat coding tool seperti Claude Code, OpenCode, dan Droid. Jadi satu layanan mentok limit, yang lain bisa mengambil alih. Disukai 4.941 orang, lisensi MIT.",
  cocok="Buat pengguna Mac yang langganan banyak layanan AI dan pengin lihat sisa kuota semuanya dari menu bar.",
  penjelasan="Quotio satukan kuota Claude, Gemini, OpenAI, Qwen, dan Antigravity di menu bar Mac. Ada auto-failover saat satu layanan mentok.",
  blog_extra="Cara pakainya secara umum: pasang Quotio di Mac, sambungkan langganan yang kamu punya, lalu biasakan melirik menu bar sebelum memilih model buat tugas besar. Dengan semua sisa kuota kelihatan sekaligus, kamu bisa mengarahkan tugas berat ke layanan yang kuotanya paling lega, bukan yang paling dekat limit. Auto-failover-nya menarik buat yang memakai Claude Code, OpenCode, atau Droid bergantian, tapi uji dulu perilakunya di tugas kecil supaya kamu paham kapan dia berpindah. Catatan penting: ini aplikasi macOS, jadi pengguna Windows dan Linux perlu alternatif lain."),
 dict(name="Lumidarin/agy-capsule",stars=597,forks=28,lang="JavaScript",lic="MIT",pushed="2026-12-28",display="597",
  install="npx skills add Lumidarin/agy-capsule -g",
  desc="Kamu baru tahu konteks Antigravity penuh setelah agent mulai lupa, karena angkanya nggak tampil di tempat kamu mengetik? agy-capsule menampilkan pemakaian konteks, kuota model, rincian token, dan metrik generate langsung di composer Antigravity. Angkanya nempel di tempat kamu menulis prompt, jadi tiap kirim kamu sadar sisa ruangnya. Tidak perlu buka panel lain atau pindah jendela. Disukai 597 orang, lisensi MIT.",
  cocok="Buat pengguna Antigravity yang pengin angka konteks dan kuota selalu kelihatan tanpa membuka panel tambahan.",
  penjelasan="agy-capsule tampilkan konteks, kuota model, dan rincian token di composer Antigravity. Sisa ruang kelihatan tiap kamu mengetik.",
  blog_extra="Cara pakainya secara umum: pasang agy-capsule, lalu perhatikan angka konteks dan kuota di composer selama satu sesi penuh, terutama sebelum mengirim prompt besar atau melampirkan banyak file. Rincian tokennya membantu kamu melihat bagian mana yang paling boros, misalnya riwayat percakapan atau lampiran. Karena tampilannya kecil dan nempel di composer, alat ini cocok buat yang tidak mau panel pantau yang ramai. Kalau angkanya terasa tidak cocok dengan pemakaianmu, bandingkan dengan panel bawaan Antigravity sebelum mengambil keputusan compact."),
 dict(name="roundpilot/superpowers-antigravity",stars=125,forks=16,lang="Shell",lic="MIT",pushed="2026-12-22",display="125",
  install="npx skills add roundpilot/superpowers-antigravity -g",
  desc="Antigravity kamu langsung ngoding tanpa rencana, hasilnya muter muter dan susah diuji? superpowers-antigravity plugin native buat aplikasi Antigravity 2.0, IDE, dan agy CLI. Isinya skill brainstorming, perencanaan, TDD, dan pengembangan yang digerakkan subagent. Jadi agent diajak mikir dan menyusun rencana dulu sebelum menulis kode. Disukai 125 orang, lisensi MIT.",
  cocok="Buat pengguna Antigravity yang pengin agent-nya merencanakan dan menguji dulu, bukan langsung menulis kode.",
  penjelasan="superpowers-antigravity bawa skill brainstorming, perencanaan, dan TDD ke Antigravity 2.0. Agent menyusun rencana dulu sebelum ngoding.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya, lalu kasih satu tugas fitur yang agak besar dan lihat apakah alurnya berubah jadi brainstorming dan perencanaan dulu sebelum kode ditulis. Skill TDD-nya mengajak agent menulis pengujian sebagai bagian dari proses, yang biasanya membuat hasil akhir lebih gampang diverifikasi. Pengembangan berbasis subagent-nya cocok buat tugas yang bisa dipecah jadi bagian bagian kecil. Karena repo ini masih kecil, baca dulu isi skill-nya dan sesuaikan dengan cara kerja timmu sebelum dijadikan standar."),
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
    tags=["Antigravity","Skill"]+([r["lang"]] if r["lang"] else [])
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"Antigravity","agent":"Antigravity","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":tags,"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
reel={"agent":AGENT,"episode":EP,"next":NEXT,"repos":[{"name":r["name"],"stars":r["display"],"install":r["install"],"penjelasan":r["penjelasan"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS]}
json.dump(reel,open(f"{OUT}/reel-spec.json","w"),indent=1,ensure_ascii=False)
hook="Kuota Antigravity kamu habis di tengah sesi, sisa akun mana yang masih aman nggak kelihatan?"
threads=(f"SPILL REPO #69: SKILL ANTIGRAVITY. {hook} cockpit-tools, disukai 22.975 orang, kelola akun Antigravity plus pantau kuotanya dari satu tempat. Mulai dari buka panel kuotanya, pilih akun yang paling lega sebelum sesi panjang. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #69: SKILL ANTIGRAVITY. Yang paling kepakai malam ini cockpit-tools, disukai 22.975 orang. Dia pengelola akun buat Antigravity, Codex, Copilot, Windsurf, Kiro, Cursor, dan Gemini CLI, lengkap dengan ganti akun dan pantau kuota. Langkah pertamanya gampang: buka panel kuotanya, pilih akun yang sisa kuotanya paling lega, baru mulai sesi panjang.\n\nEmpat repo lainnya ada buat lihat konteks dan kuota 5H/7D real-time, satukan kuota banyak langganan di menu bar Mac, tampilkan angka konteks di composer, dan skill perencanaan plus TDD buat Antigravity 2.0.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
