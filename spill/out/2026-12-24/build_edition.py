#!/usr/bin/env python3
import json, os, random, sqlite3, string, subprocess, sys

OUT = "/home/hatch/workspace/peka-content/spill/out/2026-12-24"
DATE = "2026-12-24"
EP = 64
AGENT = "OPENCODE"
NEXT = "ANTIGRAVITY"
SLUG = "spill-repo-skill-opencode-edisi-64"

REPOS = [
 dict(name="exa-labs/exa-mcp-server", stars=5372, forks=428, lang="TypeScript", lic="MIT", pushed="2026-12-19", display="5,4RB",
  desc="OpenCode kamu jawab pakai data lama karena nggak bisa browsing sendiri? Exa MCP Server nyambungin OpenCode ke pencarian web dan pembacaan halaman lewat MCP. Kamu bisa minta dia cari info terbaru, lalu baca isi halamannya sebagai teks bersih buat diringkas. Ada juga skill pencarian bawaannya buat riset yang butuh sumber segar. Disukai 5.372 orang, lisensi MIT.",
  cocok="Buat yang OpenCode-nya sering mentok info terbaru dan capek copas hasil browsing manual.",
  penjelasan="Exa MCP Server nyambungin OpenCode ke pencarian web dan pembacaan halaman. Jawabannya nggak pakai data lama lagi.",
  blog_extra="Cara pakainya secara umum: sambungkan Exa sebagai MCP server di konfigurasi OpenCode, lalu minta agent cari topik terbaru dan baca sumbernya langsung. Hasil pencarian balik sebagai teks bersih, jadi agent bisa ringkas dan kutip tanpa kamu copas isi halaman satu satu. Server host-nya bisa dipakai anonim dengan batas pemakaian, dan ada skill pencarian bawaan buat riset yang lebih rapi. Ini yang paling kepakai malam ini karena pain data lama kena ke hampir semua pengguna agent."),
 dict(name="joshuadavidthomas/opencode-agent-memory", stars=383, forks=30, lang="TypeScript", lic="MIT", pushed="", display="383",
  desc="OpenCode kamu lupa lagi tiap ganti sesi, padahal kemarin udah dijelasin panjang lebar? Plugin ini ngasih dia blok memori Markdown yang bisa dia baca dan ubah sendiri. Ada blok persona, blok tentang kamu, dan blok proyek, plus jurnal buat nyimpan temuan penting. Memorinya awet lewat ganti sesi dan compaction, jadi konteks nggak mulai dari nol terus. Disukai 383 orang, lisensi MIT.",
  cocok="Buat yang capek ngulang konteks proyek yang sama tiap buka OpenCode.",
  penjelasan="Plugin ini ngasih OpenCode blok memori Markdown yang awet antar sesi. Konteks proyekmu nggak mulai dari nol terus.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya, lalu isi blok persona, blok tentang kamu, dan blok proyek sesuai kebutuhanmu. Agent bisa baca dan ubah blok itu sendiri pakai tool memori bawaan, dan kamu tetap bisa edit file Markdown-nya langsung kapan pun. Jurnalnya nyimpan temuan dan keputusan penting, bisa dicari lagi secara semantik. Catatan jujurnya, plugin ini masih berlabel eksperimental dari pembuatnya."),
 dict(name="omagents/omagents", stars=329, forks=2, lang="JavaScript", lic="MIT", pushed="", display="329",
  desc="Skill OpenCode kamu numpuk tapi yang kepanggil sering nggak nyambung sama tugasnya? OmAgents itu toolkit berisi 31 skill, gabungan 16 skill OmAgents dan 15 Superpowers. Isi skill baru dimuat pas dipilih, jadi prompt awal tetap ramping dan kuota konteks nggak kebuang percuma. Ada juga job board buat subagent latar dan integrasi MCP buat riset. Disukai 329 orang, lisensi MIT.",
  cocok="Buat yang pengin stok skill lengkap tanpa bikin OpenCode berat di awal sesi.",
  penjelasan="OmAgents berisi 31 skill yang baru dimuat pas dipilih. Stok lengkap, prompt awal tetap ramping.",
  blog_extra="Cara pakainya secara umum: pasang toolkit-nya ke OpenCode, restart, lalu biarkan routing-nya milih skill yang nyambung sama tugasmu. Isi lengkap skill baru dimuat pas dipilih, jadi katalog besar nggak menuhin prompt dari awal. Di dalamnya ada alur Superpowers buat perencanaan dan testing, deep research, plus job board buat kerja subagent di latar. Buat yang skill-nya udah banyak, pola muat sesuai kebutuhan ini yang paling kerasa hematnya."),
 dict(name="antongulin/opencode-skill-creator", stars=208, forks=27, lang="TypeScript", lic="Apache-2.0", pushed="", display="208",
  desc="Skill bikinanmu sendiri nggak pernah kepanggil, atau malah kepanggil di tugas yang salah? Skill Creator ini bantu bikin, ngetes, dan ngerapikan skill OpenCode dari awal. Ada 14 tool buat validasi, uji pemicu, dan bandingin hasil sebelum skill-nya dipasang. Jadi kamu tahu skill-nya beneran jalan, bukan cuma nebak dari deskripsinya. Disukai 208 orang, lisensi Apache-2.0.",
  cocok="Buat yang mulai bikin skill sendiri dan pengin hasilnya terukur.",
  penjelasan="Skill Creator bantu bikin dan ngetes skill OpenCode pakai 14 tool. Pemicunya terukur, bukan tebakan.",
  blog_extra="Cara pakainya secara umum: pasang plugin-nya, lalu minta OpenCode bikinkan skill buat tugas yang sering kamu ulang. Dia bantu nyusun drafnya, bikin contoh uji kapan skill harus kepanggil dan kapan nggak, lalu ngukur ketepatan pemicunya. Hasil uji bisa kamu lihat dan bandingkan sebelum skill-nya dipasang beneran. Ini adaptasi independen dari skill-creator punya Anthropic, ditulis ulang buat OpenCode."),
 dict(name="juhas96/opencode-plugin-preload-skills", stars=13, forks=4, lang="TypeScript", lic="MIT", pushed="", display="13",
  desc="Kuota konteks OpenCode kamu habis cuma buat muat skill yang belum tentu kepakai? Plugin preload ini muat skill sesuai konteks, misalnya pas kamu nyentuh file Python atau TypeScript. Ada batas token yang bisa kamu atur, mode ringkasan, dan laporan skill mana yang beneran kepakai. Skill yang nggak relevan nggak ikut menuhin prompt. Disukai 13 orang, lisensi MIT.",
  cocok="Buat yang skill-nya banyak dan pengin konteks tetap hemat.",
  penjelasan="Plugin preload muat skill sesuai konteks dengan batas token yang bisa diatur. Yang nggak relevan nggak ikut menuhin prompt.",
  blog_extra="Cara pakainya secara umum: daftarkan plugin-nya, lalu atur skill mana yang selalu dimuat dan skill mana yang baru muncul pas jenis file atau kata kunci tertentu ketemu. Batas tokennya bisa kamu kunci biar skill nggak ngabisin jendela konteks, dan ada mode ringkasan buat skill yang panjang. Laporan pemakaiannya nunjukin skill mana yang beneran kepakai, jadi yang nganggur bisa kamu pensiunkan. Star-nya memang masih kecil, tapi pain yang dia selesaikan nyata buat yang skill-nya udah puluhan."),
]

