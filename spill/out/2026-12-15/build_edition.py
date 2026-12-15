import json, sqlite3, secrets, string
OUT='/home/hatch/workspace/peka-content/spill/out/2026-12-15'
repos=json.load(open(f'{OUT}/repos.json'))
copy=[
 ("Seratus enam skill media sosial buat agent AI, dari strategi, penulisan, video, desain, pertumbuhan platform, publishing, sampai analitik. Jadi Hermes kamu tidak cuma disuruh bikin caption asal jadi, dia punya pola kerja per kebutuhan konten. Cocok buat yang ngurus akun tiap hari dan capek mulai dari nol terus. Jalan di Hermes dan 40 lebih agent lain, jadi skillnya tidak terkunci di satu alat. Gratis dan open source di bawah lisensi MIT.",
  "Buat kreator dan admin medsos yang kontennya jalan tiap hari dan mau agentnya paham strategi, bukan cuma nulis caption."),
 ("Skill agent buat Claude Code, Codex, Antigravity, Grok, OpenCode, dan Hermes, dengan fokus yang jarang dibahas: hasil kerja direview AI vendor lain. Ada juga handover sebelum limit pemakaian menghentikan pekerjaan, jadi konteks tidak hilang di tengah jalan. Dorongannya jelas, kode lebih sedikit dan kata selesai harus dibuktikan run beneran. Buat yang sering kena limit pas lagi seru ngoding, ini penyelamat ritme kerja. Gratis dan open source di bawah lisensi Apache-2.0.",
  "Buat developer yang sering mentok limit di tengah tugas dan mau hasil agentnya dicek pihak kedua sebelum dipercaya."),
 ("Skill pengetahuan trading ICT dan SMC buat agent coding, termasuk Hermes. Agentmu jadi punya kerangka baca struktur pasar ala smart money, bukan asal narik garis di chart. Berguna buat bantu riset, bikin alat bantu analisis, atau ngecek logika strategi sebelum diuji. Ini alat bantu belajar dan riset, bukan janji cuan, jadi tetap pakai kepala sendiri. Gratis dan open source di bawah lisensi Apache-2.0.",
  "Buat trader dan pembelajar ICT atau SMC yang mau agentnya paham istilah dan kerangka analisisnya sebelum bantu riset."),
 ("Serahkan pekerjaan pertumbuhan SaaS yang membosankan ke agent: radar istilah baru, penemuan keyword ke situs, backlink kompetitor, sampai submit ke direktori. Ada juga paket analisis sosial dengan skill komentar Douyin. Jalan di Hermes, Claude Code, Codex, dan beberapa agent lain. Hasilnya, pekerjaan growth yang biasanya makan jam bisa jalan sambil kamu fokus ke produk. Gratis dan open source di bawah lisensi MIT.",
  "Buat founder SaaS kecil yang tim growth-nya cuma dirinya sendiri dan butuh tangan tambahan buat riset dan distribusi."),
 ("Registry skill terkurasi buat Mercury Agent dan Hermes Agent, dirancang buat workflow developer beneran. Fokusnya dua hal yang sering bikin agent mahal: memori persisten dan eksekusi hemat token. Skillnya bisa dipakai ulang, jadi kamu tidak menulis ulang pola yang sama di tiap proyek. Buat yang agentnya jalan lama dan sering lupa konteks, ini bahan yang layak dicoba. Gratis dan open source di bawah lisensi MIT.",
  "Buat developer yang agent Hermes-nya jalan jangka panjang dan boros token atau sering kehilangan konteks."),
]
def stars_disp(n):
    return f"{round(n/1000)}RB" if n>=1000 else str(n)
db=sqlite3.connect('/home/hatch/workspace/peka-shortlink/data/shortlink.db')
short={}; alpha=string.ascii_letters+string.digits
for r in repos:
    ex=db.execute("select code from links where user_id=1 and target_url=?", (r['html_url'],)).fetchone()
    if ex: code=ex[0]
    else:
        while True:
            code=''.join(secrets.choice(alpha) for _ in range(6))
            if not db.execute("select 1 from links where code=?", (code,)).fetchone(): break
        db.execute("insert into links(user_id,ip_hash,code,target_url,is_active,clicks) values(1,'12ca17b49af2289436f303e0166030a2',?,?,1,0)", (code, r['html_url']))
    short[r['html_url']]=f"https://s.peka.ai.id/{code}"
db.commit(); db.close()
json.dump(short, open(f'{OUT}/shortlinks.json','w'), indent=1); print(short)
tp='/home/hatch/workspace/peka-tools/tools.json'
tools=json.load(open(tp)); names={t['name'].lower() for t in tools['tools']}
slug='spill-repo-skill-hermes-edisi-55'
for r,(desc,cocok) in zip(repos,copy):
    if r['full_name'].lower() in names: continue
    owner,repo=r['full_name'].split('/',1)
    tools['tools'].append({"name":r['full_name'],"owner":owner,"repo":repo,"url":r['html_url'],
      "stars":r['stargazers_count'],"stars_display":stars_disp(r['stargazers_count']),
      "forks":r['forks_count'],"language":r['language'],"license":r['license'],
      "desc":desc,"cocok":cocok,"category":"HERMES","agent":"HERMES","date":"2026-12-15",
      "tags":["HERMES","Skill",r['language']],"origin":"KURASI","edition":55,
      "edition_label":"Edisi #55","blog":slug})
json.dump(tools, open(tp,'w'), indent=2, ensure_ascii=False)
spec={"agent":"HERMES","next":"OPENCODE","episode":55,
 "repos":[{"name":r['full_name'],"stars":stars_disp(r['stargazers_count']),"desc":d,"cocok":c,"shortlink":short[r['html_url']]} for r,(d,c) in zip(repos,copy)],
 "out_dir":f"{OUT}/carousel"}
json.dump(spec, open(f'{OUT}/spec.json','w'), indent=2, ensure_ascii=False)
json.dump(copy, open(f'{OUT}/copy.json','w'), indent=2, ensure_ascii=False)
print("OK", [s['stars'] for s in spec['repos']])
