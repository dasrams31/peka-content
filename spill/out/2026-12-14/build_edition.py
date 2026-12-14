import json, sqlite3, secrets, string, os
OUT='/home/hatch/workspace/peka-content/spill/out/2026-12-14'
repos=json.load(open(f'{OUT}/repos.json'))
copy=[
 ("Skill operasi iklan berbayar buat Claude Code yang jalan di 12 platform sekaligus, dari Google, Meta, TikTok, sampai Amazon dan X. Auditnya berangkat dari sumber data akunmu sendiri, bukan tebakan, dan tiap temuan deterministik lengkap dengan bukti cakupannya. Hasilnya keluar sebagai laporan JSON berversi yang gampang dibandingkan dari waktu ke waktu. Perubahan akun digerbangi kemampuan, jadi agent tidak asal mengubah campaign. Gratis dan open source di bawah lisensi MIT.",
  "Buat advertiser dan pemilik bisnis yang iklannya jalan di banyak platform dan capek audit manual satu satu."),
 ("Skill agent yang mengubah bahasa biasa, kode, Terraform, Kubernetes, SQL, OpenAPI, sampai GraphQL jadi diagram arsitektur draw.io yang bisa diedit. Diagramnya bukan gambar mati: ada sinkronisasi bertahap, proyeksi banyak tampilan, dan diff buat melihat drift dari kode aslinya. Ada juga tes arsitektur di CI, jadi diagram yang melenceng ketahuan sebelum merge. Hasilnya bisa diekspor ke HTML interaktif, PPTX, dan Mermaid. Gratis dan open source di bawah lisensi MIT.",
  "Buat developer dan arsitek software yang diagram sistemnya selalu ketinggalan dari kode yang sebenarnya jalan."),
 ("Sebelas skill Claude buat menjalankan channel YouTube dari hulu ke hilir. Naskahnya berangkat dari 21 formula hook yang dinilai skornya, lalu judul dan thumbnail diperiksa sebagai satu pasangan, bukan terpisah. Ada daftar keputusan edit dari transkripmu, pembaca retensi yang menunjukkan titik penonton benar benar pergi, pemotong Shorts, dan mesin viralitas. Jadi keputusan kontenmu berangkat dari data channel sendiri, bukan feeling. Gratis dan open source di bawah lisensi MIT.",
  "Buat kreator YouTube yang mau naskah, judul, thumbnail, dan Shorts-nya dikerjakan agent dengan pola yang terukur."),
 ("Reviewer desain UI dan UX lintas platform yang berpatokan ke Apple Human Interface Guidelines. Dia memeriksa tampilan aplikasimu lalu menunjukkan bagian yang melanggar pedoman Apple, bukan sekadar bilang kurang bagus. Jalan buat Flutter, Tauri, Electron, dan React Native, jadi satu skill bisa menemani banyak stack. Kompatibel dengan Claude Code, Cursor, dan Codex. Gratis dan open source di bawah lisensi MIT.",
  "Buat developer Flutter, Tauri, Electron, atau React Native yang aplikasinya mau terasa native dan rapi di mata pengguna Apple."),
 ("Sembilan puluh empat skill spesialis Blender buat Claude Code, Cursor, Kiro, dan Codex. Pipeline produksinya bertenaga MCP, dari blockout kasar sampai ekspor ke engine game. Jadi agent tidak asal klik menu Blender, dia mengikuti alur produksi yang sudah disiapkan per tahap. Cocok buat yang mau otomasi modeling dan persiapan aset tanpa kehilangan kendali hasil akhir. Gratis dan open source di bawah lisensi MIT.",
  "Buat kreator 3D dan developer game yang pakai Blender dan mau agentnya paham pipeline produksi, bukan asal coba."),
]
def stars_disp(n):
    return f"{round(n/1000)}RB" if n>=1000 else str(n)
# shortlinks admin DB
db=sqlite3.connect('/home/hatch/workspace/peka-shortlink/data/shortlink.db')
short={}
alpha=string.ascii_letters+string.digits
for r in repos:
    existing=db.execute("select code from links where user_id=1 and target_url=?", (r['html_url'],)).fetchone()
    if existing:
        code=existing[0]
    else:
        while True:
            code=''.join(secrets.choice(alpha) for _ in range(6))
            if not db.execute("select 1 from links where code=?", (code,)).fetchone():
                break
        db.execute("insert into links(user_id,ip_hash,code,target_url,is_active,clicks) values(1,'12ca17b49af2289436f303e0166030a2',?,?,1,0)", (code, r['html_url']))
    short[r['html_url']]=f"https://s.peka.ai.id/{code}"
db.commit(); db.close()
json.dump(short, open(f'{OUT}/shortlinks.json','w'), indent=1)
print(short)
# tools.json
tp='/home/hatch/workspace/peka-tools/tools.json'
tools=json.load(open(tp))
names={t['name'].lower() for t in tools['tools']}
slug='spill-repo-skill-claude-edisi-54'
for r,(desc,cocok) in zip(repos,copy):
    if r['full_name'].lower() in names: continue
    owner,repo=r['full_name'].split('/',1)
    tools['tools'].append({
      "name":r['full_name'],"owner":owner,"repo":repo,"url":r['html_url'],
      "stars":r['stargazers_count'],"stars_display":stars_disp(r['stargazers_count']),
      "forks":r['forks_count'],"language":r['language'],"license":r['license'],
      "desc":desc,"cocok":cocok,"category":"CLAUDE","agent":"CLAUDE","date":"2026-12-14",
      "tags":["CLAUDE","Skill",r['language']],"origin":"KURASI","edition":54,
      "edition_label":"Edisi #54","blog":slug})
json.dump(tools, open(tp,'w'), indent=2, ensure_ascii=False)
# spec
spec={"agent":"CLAUDE","next":"HERMES","episode":54,
 "repos":[{"name":r['full_name'],"stars":stars_disp(r['stargazers_count']),"desc":d,"cocok":c,"shortlink":short[r['html_url']]} for r,(d,c) in zip(repos,copy)],
 "out_dir":f"{OUT}/carousel"}
json.dump(spec, open(f'{OUT}/spec.json','w'), indent=2, ensure_ascii=False)
json.dump(copy, open(f'{OUT}/copy.json','w'), indent=2, ensure_ascii=False)
print("OK", [s['stars'] for s in spec['repos']])
