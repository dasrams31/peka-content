#!/usr/bin/env python3
import json, random, sqlite3, string
OUT="/home/hatch/workspace/peka-content/spill/out/2026-12-26"; DATE="2026-12-26"; EP=66; AGENT="CLAUDE"; NEXT="HERMES"; SLUG="spill-repo-skill-claude-edisi-66"
REPOS=[
 dict(name="Paramchoudhary/ResumeSkills",stars=3759,forks=306,lang=None,lic="MIT",pushed="2026-06-19",display="4RB",
  desc="CV kamu mentok di screening ATS portal lamaran sebelum sempat dibaca manusia? ResumeSkills itu kumpulan skill agent buat optimasi CV, lamaran kerja, dan pengembangan karier. Claude bisa bantu nulis ulang CV, nyocokin kata kunci sama lowongan target, siapin jawaban wawancara, sampai nyusun strategi cari kerja yang lebih terarah. Jadi CV-nya nggak asal rapi, tapi disesuaikan sama posisi yang kamu incar. Disukai 3.759 orang, lisensi MIT.",
  cocok="Buat fresh graduate, pencari kerja, dan yang lagi pindah karier.",
  penjelasan="ResumeSkills bantu Claude optimasi CV buat screening ATS dan siapin wawancara. CV disesuaikan sama lowongan targetmu.",
  blog_extra="Cara pakainya secara umum: pasang skill-nya ke Claude Code, kasih CV kamu yang sekarang plus deskripsi lowongan yang kamu incar, lalu minta audit dulu bagian mana yang lemah di mata screening ATS. Dari situ minta versi revisinya, tapi tetap cek sendiri tiap klaim pengalaman biar nggak ada yang dilebihkan. Skill yang sama juga bisa dipakai buat latihan wawancara dan nyusun strategi lamaran berikutnya. Update terakhirnya memang 19 Juni 2026, jadi anggap ini paket skill yang sudah matang, bukan yang lagi aktif dikembangkan tiap minggu."),
 dict(name="Ryze-AI-Adgent/marketing-engineering-skills",stars=10215,forks=624,lang="JavaScript",lic="tidak terisi",pushed="2026-12-23",display="10RB",
  desc="Iklan Google Ads dan Meta Ads kamu jalan, tapi baca hasilnya masih tebak tebakan? Repo ini isinya 49 skill marketing gratis buat Claude Code dan claude.ai. Cakupannya Google Ads, Meta Ads, SEO, sampai visibilitas brand di jawaban AI. Ada juga konektor MCP Ryze buat Google Ads dan Meta Ads, jadi Claude bisa nyambung ke data iklanmu, bukan cuma ngasih saran umum. Disukai 10.215 orang, paling ramai di edisi ini.",
  cocok="Buat marketer, pemilik bisnis, dan freelancer ads yang sudah pakai Claude.",
  penjelasan="49 skill marketing buat Claude, dari Google Ads dan Meta Ads sampai SEO. Ada konektor MCP ke data iklanmu juga.",
  blog_extra="Cara pakainya secara umum: pasang skill marketing yang kamu butuhin ke Claude, lalu mulai dari satu tugas konkret, misalnya audit struktur kampanye atau riset kata kunci SEO, sebelum nyambungkan data iklan beneran lewat MCP-nya. Karena ini nyentuh akun iklan, baca dulu izin yang diminta konektornya dan jangan kasih akses lebih dari yang perlu. Lisensi repo ini tidak terisi di GitHub, jadi baca file di repo-nya langsung sebelum dipakai buat kerjaan klien atau komersial."),
 dict(name="deanpeters/Product-Manager-Skills",stars=8476,forks=1011,lang="HTML",lic="NOASSERTION",pushed="2026-12-11",display="8RB",
  desc="Jadi product manager tapi framework-nya masih ngumpulin dari ingatan tiap rapat? Repo ini kerangka skill product management yang dibangun dari metode yang sudah teruji di lapangan. Dibuat buat Claude Code, Cowork, Codex, dan agent AI lain, jadi alur mikir PM-nya bisa dipanggil sebagai skill, bukan cuma dibaca sebagai artikel. Cocok buat nyusun keputusan produk yang lebih rapi dan konsisten. Disukai 8.476 orang, di-fork 1.011 kali.",
  cocok="Buat product manager, founder, dan mahasiswa yang lagi belajar product.",
  penjelasan="Kerangka skill product management dari metode teruji buat Claude dan agent lain. Keputusan produk jadi lebih rapi.",
  blog_extra="Cara pakainya secara umum: pasang skill-nya, lalu panggil buat satu keputusan nyata yang lagi kamu hadapi, misalnya memprioritaskan fitur atau nyusun hipotesis produk, dan bandingkan hasilnya sama cara timmu biasanya. Nilai repo kayak gini ada di konsistensi kerangkanya, bukan di jawaban sekali jadi. Lisensinya tercatat NOASSERTION di GitHub, jadi cek file lisensinya langsung sebelum dipakai di lingkungan kantor."),
 dict(name="twostraws/SwiftUI-Agent-Skill",stars=6826,forks=278,lang=None,lic="MIT",pushed="2026-10-26",display="7RB",
  desc="Claude kamu nulis SwiftUI tapi polanya sering meleset dari cara SwiftUI yang bener? Repo ini skill agent khusus SwiftUI buat Claude Code, Codex, dan alat AI lain. Tujuannya satu: agent yang bantu ngoding aplikasi Apple kamu diarahkan pakai pola SwiftUI yang tepat, bukan asal jalan. Kecil dan fokus, beda sama koleksi skill raksasa yang isinya campur aduk. Disukai 6.826 orang, lisensi MIT.",
  cocok="Buat developer iOS dan macOS yang ngoding SwiftUI bareng agent AI.",
  penjelasan="Skill SwiftUI khusus buat Claude Code dan Codex. Agent diarahkan pakai pola SwiftUI yang bener, bukan asal jalan.",
  blog_extra="Cara pakainya secara umum: pasang skill ini di proyek SwiftUI kamu, lalu minta agent bikin atau benerin satu layar yang spesifik dan periksa apakah pola yang dipakai sudah sesuai kebiasaan SwiftUI modern. Skill fokus kayak gini biasanya lebih kepakai daripada instruksi umum yang panjang, karena agent diarahkan di satu domain yang jelas. Bahasa utama repo ini tidak terisi di GitHub, dan update terakhirnya 26 Oktober 2026."),
 dict(name="zarazhangrui/codebase-to-course",stars=5916,forks=580,lang="CSS",lic="tidak terisi",pushed="2026-03-30",display="6RB",
  desc="Aplikasi hasil vibe coding kamu jalan, tapi kamu sendiri nggak paham isi codebase-nya? Skill Claude Code ini mengubah codebase apa pun jadi kursus HTML satu halaman yang interaktif dan enak dibaca. Dibuat khusus buat vibe coder non-teknis yang pengin ngerti apa yang sebenarnya sudah dibangun agent-nya. Jadi bukan cuma dapat aplikasi jadi, kamu juga dapat peta buat belajar isinya. Disukai 5.916 orang, di-fork 580 kali.",
  cocok="Buat vibe coder dan pemula yang pengin paham codebase hasil agent-nya.",
  penjelasan="Skill ini ubah codebase jadi kursus HTML interaktif satu halaman. Kamu paham isi aplikasi hasil vibe coding-mu.",
  blog_extra="Cara pakainya secara umum: arahkan skill ini ke codebase yang mau kamu pelajari, lalu buka halaman kursus HTML yang dihasilkan dan jalanin materinya dari awal. Ini ngebantu banget sebelum kamu minta agent nambah fitur baru, karena kamu jadi tahu bagian mana yang nyambung ke mana. Lisensi repo ini tidak terisi di GitHub dan update terakhirnya 30 Maret 2026, jadi cek dulu isinya sebelum dipakai buat proyek komersial."),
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
    tags=["Claude","Skill"]+([r["lang"]] if r["lang"] else [])
    data["tools"].append({"name":r["name"],"owner":owner,"repo":repo,"url":f"https://github.com/{r['name']}","stars":r["stars"],"stars_display":r["display"],"forks":r["forks"],"language":r["lang"],"license":r["lic"],"desc":r["desc"],"cocok":r["cocok"],"category":"Claude","agent":"Claude","edition":EP,"edition_label":f"Edisi #{EP}","date":DATE,"blog":SLUG,"tags":tags,"origin":"SPILL"})
data["generated"]=DATE; json.dump(data,open(tp,"w"),indent=1,ensure_ascii=False); print("tools",len(data["tools"]))
spec={"agent":AGENT,"next":NEXT,"episode":EP,"repos":[{"name":r["name"],"stars":r["display"],"desc":r["desc"],"cocok":r["cocok"],"shortlink":r["shortlink"]} for r in REPOS],"out_dir":f"{OUT}/carousel"}
json.dump(spec,open(f"{OUT}/spec.json","w"),indent=1,ensure_ascii=False)
hook="CV kamu mentok di screening ATS portal lamaran sebelum dibaca manusia?"
threads=(f"SPILL REPO #66: SKILL CLAUDE. {hook} ResumeSkills, disukai 3.759 orang, bikin Claude bantu optimasi CV dan siapin wawancara. Mulai dari kasih CV plus lowongan targetmu, minta audit kata kunci ATS dulu sebelum kirim. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads)<=500, len(threads)
open(f"{OUT}/caption-threads.txt","w").write(threads+"\n")
fb=(f"{hook}\n\nSPILL REPO #66: SKILL CLAUDE. Yang paling kepakai malam ini ResumeSkills, disukai 3.759 orang. Dia bikin Claude bantu optimasi CV buat screening ATS, nyocokin kata kunci sama lowongan target, sampai siapin jawaban wawancara. Langkah pertamanya gampang: kasih CV kamu plus deskripsi lowongan yang kamu incar, lalu minta audit kata kunci ATS dulu sebelum lamaran dikirim.\n\nEmpat repo lainnya ada buat 49 skill marketing Google Ads dan Meta Ads, kerangka product manager, skill SwiftUI buat aplikasi Apple, dan ubah codebase jadi kursus interaktif buat vibe coder.\n\nRepo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt","w").write(fb)
print("threads",len(threads)); print("OK")
