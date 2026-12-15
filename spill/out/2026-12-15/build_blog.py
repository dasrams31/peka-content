import json, shutil
OUT='/home/hatch/workspace/peka-content/spill/out/2026-12-15'
repos=json.load(open(f'{OUT}/repos.json')); copy=json.load(open(f'{OUT}/copy.json'))
short=json.load(open(f'{OUT}/shortlinks.json'))
slug='spill-repo-skill-hermes-edisi-55'
extra=[
 "Cara pakai umumnya: pilih dulu kebutuhanmu, entah strategi, penulisan, video, desain, publishing, atau analitik, lalu pasang skill yang sesuai ke Hermes. Sesudah itu minta rencana konten dari niche akunmu, bukan caption lepas satu satu, supaya tiap postingan nyambung ke strategi yang sama. Karena jalan di 40 lebih agent, skill yang sama bisa kamu bawa kalau suatu saat ganti alat.",
 "Cara pakai umumnya: biarkan agent utamamu mengerjakan tugas, lalu minta review dari AI vendor lain sebelum hasilnya kamu percaya. Fitur handover-nya yang paling terasa di kerja harian, karena limit pemakaian sering habis pas tugas lagi setengah jalan. Dengan handover, pekerjaan dilanjutkan dari konteks terakhir, bukan diulang dari awal.",
 "Cara pakai umumnya: pakai skill ini sebagai kerangka belajar dan riset, misalnya minta agent menjelaskan struktur pasar di chart yang kamu pelajari atau membantu menyusun aturan strategi sebelum diuji. Pengetahuan ICT dan SMC di dalamnya membuat istilah yang dipakai agent konsisten dengan yang kamu pelajari. Tetap ingat ini alat bantu analisis, keputusan dan risikonya tetap di tanganmu.",
 "Cara pakai umumnya: mulai dari satu pekerjaan growth yang paling makan waktu, misalnya memantau istilah baru di niche SaaS kamu atau memetakan backlink kompetitor. Agent mengerjakan pengumpulan dan penyusunannya, kamu tinggal menilai hasilnya. Paket analisis sosialnya bisa dipakai buat membaca komentar dan percakapan seputar produkmu.",
 "Cara pakai umumnya: ambil skill dari registry ini buat workflow developer yang berulang, lalu biarkan memori persistennya menyimpan konteks proyekmu. Fokus hemat token terasa kalau agentmu jalan lama, karena eksekusi yang ramping berarti biaya dan limit lebih awet. Skill yang bisa dipakai ulang juga mengurangi prompt yang ditulis berulang di tiap proyek.",
]
months=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
def fmt_date(iso):
    y,m,d=iso[:10].split('-'); return f"{int(d)} {months[int(m)-1]} {y}"
body=["<p>Edisi ke-55 SPILL Repo Skill giliran Hermes. Lima repo kali ini semuanya segar, belum pernah tayang di edisi SPILL mana pun: 106 skill media sosial, skill agent yang direview AI vendor lain, pengetahuan trading ICT dan SMC, agen pertumbuhan SaaS, sampai registry skill yang hemat token. Yang paling kepakai buat kebanyakan orang adalah social-media-skills, karena konten harian biasanya berhenti di caption asal jadi, padahal strategi sampai analitiknya bisa dikerjakan agent dengan pola yang jelas. Semua data di bawah diverifikasi langsung dari GitHub pada 15 Desember 2026.</p>"]
for i,(r,(desc,cocok),ex) in enumerate(zip(repos,copy,extra),1):
    code=short[r['html_url']].split('/')[-1]
    body.append(f"<h3>{i}. {r['full_name']}</h3><p>Repo: <a href=\"{short[r['html_url']]}\">s.peka.ai.id/{code}</a></p><p>{desc}</p><p>{ex}</p><p>Spek: {r['stargazers_count']:,} star, {r['forks_count']:,} fork, bahasa utama {r['language']}, lisensi {r['license']}, update terakhir {fmt_date(r['pushed_at'])}.</p><p>Cocok buat: {cocok}</p>".replace(',','.'))
body.append("<p>Itu lima repo edisi ini. Besok edisi #56 giliran OpenCode, jam 21:30 seperti biasa. Semua skill yang pernah kami spill bisa kamu cari di tools.peka.ai.id, tinggal saring berdasarkan agent yang kamu pakai. Repo mana yang mau kamu coba duluan?</p>")
blog={
 "slug":slug,
 "title":"Spill Repo Skill Hermes Edisi #55: 106 Skill Medsos, Review AI Vendor Lain, sampai Hemat Token",
 "date":"2026-12-15","datetime":"2026-12-15 21:30",
 "excerpt":"Lima repo skill Hermes: 106 skill media sosial, review dari AI vendor lain, pengetahuan trading ICT dan SMC, agen growth SaaS, sampai registry skill hemat token.",
 "image":f"{slug}.png",
 "images":[f"{slug}.png"]+[f"{slug}-{i}.png" for i in range(2,9)],
 "body_html":"".join(body),
 "tags":["AI Agent","Hermes"],
 "links":{"threads":"https://www.threads.com/@peka.ai.id/post/Dg-RWqPk4i2","facebook":"","instagram":"https://www.instagram.com/reel/Dg-SXp2zoCr/"}
}
assert '—' not in json.dumps(blog) and '–' not in json.dumps(blog)
json.dump(blog, open(f'/home/hatch/workspace/peka-content/blog/{slug}.json','w'), indent=2, ensure_ascii=False)
for i in range(1,9):
    dst=f"/home/hatch/workspace/peka-content/images/{slug}.png" if i==1 else f"/home/hatch/workspace/peka-content/images/{slug}-{i}.png"
    shutil.copy(f"{OUT}/carousel/repo-0{i}.png", dst)
print("blog ok")
