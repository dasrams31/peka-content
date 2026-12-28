#!/usr/bin/env python3
import json, random, sqlite3, string, os
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-28"; DATE="2026-12-28"; EP=68; AGENT="OPENCODE"; NEXT="ANTIGRAVITY"; SLUG="spill-repo-skill-opencode-edisi-68"
os.makedirs(OUT+"/carousel",exist_ok=True)
REPOS=[
 dict(name="slkiser/opencode-quota",stars=1246,forks=149,lang="TypeScript",lic="MIT",pushed="2026-12-28",display="1RB",
  install="npx skills add slkiser/opencode-quota -g",
  desc="Kuota OpenCode kamu habis di tengah sesi, tanpa tahu sisa dan kapan resetnya? opencode-quota menampilkan rate limit, timer reset, dan belanja API langsung di dalam OpenCode. Dia melacak Claude, Codex, Copilot, Cursor, Gemini, dan 10 provider lain lebih, termasuk provider custom. Jadi kamu tahu provider mana yang paling dekat limit. Disukai 1.246 orang, lisensi MIT.",
  cocok="Buat pengguna OpenCode yang sering kena limit di tengah jalan dan pengin lihat sisa kuotanya tanpa keluar aplikasi.",
  penjelasan="opencode-quota menampilkan rate limit, timer reset, dan belanja API di dalam OpenCode. Sisa kuota kelihatan sebelum sesi panjang dimulai.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya, buka panel kuotanya di OpenCode, lalu cek provider mana yang paling dekat limit dan kapan resetnya sebelum mulai sesi panjang. Kalau satu provider sudah mepet, kamu bisa pindah provider duluan, bukan nunggu kena limit di tengah tugas. Perhatikan juga provider custom yang kamu pakai, karena repo ini mendukung provider di luar daftar bawaannya. Data kuota itu sensitif buat sebagian orang, jadi cek dulu dari mana plugin ini mengambil datanya dan jangan bagikan tangkapan layarnya mentah mentah."),
 dict(name="cortexkit/magic-context",stars=2741,forks=172,lang="TypeScript",lic="MIT",pushed="2026-12-28",display="3RB",
  install="npx skills add cortexkit/magic-context -g",
  desc="Sesi OpenCode kamu makin panjang, konteksnya penuh, terus agent mulai lupa keputusan awal? magic-context lapisan memori buat coding agent yang mengelola konteksnya sendiri. Klaim repo-nya: konteks tanpa batas, satu sesi buat selamanya. Bagian dari CortexKit, disukai 2.741 orang, lisensi MIT. Klaim itu tetap klaim repo, hasil di proyekmu bisa beda.",
  cocok="Buat yang sesi codingnya panjang dan capek ngulang konteks yang sama tiap sesi baru.",
  penjelasan="magic-context lapisan memori yang mengelola konteks coding agent sendiri. Klaimnya satu sesi bisa jalan terus tanpa lupa.",
  blog_extra="Cara pakainya secara umum: pasang magic-context, lalu jalankan satu sesi panjang yang biasanya bikin agent mulai lupa, dan bandingkan apakah keputusan awal sesi masih diingat di akhir. Uji pakai tugas nyata, bukan tugas mainan, karena memori yang bagus baru kelihatan di sesi yang beneran panjang. Ingat klaim konteks tanpa batas itu klaim dari repo-nya, bukan janji yang sudah kami uji di semua proyek. Kalau hasilnya cocok, kamu hemat waktu ngulang penjelasan yang sama di tiap sesi baru."),
 dict(name="jgravelle/jcodemunch-mcp",stars=2931,forks=379,lang="Python",lic="NOASSERTION (gratis non-komersial, komersial lisensi sekali bayar)",pushed="2026-12-28",display="3RB",
  install="uv tool install jcodemunch-mcp",
  desc="OpenCode kamu baca file utuh cuma buat nemu satu fungsi, tokennya kebuang di situ? jcodemunch-mcp mengambil kode di level simbol, jadi agent ambil fungsi yang dibutuhkan, bukan seluruh file. Jalan lokal, benchmark repo-nya catat 96,2 persen token lebih hemat per lookup. Disukai 2.931 orang. Gratis non-komersial, komersial lisensi sekali bayar.",
  cocok="Buat yang proyeknya besar dan tokennya habis buat baca file yang sebenarnya nggak perlu dibaca utuh.",
  penjelasan="jcodemunch-mcp ambil fungsi yang dibutuhkan, bukan file utuh. Benchmark repo-nya catat 96,2 persen token lebih hemat per lookup.",
  blog_extra="Cara pakainya secara umum: pasang server MCP-nya, sambungkan ke OpenCode, lalu kasih tugas yang biasanya bikin agent membaca banyak file, dan bandingkan pemakaian tokennya. Angka 96,2 persen itu dari benchmark repo-nya sendiri dengan 15 lookup, jadi anggap sebagai gambaran, bukan garansi buat proyekmu. Karena dia jalan lokal, kode proyekmu tidak perlu dikirim ke layanan luar buat diindeks. Dan baca lisensinya baik baik: gratis buat pemakaian non-komersial, sedangkan pemakaian komersial butuh lisensi sekali bayar."),
 dict(name="logancyang/obsidian-copilot",stars=8164,forks=800,lang="TypeScript",lic="AGPL-3.0",pushed="2026-12-28",display="8RB",
  install="npx skills add logancyang/obsidian-copilot -g",
  desc="Catatanmu numpuk di Obsidian, tapi OpenCode kamu nggak bisa ikut baca konteksnya? obsidian-copilot menjalankan agent langsung di dalam Obsidian, termasuk OpenCode, Codex, dan Claude Code. Vault catatanmu jadi bahan kerja agent, tanpa copy paste sepotong sepotong. Repo terbesar edisi ini, disukai 8.164 orang, lisensi AGPL-3.0.",
  cocok="Buat pengguna Obsidian yang pengin OpenCode ikut kerja dari catatan yang sudah dia kumpulkan.",
  penjelasan="obsidian-copilot menjalankan OpenCode dan agent lain di dalam Obsidian. Vault catatanmu jadi bahan kerja agent.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya di Obsidian, sambungkan OpenCode, lalu mulai dari satu folder catatan yang tidak sensitif buat melihat konteks apa saja yang dibaca agent. Vault biasanya berisi catatan pribadi, jadi perhatikan izin dan folder mana saja yang kamu buka buat agent. Buat yang sudah bertahun tahun mengumpulkan catatan, agent yang bisa membaca vault itu bedanya besar dibanding agent yang mulai dari nol tiap sesi. Lisensinya AGPL-3.0, jadi perhatikan syaratnya kalau mau kamu ubah dan sebarkan lagi."),
 dict(name="agent-of-empires/agent-of-empires",stars=5519,forks=465,lang="Rust",lic="MIT",pushed="2026-12-28",display="6RB",
  install="brew install aoe",
  desc="Agent OpenCode kamu jalan banyak sekaligus, tapi mantainya harus duduk di depan laptop terus? agent-of-empires mengelola banyak agent Claude Code dan OpenCode dari TUI atau web, gampang diakses dari HP. Dia juga mendukung Gemini CLI, Copilot CLI, dan agent lain. Sesi paralel bisa kamu pantau dari mana saja. Disukai 5.519 orang, lisensi MIT.",
  cocok="Buat yang jalanin banyak sesi OpenCode paralel dan pengin mantainya dari HP.",
  penjelasan="agent-of-empires kelola banyak agent OpenCode dari TUI atau web. Sesi paralel bisa dipantau dari HP.",
  blog_extra="Cara pakainya secara umum: pasang agent-of-empires, daftarkan sesi OpenCode yang mau kamu kelola, lalu coba pantau satu sesi dari web atau HP sebelum membuka aksesnya lebih jauh. Karena ini membuka jalan ke agent yang bisa menjalankan tugas di mesinmu, perhatikan cara autentikasinya dan jangan buka aksesnya ke internet publik tanpa pengaman. Buat yang menjalankan banyak sesi paralel, bisa melihat semua sesi dari satu tempat itu menghemat banyak bolak balik terminal. Dibangun pakai Rust dan lisensinya MIT."),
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
    tags=["OpenCode","Skill"]+([r["lang"]] if r["lang"] else [])
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"OpenCode","agent":"OpenCode","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":tags,"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
reel={"agent":AGENT,"episode":EP,"next":NEXT,"repos":[{"name":r["name"],"stars":r["display"],"install":r["install"],"penjelasan":r["penjelasan"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS]}
json.dump(reel,open(f"{OUT}/reel-spec.json","w"),indent=1,ensure_ascii=False)
hook="Kuota OpenCode kamu habis di tengah sesi, tanpa tahu sisa dan kapan resetnya?"
threads=(f"SPILL REPO #68: SKILL OPENCODE. {hook} opencode-quota, disukai 1.246 orang, menampilkan rate limit dan timer reset 10 provider lebih di dalam OpenCode. Mulai dari buka panel kuotanya, cek provider mana yang paling dekat limit sebelum sesi panjang. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #68: SKILL OPENCODE. Yang paling kepakai malam ini opencode-quota, disukai 1.246 orang. Dia menampilkan rate limit, timer reset, dan belanja API langsung di dalam OpenCode, melacak Claude, Codex, Copilot, Cursor, Gemini, dan 10 provider lain lebih. Langkah pertamanya gampang: buka panel kuotanya, cek provider mana yang paling dekat limit, lalu pindah provider duluan sebelum kena limit di tengah tugas.\n\nEmpat repo lainnya ada buat memori konteks yang mengelola dirinya sendiri, ambil fungsi tanpa baca file utuh biar token hemat, menjalankan OpenCode di dalam Obsidian, dan mengelola banyak sesi agent dari HP.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
