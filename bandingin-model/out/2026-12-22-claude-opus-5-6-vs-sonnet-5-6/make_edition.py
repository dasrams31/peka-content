#!/usr/bin/env python3
import json, random, sqlite3, string, pathlib
OUT = pathlib.Path(__file__).parent
SLUG = "claude-opus-5-6-vs-sonnet-5-6"
BLOG_URL = f"https://blog.peka.ai.id/p/{SLUG}"
SRC_URL = "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"

db = sqlite3.connect("/home/hatch/workspace/peka-shortlink/data/shortlink.db")
def shortlink(target):
    row = db.execute("SELECT code FROM links WHERE target_url=? AND user_id=1 AND is_active=1", (target,)).fetchone()
    if row: return row[0]
    while True:
        code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
        if not db.execute("SELECT 1 FROM links WHERE code=?", (code,)).fetchone():
            break
    db.execute("INSERT INTO links (code,target_url,user_id,ip_hash,is_active,clicks) VALUES (?,?,1,'12ca17b49af2289436f303e0166030a2',1,0)", (code, target))
    db.commit()
    return code

blog_code = shortlink(BLOG_URL)
src_code = shortlink(SRC_URL)
(OUT/"shortlinks.json").write_text(json.dumps({"blog": f"https://s.peka.ai.id/{blog_code}", "anthropic": f"https://s.peka.ai.id/{src_code}"}, indent=1))
print("blog", blog_code, "src", src_code)

