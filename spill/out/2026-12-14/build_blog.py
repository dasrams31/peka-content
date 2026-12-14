import json, shutil, sys
OUT='/home/hatch/workspace/peka-content/spill/out/2026-12-14'
repos=json.load(open(f'{OUT}/repos.json')); copy=json.load(open(f'{OUT}/copy.json'))
short=json.load(open(f'{OUT}/shortlinks.json'))
ig_url=sys.argv[1] if len(sys.argv)>1 else ""
slug='spill-repo-skill-claude-edisi-54'
extra=[
 "Cara pakai umumnya sederhana: pasang skill ini di Claude Code, hubungkan data iklanmu, lalu minta audit untuk satu campaign dulu sebelum melebar ke semua platform. Laporan JSON berversi membuat audit minggu ini gampang dibandingkan dengan audit minggu lalu, jadi perubahan performa kelihatan angkanya, bukan cuma terasa. Karena perubahan akun digerbangi kemampuan, kamu tetap pegang kendali atas tindakan yang benar benar mengubah campaign.",
 "Cara pakai umumnya: tunjukkan sumbernya, entah folder kode, file Terraform, skema SQL, atau spesifikasi OpenAPI, lalu minta diagramnya dibuat. Sesudah itu diagram bisa disinkronkan bertahap setiap kode berubah, dan diff drift menunjukkan bagian mana yang sudah melenceng. Tes arsitektur di CI menjaga diagram tetap jujur, sementara ekspor HTML, PPTX, dan Mermaid membuat hasilnya gampang dibagikan ke tim.",
 "Cara pakai umumnya: mulai dari satu video, minta naskah dengan hook yang dinilai, lalu periksa pasangan judul dan thumbnail sebelum rekaman. Sesudah tayang, pembaca retensi menunjukkan titik penonton pergi, dan pemotong Shorts mengambil momen terbaik buat format pendek. Sebelas skill ini dirancang sebagai satu alur, jadi tiap tahap memberi masukan ke tahap berikutnya.",
 "Cara pakai umumnya: arahkan skill ini ke layar atau komponen yang mau diperiksa, lalu baca temuan pelanggarannya satu satu. Karena patokannya Apple Human Interface Guidelines, sarannya spesifik soal jarak, tipografi, dan pola interaksi, bukan selera. Satu skill yang sama jalan di Flutter, Tauri, Electron, dan React Native, jadi standar desainmu konsisten lintas stack.",
 "Cara pakai umumnya: pilih tahap pipeline yang lagi kamu kerjakan, dari blockout, modeling, sampai ekspor ke engine, lalu biarkan skill spesialis tahap itu memandu agent. Sembilan puluh empat skill berarti tiap tahap punya panduan sendiri, bukan satu prompt umum yang dipaksa untuk semua. Hasilnya alur produksi yang lebih rapi dan gampang diulang untuk aset berikutnya.",
]
months=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
def fmt_date(iso):
    y,m,d=iso[:10].split('-'); return f"{int(d)} {months[int(m)-1]} {y}"
body=["<p>Edisi ke-54 SPILL Repo Skill giliran Claude. Lima repo kali ini semuanya segar, belum pernah tayang di edisi SPILL mana pun: audit iklan 12 platform, diagram arsitektur dari kode, 11 skill buat channel YouTube, reviewer desain berpatokan Apple, sampai 94 skill Blender. Yang paling kepakai buat kebanyakan orang adalah claude-ads, karena iklan yang jalan di banyak platform biasanya diaudit manual dan makan waktu, padahal temuannya bisa dibuat deterministik lengkap dengan bukti. Semua data di bawah diverifikasi langsung dari GitHub pada 14 Desember 2026.</p>"]
for i,(r,(desc,cocok),ex) in enumerate(zip(repos,copy,extra),1):
    code=short[r['html_url']].split('/')[-1]
    body.append(f"<h3>{i}. {r['full_name']}</h3><p>Repo: <a href=\"{short[r['html_url']]}\">s.peka.ai.id/{code}</a></p><p>{desc}</p><p>{ex}</p><p>Spek: {r['stargazers_count']:,} star, {r['forks_count']:,} fork, bahasa utama {r['language']}, lisensi {r['license']}, update terakhir {fmt_date(r['pushed_at'])}.</p><p>Cocok buat: {cocok}</p>".replace(',','.'))
body.append("<p>Itu lima repo edisi ini. Besok edisi #55 giliran Hermes, jam 21:30 seperti biasa. Semua skill yang pernah kami spill bisa kamu cari di tools.peka.ai.id, tinggal saring berdasarkan agent yang kamu pakai. Repo mana yang mau kamu coba duluan?</p>")
blog={
 "slug":slug,
 "title":"Spill Repo Skill Claude Edisi #54: Audit Iklan 12 Platform, Diagram dari Kode, sampai 94 Skill Blender",
 "date":"2026-12-14","datetime":"2026-12-14 21:30",
 "excerpt":"Lima repo skill Claude: claude-ads audit 12 platform iklan, drawio-skill ubah kode jadi diagram, 11 skill YouTube, reviewer desain Apple, sampai 94 skill Blender.",
 "image":f"{slug}.png",
 "images":[f"{slug}.png"]+[f"{slug}-{i}.png" for i in range(2,9)],
 "body_html":"".join(body),
 "tags":["AI Agent","Claude"],
 "links":{"threads":"https://www.threads.com/@peka.ai.id/post/Dg7rNJjDG2V","facebook":"","instagram":ig_url}
}
assert '—' not in json.dumps(blog) and '–' not in json.dumps(blog)
json.dump(blog, open(f'/home/hatch/workspace/peka-content/blog/{slug}.json','w'), indent=2, ensure_ascii=False)
for i in range(1,9):
    dst=f"/home/hatch/workspace/peka-content/images/{slug}.png" if i==1 else f"/home/hatch/workspace/peka-content/images/{slug}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png", dst)
print("blog ok, ig=",ig_url)
