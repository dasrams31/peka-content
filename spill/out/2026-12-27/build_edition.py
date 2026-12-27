#!/usr/bin/env python3
import json, random, sqlite3, string, os
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-27"; DATE="2026-12-27"; EP=67; AGENT="HERMES"; NEXT="OPENCODE"; SLUG="spill-repo-skill-hermes-edisi-67"
os.makedirs(OUT+"/carousel",exist_ok=True)
REPOS=[
 dict(name="junhoyeo/tokscale",stars=6104,forks=494,lang="Rust",lic="MIT",pushed="2026-12-27",display="6RB",
  desc="Kuota agent kamu habis, tapi kamu nggak tahu agent mana yang paling boros token? tokscale melacak pemakaian token lintas AI coding agent langsung dari terminal. Jadi kamu bisa lihat agent mana yang makan token paling banyak, bukan nebak dari tagihan doang. Ada juga leaderboard global dengan triliunan token yang sudah terlacak. Disukai 6.104 orang, lisensi MIT, update terakhir hari ini.",
  cocok="Buat yang jalanin Hermes bareng agent lain dan pengin tahu tokennya lari ke mana.",
  penjelasan="tokscale melacak pemakaian token lintas AI coding agent dari terminal. Kamu tahu agent mana yang paling boros, bukan nebak.",
  blog_extra="Cara pakainya secara umum: pasang tokscale, lalu buka laporan pemakaian tokennya dari terminal dan bandingkan antar agent yang kamu pakai. Dari situ kelihatan apakah Hermes yang paling boros, atau justru agent lain yang diam diam makan kuota. Leaderboard globalnya, dengan triliunan token terlacak, lebih buat seru seruan dan pembanding kasar. Yang paling kepakai tetap data pemakaianmu sendiri, karena itu yang menentukan skill atau kebiasaan mana yang perlu dipangkas."),
 dict(name="liaohch3/claude-tap",stars=3399,forks=302,lang="Python",lic="MIT",pushed="2026-12-26",display="3RB",
  desc="Hermes kamu ngirim apa aja sih ke API tiap sesi, kok konteksnya cepat penuh? claude-tap menangkap dan memeriksa lalu lintas API coding agent, termasuk Hermes, di penampil trace lokal. Kamu bisa lihat request yang benar benar dikirim, bukan cuma hasil akhirnya di chat. Ini ngebantu banget buat nemu prompt atau konteks yang kegedean dan ngabisin token. Disukai 3.399 orang, lisensi MIT.",
  cocok="Buat yang pengin audit isi request Hermes dan nemu sumber boros konteksnya.",
  penjelasan="claude-tap menangkap lalu lintas API Hermes di penampil trace lokal. Kamu lihat request aslinya, bukan cuma hasil akhirnya.",
  blog_extra="Cara pakainya secara umum: jalankan claude-tap, arahkan Hermes lewat jalur yang dia pantau, lalu buka trace-nya dan periksa request satu per satu. Perhatikan bagian konteks yang paling gemuk, misalnya riwayat atau instruksi yang ikut terkirim berulang ulang. Karena trace-nya lokal, data requestmu tetap di mesinmu sendiri, tapi tetap hati hati: trace bisa berisi prompt dan isi file, jadi jangan dibagikan mentah mentah ke orang lain."),
 dict(name="uzairansaruzi/hermex",stars=2349,forks=300,lang="Swift",lic="MIT",pushed="2026-12-26",display="2RB",
  desc="Hermes kamu jalan di server atau laptop, tapi ngontrolnya harus buka laptop terus? hermex itu aplikasi iPhone native buat agent Hermes kamu. Jadi agent yang biasanya kamu ajak ngobrol dari terminal bisa kamu pantau dan perintah dari HP. Dibangun pakai Swift, bukan webview tempelan, jadi rasanya aplikasi beneran. Disukai 2.349 orang, di-fork 300 kali, lisensi MIT.",
  cocok="Buat pengguna iPhone yang pengin Hermes-nya tetap bisa dijangkau dari HP.",
  penjelasan="hermex aplikasi iPhone native buat agent Hermes kamu. Pantau dan perintah agent dari HP, tanpa buka laptop.",
  blog_extra="Cara pakainya secara umum: pasang hermex di iPhone, sambungkan ke Hermes yang sudah jalan di mesinmu, lalu coba kirim satu perintah ringan dulu buat memastikan koneksinya beres. Karena ini menyambungkan HP ke agent yang bisa menjalankan tugas, perhatikan cara autentikasinya dan jangan buka akses agentmu ke internet publik tanpa pengaman. Buat yang sering ninggalin Hermes jalan sendiri, bisa mantau dari HP itu bedanya besar."),
 dict(name="abundantbeing/hermes-browser-extension",stars=1964,forks=199,lang="JavaScript",lic="MIT",pushed="2026-12-27",display="2RB",
  desc="Lagi baca halaman web, terus pengin Hermes langsung paham konteksnya tanpa copy paste panjang? Ekstensi ini panel samping native di browser buat Hermes Agent. Dia menyambungkan konteks web yang lagi kamu buka ke runtime Hermes lokalmu. Jadi halaman yang kamu baca bisa langsung jadi bahan kerja agent, bukan kamu salin manual sepotong sepotong. Disukai 1.964 orang, update terakhir hari ini.",
  cocok="Buat yang riset di browser dan pengin Hermes ikut baca halaman yang sama.",
  penjelasan="Panel samping browser buat Hermes Agent. Konteks halaman web yang kamu buka langsung nyambung ke Hermes lokalmu.",
  blog_extra="Cara pakainya secara umum: pasang ekstensinya di browser, pastikan Hermes lokalmu jalan, lalu buka halaman yang mau kamu bahas dan panggil panel sampingnya. Mulai dari satu halaman publik dulu buat lihat konteks apa saja yang ikut terkirim ke agent. Karena ekstensi browser bisa membaca isi halaman, cek izin yang dia minta dan jangan pakai di halaman sensitif sebelum kamu paham data apa yang dibagikan."),
 dict(name="edonadei/caliper",stars=251,forks=28,lang="Rust",lic="MIT",pushed="2026-12-23",display="251",
  desc="Skill dan rules Hermes kamu makin banyak, tapi mana yang beneran membantu dan mana yang cuma makan token? caliper menjalankan agent aslimu dengan dan tanpa skill, MCP, dan rules, lalu membandingkan hasilnya. Dia juga nunjukin berapa biaya token tiap tambahan itu. Mendukung Hermes, Claude Code, Codex, Pi, Antigravity, dan OpenCode. Kecil, disukai 251 orang, tapi idenya kepakai banget.",
  cocok="Buat yang koleksi skill-nya sudah numpuk dan pengin bersih bersih pakai data.",
  penjelasan="caliper uji agent dengan dan tanpa skill, MCP, dan rules. Kelihatan mana yang membantu dan berapa biaya tokennya.",
  blog_extra="Cara pakainya secara umum: pilih satu tugas nyata yang sering kamu kasih ke Hermes, jalankan caliper buat membandingkan kondisi dengan dan tanpa skill tertentu, lalu lihat beda hasil dan biaya tokennya. Skill yang nggak ngubah hasil tapi nambah token itu kandidat pertama buat dicabut. Ini cara bersih bersih yang pakai bukti, bukan perasaan, dan nyambung banget sama dua repo pertama edisi ini soal token dan trace."),
]
for r in REPOS:
    assert "\u2014" not in r["desc"]+r["cocok"]+r["blog_extra"]+r["penjelasan"] and "\u2013" not in r["desc"]+r["cocok"]+r["blog_extra"]+r["penjelasan"]
    assert len(r["penjelasan"])<=260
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
    tags=["Hermes","Skill"]+([r["lang"]] if r["lang"] else [])
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"Hermes","agent":"Hermes","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":tags,"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
hook="Kuota Hermes kamu habis, tapi nggak tahu agent mana yang paling boros token?"
threads=(f"SPILL REPO #67: SKILL HERMES. {hook} tokscale, disukai 6.104 orang, melacak token lintas agent dari terminal. Mulai dari buka laporan pemakaiannya, bandingkan Hermes sama agent lainmu, pangkas yang paling boros. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #67: SKILL HERMES. Yang paling kepakai malam ini tokscale, disukai 6.104 orang. Dia melacak pemakaian token lintas AI coding agent langsung dari terminal, jadi kamu tahu agent mana yang paling boros, bukan nebak dari tagihan doang. Langkah pertamanya gampang: buka laporan pemakaiannya, bandingkan Hermes sama agent lainmu, lalu pangkas skill atau kebiasaan yang paling makan token.\n\nEmpat repo lainnya ada buat memeriksa lalu lintas API Hermes di trace lokal, aplikasi iPhone native buat Hermes, panel browser yang menyambungkan konteks web ke Hermes lokal, dan uji skill mana yang beneran membantu versus cuma makan token.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