prev = json.loads(pathlib.Path("/home/hatch/workspace/peka-content/bandingin-model/out/2026-12-18-deepseek-v4-1-flash-1214-vs-gpt-6-2-sol/spec.json").read_text())
spec = {
 "character": prev["character"],
 "kicker": "CLAUDE OPUS 5.6 VS SONNET 5.6",
 "rate": "+25%",
 "theme": "navy-tech",
 "title": "Bandingin Model: Claude Opus 5.6 vs Claude Sonnet 5.6",
 "sources": [
  "Anthropic, pengumuman resmi Introducing Claude Opus 5.6 and Claude Sonnet 5.6, 21 Des 2026, dibaca 22 Des 2026: FrontierCode 2.0 Main Opus 57,6% vs Sonnet 52,1% (xhigh effort), Terminal-Bench 4.1 73,0% vs 67,9%, Terminal-Bench-Science 0.1 79,3% vs 74,9%, AA Intelligence Index v5.1 65 vs 59, AutomationBench 1.5 63,0% vs 50,0% (Gemini 4 Neon 71,0%), HealthBench Professional 76,7% vs 76,1%, BenchCAD 2.1 91,4% vs 82,0%",
  "Anthropic, halaman yang sama: Sonnet 5.6 default baru di Free plan claude.ai, Opus 5.6 dan Sonnet 5.6 tersedia di semua plan berbayar, harga API Opus $4/$20 dan Sonnet $2/$10 per 1 jt token input/output (sama dengan generasi 5.5), kuota plan berbayar yang memenuhi syarat sampai 2x dari 21 Des 2026 sampai 3 Jan 2027 pukul 16.00 PT, Sonnet 5.6 sekitar 10% lebih mahal di setting default Claude Code karena menarik lebih banyak tools ke konteks",
  "Catatan jujur: tabel benchmark adalah tabel Anthropic sendiri, skor pada effort tertinggi tiap model kecuali disebut lain. AA Intelligence Index adalah indeks Artificial Analysis yang dikutip di tabel Anthropic."
 ],
 "scenes": [
  {"kind":"hook","badge":"RILIS 21 DESEMBER 2026","headline":["OPUS 5.6 VS","SONNET 5.6"],"sub":"Yang satu gratis. Skornya beda berapa?","pose":"wave","mascot":{"side":"right","bottom":470,"width":260},
   "narration":"Sonnet 5.6 sekarang gratis di akun Free Claude. Opus 5.6 butuh plan berbayar. Skornya beda berapa? Ini tabelnya."},
  {"kind":"beat","stat":"57,6%","stat_label":"FrontierCode 2.0, ngoding agent","bars":[
    {"label":"Claude Opus 5.6","value":57.6,"accent":True,"tag":"MENANG","display":"57,6%"},
    {"label":"Claude Sonnet 5.6","value":52.1,"display":"52,1%"}],
   "pose":"present","mascot":{"side":"left","bottom":470,"width":170,"flip":True},
   "narration":"Di FrontierCode, tes ngoding agent, Opus cetak 57,6 persen. Sonnet 52,1. Dua-duanya di atas Astra yang 44,1."},
  {"kind":"beat","stat":"73,0%","stat_label":"Terminal-Bench 4.1, tugas terminal","lines":["Sonnet 5.6 <b>67,9%</b>","Tes sains terminal: Opus <b>79,3%</b>, Sonnet <b>74,9%</b>"],
   "pose":"base","mascot":{"side":"left","bottom":480,"width":160,"flip":True},
   "narration":"Di Terminal-Bench, Opus 73,0, Sonnet 67,9. Di tes sains terminal, Opus 79,3, Sonnet 74,9, nempel Astra di 78,9."},
  {"kind":"beat","stat":"71,0%","stat_label":"AutomationBench, Neon menang keduanya","bars":[
    {"label":"Gemini 4 Neon","value":71.0,"accent":True,"tag":"MENANG","display":"71,0%"},
    {"label":"Claude Opus 5.6","value":63.0,"display":"63,0%"},
    {"label":"Claude Sonnet 5.6","value":50.0,"display":"50,0%"}],
   "pose":"present","mascot":{"side":"left","bottom":470,"width":170,"flip":True},
   "narration":"Tapi jangan kira Opus menang semua. Di AutomationBench, Gemini Neon 71,0, Opus cuma 63,0, Sonnet 50,0. Di tes kesehatan, dua-duanya nempel, 76,7 lawan 76,1."},
  {"kind":"beat","stat":"$4 / $20","stat_label":"Harga Opus per 1 jt token","lines":["Sonnet <b>$2 / $10</b>, gratis di Free","Pilih <b>Sonnet</b> harian, <b>Opus</b> ngoding berat"],
   "pose":"base","mascot":{"side":"left","bottom":470,"width":170,"flip":True},
   "narration":"Harga API Opus 4 dan 20 dolar per 1 juta token. Sonnet setengahnya, 2 dan 10, dan gratis di Free. Pilih Sonnet buat kerja harian. Pilih Opus buat ngoding berat dan kerja panjang."},
  {"kind":"close","headline":["Kamu tim","Opus atau","tim Sonnet?"],"follow":"Follow <b>@peka.ai.id</b> kalau kontennya kepakai.","shortlink":f"s.peka.ai.id/{blog_code}","pose":"wave","mascot":{"side":"right","bottom":620,"width":180},
   "narration":"Kamu tim Opus atau tim Sonnet? Follow Peka AI kalau kontennya kepakai."}
 ]
}
(OUT/"spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
words = sum(len(s["narration"].split()) for s in spec["scenes"])
print("narration words", words)

threads = """Sonnet 5.6 gratis di akun Free, Opus 5.6 butuh plan berbayar. Skor ngodingnya 52,1 lawan 57,6 di FrontierCode.
Verdict: pilih Sonnet buat kerja harian, pilih Opus buat ngoding berat. Token Opus dua kali lipat harganya.
Linknya ada di slide terakhir.
Kamu tim Opus atau tim Sonnet?
#AI
"""
ig = """Sonnet 5.6 gratis di akun Free, Opus 5.6 butuh plan berbayar. Itu taruhan pertamanya.
FrontierCode: Opus 57,6%, Sonnet 52,1%. Terminal-Bench: 73,0% lawan 67,9%. Tes sains: 79,3% lawan 74,9%.
Jujurnya, di AutomationBench dua-duanya kalah dari Gemini Neon 71,0%. Opus 63,0%, Sonnet 50,0%.
Harga API: Opus $4/$20, Sonnet $2/$10 per 1 jt token.
Verdict: pilih Sonnet kalau kerja harian dan kuota mau hemat. Pilih Opus kalau ngoding berat dan kerja panjang.
Save dulu, tabelnya kepakai pas milih model.
Linknya ada di akhir video.
Kamu tim Opus atau tim Sonnet?
#AI #Claude #Anthropic #BenchmarkAI #CodingAI #AgenAI
"""
fb = ig.replace("#AI #Claude #Anthropic #BenchmarkAI #CodingAI #AgenAI\n", "Share ke teman yang lagi butuh bandingin model AI.\n")
tiktok = """Sonnet 5.6 gratis di akun Free, Opus 5.6 butuh plan berbayar, skor ngodingnya 52,1 lawan 57,6. Save dulu biar nggak hilang. Kamu tim Opus atau tim Sonnet? #fyp #AI #Claude #BenchmarkAI
"""
(OUT/"caption-threads.txt").write_text(threads)
(OUT/"caption-ig.txt").write_text(ig)
(OUT/"caption-fb.txt").write_text(fb)
(OUT/"caption-tiktok.txt").write_text(tiktok)
print("threads chars", len(threads), "fb chars", len(fb))
assert "—" not in threads+ig+fb+tiktok and "–" not in threads+ig+fb+tiktok
assert "http" not in threads+ig+fb+tiktok

body = f"""<p>Anthropic rilis Claude Opus 5.6 dan Claude Sonnet 5.6 tanggal 21 Desember 2026, dan pertanyaan paling praktisnya bukan siapa yang paling pintar. Pertanyaannya: kamu perlu bayar atau tidak. Sonnet 5.6 sekarang jadi model default di Free plan claude.ai, jadi akun gratis pun langsung dapat model ini. Opus 5.6 hanya ada di plan berbayar. Di API, harga token Opus dua kali lipat Sonnet. Jadi selisih skor di tabel ini langsung nyambung ke dompet dan kuota kamu, bukan cuma angka lomba.</p>
<h2>Tabel perbandingan lengkap</h2>
<p>Semua angka di tabel ini dari pengumuman resmi Anthropic, yang bisa kamu buka di <a href="https://s.peka.ai.id/{src_code}">s.peka.ai.id/{src_code}</a>. Catatan penting: ini tabel Anthropic sendiri, dan skornya diambil pada effort tertinggi tiap model kecuali disebut lain. AA Intelligence Index adalah indeks dari Artificial Analysis yang dikutip Anthropic di tabel yang sama. Angka FrontierCode dan Terminal-Bench di sini adalah angka harness Anthropic, jadi jangan dicampur mentah-mentah dengan angka leaderboard pihak ketiga yang setting-nya beda.</p>
<table><thead><tr><th>Benchmark</th><th>Claude Opus 5.6</th><th>Claude Sonnet 5.6</th></tr></thead><tbody>
<tr><td>FrontierCode 2.0 Main, ngoding agent (xhigh effort)</td><td>57,6%</td><td>52,1%</td></tr>
<tr><td>Terminal-Bench 4.1, tugas terminal</td><td>73,0%</td><td>67,9%</td></tr>
<tr><td>Terminal-Bench-Science 0.1, riset sains agent</td><td>79,3%</td><td>74,9%</td></tr>
<tr><td>AA Intelligence Index v5.1, kecerdasan umum</td><td>65</td><td>59</td></tr>
<tr><td>AutomationBench 1.5, alur kerja bisnis</td><td>63,0%</td><td>50,0%</td></tr>
<tr><td>HealthBench Professional, kesehatan</td><td>76,7%</td><td>76,1%</td></tr>
<tr><td>BenchCAD 2.1, penalaran visual dengan tools</td><td>91,4%</td><td>82,0%</td></tr>
<tr><td>Harga API input / output per 1 jt token</td><td>$4 / $20</td><td>$2 / $10</td></tr>
<tr><td>Akses di aplikasi Claude</td><td>Plan berbayar</td><td>Default Free plan, juga di plan berbayar</td></tr>
</tbody></table>
<h2>Di mana Opus menang, dan seberapa jauh</h2>
<p>Di ngoding, jaraknya nyata tapi bukan jurang. FrontierCode 2.0 Main: Opus 57,6%, Sonnet 52,1%, selisih 5,5 poin. Buat pembanding, di tabel yang sama GPT-6.3 Astra ada di 44,1% dan Gemini 4 Neon 46,2%, jadi Sonnet yang gratis di Free pun masih di atas dua model flagship pesaing di tes ini. Terminal-Bench 4.1: Opus 73,0%, Sonnet 67,9%, Astra 67,3%. Artinya di tugas terminal, Sonnet praktis setara Astra, dan Opus yang lompat ke depan. Di Terminal-Bench-Science, Opus 79,3% dan Sonnet 74,9%, dengan Astra 78,9% di tengah-tengahnya. AA Intelligence Index v5.1 menaruh Opus di 65 dan Sonnet di 59, sejajar Gemini 4 Neon di 59 dan di bawah Astra yang 61 untuk Sonnet.</p>
<p>Jarak paling lebar justru bukan di ngoding. BenchCAD 2.1, tes penalaran visual dengan tools, Opus 91,4% lawan Sonnet 82,0%. Itu nyambung dengan klaim Anthropic soal peningkatan vision dan kesadaran ruang di Opus 5.6, termasuk baca grafik padat, kerja front-end, dan bikin model 3D. Kalau kerjaan kamu banyak screenshot, diagram, atau tampilan, di situlah uang plan berbayarnya paling terasa.</p>
<h2>Di mana dua-duanya kalah atau nempel</h2>
<p>AutomationBench 1.5 adalah baris yang tidak enak buat Anthropic, dan justru karena itu perlu disebut. Gemini 4 Neon cetak 71,0%, Opus 63,0%, Sonnet 50,0%, bahkan Gemini Helium 52,0% masih di atas Sonnet. Jadi buat alur kerja bisnis yang diukur tes ini, bayar Opus pun belum tentu jawaban paling benar. Di HealthBench Professional hasilnya nempel: Opus 76,7%, Sonnet 76,1%, selisih 0,6 poin yang tidak layak jadi alasan upgrade sendirian.</p>
<p>Biaya nyatanya juga tidak sesederhana harga token. Anthropic bilang Sonnet 5.6 menarik lebih banyak tools ke konteks supaya kerja ngodingnya lebih teliti, dan akibatnya di setting default Claude Code biayanya sekitar 10% lebih mahal dari sebelumnya. Jalan keluarnya disebut juga: turunkan effort ke Low buat pemakaian yang sensitif biaya, hasilnya masih lebih kuat dari Sonnet 5.5. Di sisi lain, Opus 5.6 di effort default disebut mengalahkan Opus 5.5 dengan biaya per tugas yang mirip atau lebih rendah. Harga per token keduanya tidak naik dari generasi 5.5.</p>
<h2>Kuota liburan dan akses</h2>
<p>Dari 21 Desember 2026 sampai 3 Januari 2027 pukul 16.00 waktu Pasifik, plan berbayar yang memenuhi syarat, yaitu Pro, Max, Ultra, Team, dan Enterprise per kursi, dapat kuota pemakaian sampai dua kali lipat. Jadi kalau kamu memang mau nyoba Opus buat kerja berat, jendela liburan ini waktu paling murah buat ngerasain bedanya, karena kuotanya lagi longgar. Akun gratis tidak ikut promo kuota ini, tapi tetap dapat Sonnet 5.6 sebagai default.</p>
<h2>Verdict jujur</h2>
<p>Pilih Sonnet 5.6 kalau kerjaanmu harian dan berulang: nulis, ringkas dokumen, spreadsheet, ngoding ringan sampai menengah, dan kamu mau kuota awet atau bahkan gratis. Skor ngodingnya sudah di atas flagship pesaing di tabel Anthropic, dan harga tokennya setengah Opus. Pilih Opus 5.6 kalau kerjaanmu ngoding berat, tugas terminal panjang, riset sains, atau banyak urusan visual dan 3D, dan kamu memang sudah bayar plan berbayar. Di situ selisih 5 poin ngoding dan 9 poin visual itu yang kamu beli. Yang tidak masuk akal adalah bayar Opus cuma buat tugas yang Sonnet kerjakan sama baiknya, apalagi di baris yang dua-duanya kalah dari Neon.</p>
<h2>FAQ</h2>
<p><strong>Sonnet 5.6 beneran gratis?</strong> Iya, Anthropic menjadikannya model default di Free plan claude.ai. Di API tetap berbayar, $2 per 1 jt token input dan $10 per 1 jt token output.</p>
<p><strong>Opus 5.6 harganya naik?</strong> Tidak. Harga API-nya $4/$20 per 1 jt token, sama dengan Opus 5.5. Sonnet juga sama dengan generasi sebelumnya, $2/$10.</p>
<p><strong>Kenapa Sonnet bisa terasa lebih boros di Claude Code?</strong> Karena di setting default dia menarik lebih banyak tools ke konteks buat kerja lebih teliti, biayanya sekitar 10% lebih tinggi. Turunkan effort ke Low kalau mau hemat.</p>
<p><strong>Sampai kapan kuota dua kali lipat?</strong> Sampai 3 Januari 2027 pukul 16.00 waktu Pasifik, buat plan berbayar yang memenuhi syarat. Akun gratis tidak termasuk.</p>
"""
blog = {
 "body_html": body,
 "date": "2026-12-22",
 "datetime": "2026-12-22 10:30",
 "excerpt": "Sonnet 5.6 gratis di Free plan, Opus 5.6 butuh plan berbayar dan token dua kali lipat. Skor ngodingnya 52,1 lawan 57,6, dan di AutomationBench dua-duanya kalah dari Gemini Neon.",
 "image": f"{SLUG}.png",
 "images": [f"{SLUG}.png"],
 "links": {"source": f"https://s.peka.ai.id/{src_code}"},
 "slug": SLUG,
 "tags": ["AI", "Claude", "Anthropic", "Benchmark"],
 "title": "Claude Opus 5.6 vs Sonnet 5.6: Yang Gratis Skornya 52,1, Yang Berbayar 57,6"
}
pathlib.Path(f"/home/hatch/workspace/peka-content/blog/{SLUG}.json").write_text(json.dumps(blog, ensure_ascii=False, indent=1))
print("blog words", len(body.split()))
print("done")