for r in REPOS:
    assert "\u2014" not in r["desc"] + r["cocok"] and "\u2013" not in r["desc"] + r["cocok"]

# 1b shortlinks admin DB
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
        con.execute("INSERT INTO links (user_id, ip_hash, code, target_url, title, is_active, clicks) VALUES (1, '12ca17b49af2289436f303e0166030a2', ?, ?, ?, 1, 0)", (code, url, r["name"]))
        con.commit()
    r["shortlink"] = f"https://s.peka.ai.id/{code}"
    shortlinks[url] = r["shortlink"]
con.close()
json.dump(shortlinks, open(f"{OUT}/shortlinks.json", "w"), indent=1)
json.dump(REPOS, open(f"{OUT}/repos.json", "w"), indent=1, ensure_ascii=False)
print("shortlinks", shortlinks)

# tools.json
tp = "/home/hatch/workspace/peka-tools/tools.json"
data = json.load(open(tp))
names = {t["name"] for t in data["tools"]}
for r in REPOS:
    if r["name"] in names:
        print("tools skip dup", r["name"]); continue
    owner, repo = r["name"].split("/")
    data["tools"].append({
        "name": r["name"], "owner": owner, "repo": repo,
        "url": f"https://github.com/{r['name']}",
        "stars": r["stars"], "stars_display": r["display"], "forks": r["forks"],
        "language": r["lang"], "license": r["lic"],
        "desc": r["desc"], "cocok": r["cocok"],
        "category": "OpenCode", "agent": "OpenCode",
        "edition": EP, "edition_label": f"Edisi #{EP}", "date": DATE,
        "blog": SLUG, "tags": ["OpenCode", "Skill", r["lang"]], "origin": "SPILL",
    })
data["generated"] = DATE
json.dump(data, open(tp, "w"), indent=1, ensure_ascii=False)
print("tools total", len(data["tools"]))

# spec + carousel
spec = {"agent": AGENT, "next": NEXT, "episode": EP,
        "repos": [{"name": r["name"], "stars": r["display"], "desc": r["desc"], "cocok": r["cocok"], "shortlink": r["shortlink"]} for r in REPOS],
        "out_dir": f"{OUT}/carousel"}
json.dump(spec, open(f"{OUT}/spec.json", "w"), indent=1, ensure_ascii=False)

# captions
hook = "OpenCode kamu lupa konteks tiap ganti sesi, atau kuotanya habis dimakan skill yang nggak kepakai?"
threads = (f"SPILL REPO #64: SKILL OPENCODE. {hook} Exa MCP Server, disukai 5.372 orang, nyambungin OpenCode ke pencarian web biar jawabannya nggak pakai data lama. "
           "Mulai dari buka slide pertamanya, sambungkan, lalu minta dia cari satu info terbaru buat tes. Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. #AI")
assert len(threads) <= 500, len(threads)
open(f"{OUT}/caption-threads.txt", "w").write(threads + "\n")
fb = (f"{hook}\n\nSPILL REPO #64: SKILL OPENCODE. Yang paling kepakai malam ini Exa MCP Server, disukai 5.372 orang. "
      "Dia nyambungin OpenCode ke pencarian web dan pembacaan halaman, jadi jawabannya nggak pakai data lama lagi. "
      "Langkah pertamanya gampang: buka slide pertamanya, sambungkan, lalu minta dia cari satu info terbaru buat tes.\n\n"
      "Empat repo lainnya ada buat memori OpenCode antar sesi, toolkit 31 skill yang dimuat sesuai kebutuhan, pembuat skill dengan 14 tool uji, dan plugin preload skill berbatas token.\n\n"
      "Repo mana yang mau kamu coba duluan? Link tiap repo ada di slide-nya masing-masing. Share ke teman yang lagi butuh skill AI.\n")
open(f"{OUT}/caption-facebook.txt", "w").write(fb)
print("threads chars", len(threads))
print("OK build_edition part1")
