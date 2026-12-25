#!/usr/bin/env python3
import json, random, sqlite3, string
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-25"; DATE="2026-12-25"; EP=65; AGENT="ANTIGRAVITY"; NEXT="CLAUDE"; SLUG="spill-repo-skill-antigravity-edisi-65"
REPOS=[
 dict(name="minhdevtry/agy-byom",stars=345,forks=94,lang="Go",lic="MIT",pushed="2026-12-23",display="345",
  desc="Kuota model bawaan Antigravity kamu habis di tengah kerja, padahal langganan model lain masih nganggur? agy-byom itu plugin open source yang bawa modelmu sendiri masuk ke Antigravity. Langganan ChatGPT, Kiro, Anthropic, API yang cocok sama OpenAI atau Anthropic, sampai model lokal Ollama dan LM Studio bisa muncul di pemilih modelnya. Jalannya lewat gateway lokal, tanpa ngoprek aplikasi aslinya. Disukai 345 orang, lisensi MIT.",
  cocok="Buat yang Antigravity-nya sering mentok kuota padahal punya langganan atau model lokal lain.",
  penjelasan="agy-byom bawa modelmu sendiri masuk ke pemilih model Antigravity. Kuota bawaan habis, kerjaan tetap jalan.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya, sambungkan akun atau API yang kamu punya lewat gateway lokalnya, lalu pilih model itu langsung dari pemilih model Antigravity. Model bawaanmu juga bisa dipakai di Orchestrator, Executor, dan mode swarm, di aplikasi, IDE, maupun CLI-nya. Catatan jujurnya, ini plugin independen, bukan buatan Google, jadi cek dulu aturan akun yang kamu sambungkan sebelum dipakai buat kerjaan penting."),
 dict(name="kaochenlong/spectra-app",stars=789,forks=33,lang="TypeScript",lic="NOASSERTION",pushed="2026-12-18",display="789",
  desc="Agent Antigravity kamu langsung ngoding tanpa rencana, lalu hasilnya melenceng dari yang kamu mau? Spectra itu alat pengembangan berbasis spesifikasi, isinya aplikasi desktop, CLI, dan skill buat coding agent termasuk Antigravity. Agent-nya yang ngusulin perubahan, nulis spesifikasi, dan ngerjain tugasnya, kamu tinggal pantau progresnya dari aplikasi. Nggak perlu lagi ngurus folder spesifikasi dan file Markdown manual. Disukai 789 orang.",
  cocok="Buat yang pengin agent-nya mikir dan nulis rencana dulu sebelum nyentuh kode.",
  penjelasan="Spectra bikin agent nulis spesifikasi dan rencana dulu sebelum ngoding. Progresnya kamu pantau dari aplikasi desktop.",
  blog_extra="Cara pakainya secara umum: pasang skill Spectra ke Antigravity, minta agent ngusulin perubahan buat fitur yang mau kamu bikin, lalu baca dan setujui spesifikasinya di aplikasi desktop sebelum tugasnya jalan. Progres tugas kebaca otomatis dari checklist Markdown, dan kerjaan yang selesai bisa diarsipkan sekali klik. Ada juga pemindaian buat nemuin pertentangan dan celah antar usulan, spesifikasi, desain, dan tugas. Lisensinya tercatat NOASSERTION di GitHub, jadi baca file lisensinya langsung sebelum dipakai buat proyek komersial."),
 dict(name="ChrisTitusTech/titstack",stars=353,forks=46,lang="Shell",lic="MIT",pushed="2026-12-17",display="353",
  desc="Hasil kerja Antigravity kamu kelihatan jadi, tapi pas dicek ternyata banyak yang kelewat? titstack itu revamp buat Antigravity yang nambahin skill putaran review ke alur kerjanya. Jadi hasil agent nggak langsung dianggap beres, tapi dicek ulang dalam putaran peninjauan sebelum kamu terima. Cocok buat yang capek nemuin lubang di hasil agent belakangan. Disukai 353 orang, lisensi MIT.",
  cocok="Buat yang pengin hasil Antigravity-nya direview dulu, bukan langsung dipercaya.",
  penjelasan="titstack nambahin putaran review ke Antigravity. Hasil agent dicek ulang sebelum kamu terima.",
  blog_extra="Cara pakainya secara umum: pasang titstack ke Antigravity kamu, lalu jalankan tugas seperti biasa dan biarkan putaran review-nya memeriksa hasil kerja agent sebelum dinyatakan selesai. Pola ini ngebantu nangkap bagian yang kelewat atau nggak nyambung sama permintaan awal, yang biasanya baru ketahuan pas kamu cek manual. Karena ini revamp komunitas, bukan bawaan resmi, simpan salinan konfigurasi lamamu dulu sebelum masang, biar gampang balik kalo nggak cocok."),
 dict(name="lbc9168/antigravity-codex-worker",stars=267,forks=9,lang="PowerShell",lic="MIT",pushed="2026-12-13",display="267",
  desc="Konteks Antigravity kamu penuh cuma buat baca log dan diff panjang dari tugas besar? Skill ini bikin Gemini atau Opus di Antigravity jadi arsitek dan peninjau, sementara nulis kodenya didelegasikan ke Codex CLI lokal dalam sandbox. Spesifikasi tugasnya ditulis ringkas, lognya disimpan terpisah, dan hasil akhirnya balik sebagai patch yang ringkas buat direview. Tanpa jembatan MCP atau perantara pihak ketiga. Disukai 267 orang, lisensi MIT.",
  cocok="Buat yang punya Codex CLI lokal dan pengin Antigravity fokus di rencana dan review.",
  penjelasan="Skill ini bikin Antigravity jadi arsitek dan peninjau, Codex lokal yang nulis kode di sandbox. Konteks tetap ramping.",
  blog_extra="Cara pakainya secara umum: pasang skill-nya ke Antigravity dan pastikan Codex CLI lokalmu sudah jalan, lalu minta Antigravity nyusun spesifikasi tugas yang ringkas buat dikerjakan Codex di sandbox. Log panjangnya disimpan ke file terpisah, dan yang balik ke Antigravity cuma patch bersih plus ringkasannya buat direview bertahap. Pembagian peran ini bikin jendela konteks orchestrator nggak ketimbun isi codebase dan log mentah. Jalan di Windows, macOS, dan Linux lewat skrip pendampingnya."),
 dict(name="biTQ-m/awesome-antigravity-plugins",stars=253,forks=140,lang="Python",lic="NOASSERTION",pushed="2026-12-25",display="253",
  desc="Plugin Antigravity yang bagus itu nyebar di mana mana, nyarinya capek sendiri? Repo ini daftar kurasi plugin Google Antigravity yang dikumpulin di satu tempat. Isinya ada plugin UI, HUD desktop, statusline CLI, bundel MCP, skill, sampai ekstensi marketplace. Tinggal telusuri kategorinya, pilih yang nyambung sama kebutuhanmu, lalu buka repo aslinya. Disukai 253 orang, di-fork 140 kali.",
  cocok="Buat yang baru mulai ngulik Antigravity dan pengin peta pluginnya dulu.",
  penjelasan="Daftar kurasi plugin Antigravity dalam satu tempat. Tinggal telusuri kategorinya dan pilih yang kepakai.",
  blog_extra="Cara pakainya secara umum: buka daftarnya, telusuri kategori yang kamu butuhin, misalnya bundel MCP buat nambah kemampuan agent atau statusline CLI buat mantau pemakaian, lalu lanjut ke repo asli tiap plugin buat masangnya. Karena ini daftar kurasi, kualitas tiap plugin tetap tanggung jawab pembuatnya masing masing, jadi cek star, update terakhir, dan lisensinya sebelum masang. Lisensi repo daftarnya sendiri tercatat NOASSERTION di GitHub."),
]
for r in REPOS:
    assert "\u2014" not in r["desc"]+r["cocok"]+r["blog_extra"] and "\u2013" not in r["desc"]+r["cocok"]+r["blog_extra"]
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
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"Antigravity","agent":"Antigravity","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":["Antigravity","Skill",r["lang"]],"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
hook="Kuota Antigravity kamu habis di tengah kerja, padahal langganan model lain masih nganggur?"
threads=(f"SPILL REPO #65: SKILL ANTIGRAVITY. {hook} agy-byom, disukai 345 orang, bawa modelmu sendiri masuk ke pemilih model Antigravity lewat gateway lokal. Mulai dari buka slide pertamanya, sambungkan akun atau model lokalmu, lalu tes satu tugas kecil. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #65: SKILL ANTIGRAVITY. Yang paling kepakai malam ini agy-byom, disukai 345 orang. Dia bawa langganan ChatGPT, Kiro, Anthropic, API lain, sampai model lokal Ollama masuk ke pemilih model Antigravity, lewat gateway lokal tanpa ngoprek aplikasi aslinya. Langkah pertamanya gampang: buka slide pertamanya, sambungkan akun atau model lokalmu, lalu tes satu tugas kecil.\n\nEmpat repo lainnya ada buat rencana spesifikasi sebelum ngoding, putaran review hasil agent, delegasi nulis kode ke Codex lokal, dan daftar kurasi plugin Antigravity.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
