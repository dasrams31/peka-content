# Peka Trending Watch

Refreshed twice a week (Mon + Thu 08:15 WIB) by the peka-trend-watch cron.
Every content run reads this file (via the engagement playbook) and may
test ONE experiment from the list below. The Sunday engagement review
judges the experiments from real metrics.

## Current evergreen formats (baseline, until trend data replaces them)

- Save-worthy carousels: cheat sheets, prompt packs, repo lists. Saves
  and shares are the strongest ranking signals we can earn.
- Numbered daily series (SPILL Repo, Prompt Harian) build appointment
  viewing and follow intent: always state the next edition time.
- Questions that are trivial to answer outperform open-ended ones.
- Threads rewards reply chains: our own first reply carries the value
  (links, the full prompt), the main post carries the hook.

## Experiments this week (refresh 2026-12-14, eksperimen 10 Des dipertahankan)

Three experiments, one variable each, scheduled 14-16 Des and judged by the Sunday review 20 Des 20:00. They were set in the 10 Des refresh and have NOT aired yet at this refresh, so this refresh keeps them and only freshens the control numbers from the 13 Des weekly review (SPILL median Threads 7 likes / 392 views, IG 32; Prompt median Threads 35 views; FB no posts all week, gate since 17 Nov). Do not replace them mid-week. All three are CAPTION level on purpose: slot experiments that needed a NEW slide layout or one specific news topic kept going VOID. The run that airs an experiment MUST write its exp marker into its posted.log line the same day, with the exact theme that aired, and MUST pass the grep gate on line 1 of caption-threads.txt BEFORE posting. If the aired theme or line 1 differs from the design, the experiment is VOID, not a result, and the variable is not re-proposed. No experiment may break a locked rule: brand design, exactly 1 closing hashtag #AI, no em-dash or en-dash, honest numbers only, fixed slots, no sales posts on IG, no link in any post text, no install commands in captions.

1. SPILL "X vs Y" opener v1, WITH gate (slot 14 Des 21:30, marker "exp: spill-x-vs-y-opener"). VARIABLE: baris pertama caption adalah tanding dua repo/tool buat satu stack ("X vs Y buat [stack], mana yang menang?"), pain konkret + angka spesifik dari sumber resmi tetap di caption. Caption lain tetap pola #11 (repo paling kepakai + langkah pertama konkret + pertanyaan pilihan paksa "Repo mana yang mau kamu coba duluan?"). GATE (wajib): grep baris 1 caption-threads.txt SEBELUM posting, pastikan mengandung " vs " dan menyebut stack/platform; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: "mulai dari mana" VOID dua kali; X vs Y bekerja searah pola #11 dan menaruh pilihan paksa di baris 1. Bukti format: reel benchmark Hydrogen IG 23 likes / 1.817 views; tren repo minggu ini juga berbentuk tanding (Orca +19.943 star 6-13 Des vs T3 Code +8.157, dua-duanya belum ada di posted.log per 14 Des, kandidat tanding yang segar bila lolos cek repo segar + tools.json). HYPOTHESIS: Threads likes >= 7 dan views >= 392 (median SPILL review 13 Des). CONTROL: median itu; edisi terakhir #53 snapshot Threads 3 likes / 80 views, IG 0 snapshot, jadi pilar lagi dingin di Threads. Guardrail: kedua repo/tool nyata, segar (cek posted.log), terverifikasi hari pakai; jangan karang skor perbandingan, angka star dari sumber resmi hari pakai.

2. Tanya Jawab "jawaban dulu" v1, WITH gate (slot 15 Des 17:00, marker "exp: tanya-jawab-jawaban-dulu"). VARIABLE: baris pertama caption adalah jawaban singkat 1 kalimat (maks sekitar 60 karakter); pertanyaan asli penanya pindah ke baris 2 dalam tanda kutip. GATE (wajib): grep caption-threads.txt SEBELUM posting, pastikan baris 1 adalah jawaban, BUKAN parafrase pertanyaan dan TIDAK diawali "Kemarin ada yang nanya"; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: kutipan-asli VOID tiga kali karena generator menulis pembuka parafrase; jawaban-dulu bekerja searah generator. HYPOTHESIS: minimal 1 balasan penonton dan Threads views >= 134. CONTROL: Tanya Jawab #02 134 views, #03 30 views, #04 63 views (angka segar review 13 Des), 0 balasan penonton yang terverifikasi di ketiganya. Guardrail: hanya pertanyaan nyata penonton (aturan seri); bila tidak ada pertanyaan nyata, slot dilewati dan eksperimen TIDAK JALAN, jangan karang pertanyaan. Jawaban baris 1 harus jawaban beneran edisi itu; kutipan baris 2 kata-kata asli penanya.

3. Coba Dulu "biaya + waktu di baris 1" v1, WITH gate (slot 16 Des 17:00, marker "exp: coba-dulu-biaya-waktu-baris1"). VARIABLE: baris pertama caption adalah biaya + waktu + syarat konkret ("Gratis, [waktu] menit, tanpa [syarat]"); hasil coba pindah ke baris 2. GATE (wajib): grep baris 1 caption-threads.txt SEBELUM posting, pastikan mengandung "Gratis" atau "Rp" DAN angka waktu ("detik" atau "menit"); bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: hasil-dulu v2 jalan sesuai desain 9 Des tapi KALAH (Threads 1 like / 38 views / 0 balasan penonton vs target 105 + 1 balasan, vonis review 13 Des); variabel baru menguji biaya/waktu konkret di baris 1. HYPOTHESIS: Threads views >= 105 dan minimal 1 balasan penonton. CONTROL: Coba Dulu #06 Threads 105 views; #08 11 Des blog-only karena libur, bukan kontrol. Guardrail: biaya, waktu, syarat hasil coba beneran di run itu; tool gagal dicoba berarti VOID, jangan karang angka. Kandidat tool minggu ini: Gemini Transcribe atau Live Translate (lihat Hot topic 4), verifikasi gratis dan tersedia di Indonesia hari pakai.

NOT re-proposed: SPILL "mulai dari mana" (VOID dua kali, ditutup). Tanya Jawab kutipan-asli (VOID tiga kali, ditutup). Coba Dulu hasil-dulu (KALAH 13 Des, ditutup). Gratisan Mahasiswa confusion-point opener (KALAH 6 Des; garpu tetap di tengah/akhir caption). Komik pengakuan-opener (KALAH 6 Des). Prompt pembuka cerita polos tanpa angka (review 13 Des: median Threads 35 views vs target 212; pembuka cerita tetap terkunci tapi wajib memuat hasil terukur + waktu). SPILL first-reply 5-minute challenge (VOID, parkir).

## Hot topics (refresh 2026-12-14)

1. GPT-6.3 Astra bisa kerja sendiri sampai 24 jam, tapi HM-nya sudah tayang dan datar. OpenAI rilis 11 Des: konteks 1,05 juta token, harga API tetap $8/$40 per 1 juta token, input audio/video asli, mode persistent beta sampai 24 jam; skor Intelligence Index 64, satu poin di bawah Claude Fable 5.2 dengan biaya per tugas sekitar seperempatnya (Artificial Analysis, verifikasi hari pakai). V2EX hot 14 Des: topik Astra 123 balasan, plus anekdot pengguna yang gagal 10-20 jam di Astra lalu beres di bawah 1 jam di Gemini (labeli anekdot, bukan benchmark). Peka sudah tayang HM Astra 12 Des: Threads 56 views, IG carousel 2 likes, reel benchmark IG 3 likes. Angle for Peka: JANGAN ulang HM Astra; pakai Bandingin Model Astra vs Fable 5.2 (angka + biaya per tugas, jangan jadikan satu pemenang mutlak) atau SPILL pain batas pemakaian mode persistent ("agent jalan semalaman, kuota habis di jam berapa?"). Guardrails: klaim bukti matematika OpenAI sebagian belum di-review sejawat, jangan sebut terbukti; mode persistent beta dan bisa menghabiskan limit lebih cepat, sebut jujur; verifikasi ketersediaan di paket Indonesia hari pakai.

2. Agent paralel lagi meledak: Orca +19.943 star dalam 7 hari. Snapshot GitHub 6-13 Des: stablyai/orca naik ke sekitar 178 ribu star (+19.943, tercepat minggu ini), pingdotgg/t3code +8.157, deepseek-harness +2.939, opencode +1.454; 92 repo coding agent yang dilacak naik total 41.852 star seminggu dan 5 teratas mengambil 75 persennya. Pain-nya konkret: jalanin banyak agent barengan itu berantakan, orang butuh satu tempat buat ngatur semuanya. Angle for Peka: SPILL malam ini cocok banget sama eksperimen X vs Y (Orca vs T3 Code buat jalanin agent paralel, dua-duanya belum ada di posted.log per 14 Des); BLUEPRINT langkah pertama jalanin dua agent di satu repo. Guardrails: angka star berubah tiap hari, ambil dari halaman repo resmi hari pakai; cek posted.log dan tambahkan repo ke tools.json sebelum posting; jangan klaim gratis penuh bila modelnya tetap butuh API key berbayar, sebut biaya modelnya jujur.

3. Beasiswa dan pelatihan AI gratis Indonesia, tenggat akhir tahun. Social search 14 Des: AI Camp DBS Foundation x Dicoding buat murid SMK (carousel Dicoding 11 Des 2,4 ribu likes, klaim 80.000 beasiswa, pendaftaran sampai 31 Des 2026 menurut postingan itu, pengumuman 8 Jan 2027); Program Pijak x IBM SkillsBuild x Dicoding, pelatihan AI gratis bersertifikat buat pelajar, mahasiswa, dan umum (postingan INDBeasiswa 10 Des); Google AI Plus mahasiswa sisa 17 hari sampai 31 Des. Ini pola yang menang di akun sendiri: Kiro Students Threads 26 likes / 2.970 views karena nama besar + nilai konkret + syarat yang bikin orang cek status dirinya. Angle for Peka: Bansos/Gratisan satu program per edisi, sebut syarat mentok dan jalan keluarnya di tengah caption (bukan pembuka), tutup garpu pengalaman "Kamu lolos syarat yang mana, SMK, mahasiswa, atau umum?". Guardrails: verifikasi tenggat dan syarat di halaman resmi program hari pakai, karena postingan sosial soal AI Camp tidak kompak (ada yang menulis pendaftaran sampai 31 Jan 2027); Google AI Plus wajib metode bayar dan otomatis Rp75.000/bulan sesudah 12 bulan, Rp1 itu verifikasi bukan harga.

4. Harga API Gemini 4 naik 25 persen, di minggu yang sama Google rilis Transcribe dan Nano Banana 3. Kenaikan harga API 11 Des (verifikasi di halaman harga resmi Google hari pakai) itu taruhan uang langsung buat developer; Gemini Transcribe 1 dan Transcribe Live 1 rilis 10 Des (batch sampai 8 jam, 93 bahasa, sekitar $0,0032/menit menurut liputan, verifikasi hari pakai); Nano Banana 3 membawa output SVG berlapis yang bisa diedit. Peka sudah tayang AI Pekan Ini Nano Banana 3 buat foto produk 13 Des dan datar (Threads 32 views, IG 2 likes), jadi jangan ulang sudut foto produk. Angle for Peka: HM peringatan biaya ("cek tagihan API kamu sebelum akhir bulan", langkah cek konkret di caption, format peringatan terbukti menang); Coba Dulu Transcribe buat transkrip rekaman kuliah/rapat, cocok sama eksperimen biaya + waktu 16 Des bila gratis dan tersedia di Indonesia. Guardrails: bedakan harga API developer dari langganan konsumen; jangan klaim Transcribe gratis tanpa cek tier-nya; angka harga dari halaman resmi, bukan liputan.

5. Format question + story naik lagi, bahasa #Belajar dan #Kuliah jauh di atas #AI. FYP 14 Des: TOP (n=25) question 28 persen, story 24 persen, day-counter 0 persen, rata-rata 37 kata; top post #Belajar 13.046 likes ("Kenapa belajar secandu itu?"), #Kuliah format pilihan bernomor 4.273 likes, #Mahasiswa 11.387 likes. Tag-watch 14 Des (101 postingan, 7 hari): #Belajar rata-rata 2.076 likes median 86, #Mahasiswa 1.516 median 15,5, #Kuliah 542 median 109,5, sementara #AI cuma rata-rata 30,6 median 3. Angle for Peka: tag penutup tetap #AI (kunci manual user 6 Nov, jangan ganti), tapi pinjam bahasa dan topiknya di hook: belajar, kuliah, semester, UAS, skripsi; Prompt Harian buka cerita yang memuat hasil terukur + waktu (aturan review 13 Des) lalu tutup pilihan paksa; SPILL dan Gratisan pakai format LIST pilihan bernomor 3-5 item yang bisa dihitung pembaca. Guardrails: pertanyaan reflektif ala #Belajar boleh jadi hook cerita, tapi penutup tetap tepat satu pilihan paksa; caption root 30-40 kata; jangan tiru topik politik kampus yang lagi viral, itu di luar niche dan rawan.

Carried, still true and still not aired: Claude Duet lepas waitlist 10 Des di 153 negara buat Pro/Max/Ultra/Team (agent proaktif, verifikasi Indonesia termasuk atau tidak hari pakai; kandidat HM debat dua sisi atau Coba Dulu). Anthropic async tools GA di Messages API + tunda pretraining frontier berikutnya sampai Januari 2027 (latar, abstrak buat pembaca umum, jangan jadi HM tanpa taruhan konkret). GitHub Copilot programmatic tool calling lokal + Copilot Fusion di semua paket sejak 7 Des (kandidat SPILL pain VS Code, verifikasi changelog GitHub hari pakai). Cloudflare Infire open source (kandidat BLUEPRINT gratis-lokal, verifikasi repo hari pakai). Gemini agent buat bisnis bisa menjalankan Claude Opus 5.5 + Sonnet 5.5 di dalamnya (pola "Gemini ngebangun, Claude ngecek" masih ramai; SPILL workflow). Kacamata pintar Gemini dijual mulai 10 Des di AS + Korea (belum Indonesia, jangan klaim tersedia di sini; Live Translate di app bisa dicoba). ChatGPT Wallet + Dots ke Plus (verifikasi Indonesia hari pakai, jangan klaim gratis). Gemini Decisions API resmi rilis 8 Des (kandidat BLUEPRINT, verifikasi halaman Google hari pakai). Gelombang blokir akun AI masih panas (peringatan razia Antigravity 24.704 views; SPILL #45 99 likes / 2.868 views): angle cek status akun + jalur resmi saja, JANGAN ajari muterin TOS. Belajar AI dari fundamental masih naik: Prompt roadmap langkah pertama gratis beneran, jangan janji jago sehari. Mistral Large 4, Cursor Live Apps, Google Canvas, Inkling 2 Mini: kandidat SPILL/BLUEPRINT, verifikasi hari pakai. Sudah tayang dan datar, jangan ulangi sudutnya: HM Astra 12 Des, AI Pekan Ini Nano Banana 3 foto produk 13 Des, Komik Qwen4 13 Des (Threads 82 views), enkripsi/post-quantum 6 Des, Sora tutup 6 Des.

Format note, update 14 Des: question dan story di TOP naik lagi (28 dan 24 persen, dari 14 dan 9 persen pada 10 Des), day-counter tetap 0 persen di TOP. Bacaan hati-hati: sampel TOP kecil (n=25) dan top post yang sama bertahan berhari-hari, jadi ini sinyal arah, bukan hukum. Yang konsisten: LIST pilihan bernomor menang (#Kuliah 4.273 likes), peringatan bertaruhan akun/uang menang (peringatan penipu Threads 22.690 likes masih bertahan di sampel, peringatan razia Antigravity Peka 24.704 views), dan bahasa belajar/kuliah mengalahkan bahasa AI generik di tag-watch. Di akun sendiri minggu 7-13 Des: SPILL pain + stack menang (median IG 32, #51 Threads 78/3.305), Gratisan nama besar + syarat spesifik menang (Kiro 26/2.970), Prompt cerita polos kalah (median Threads 35), HM abstrak kalah. Eksperimen caption minggu ini (X vs Y, jawaban dulu, biaya + waktu) dinilai review 20 Des; jangan nilai dari snapshot hari pertama.

## Moments and calendar to ride this week

- 14 Des: trend watch refresh 08:15 (this file); Prompt Harian 12:30 (cerita + hasil terukur + waktu); Coba Dulu 17:00; SPILL 21:30 (experiment 1 slot: X vs Y opener, kandidat Orca vs T3 Code).
- 15 Des: Bandingin Model 10:30 (kandidat Astra vs Fable 5.2); Tutorial Mirror 15:36; Tanya Jawab 17:00 (experiment 2 slot: jawaban dulu, hanya bila ada pertanyaan nyata).
- 16 Des: Prompt Harian 12:30; Coba Dulu 17:00 (experiment 3 slot: biaya + waktu di baris 1, kandidat Transcribe/Live Translate).
- 17 Des: Gratisan Mahasiswa 14:00 (Google AI Plus sisa 14 hari, atau AI Camp/Program Pijak bila lolos bar seleksi); Gemini Gems dihapus permanen menurut catatan lama, verifikasi sebelum dipakai sebagai momen.
- 18 Des: Bandingin Model 10:30; Prompt Harian 12:30; Tutorial Mirror 15:36; Coba Dulu 17:00.
- 19 Des: Tanya Jawab 17:00.
- 20 Des: AI Pekan Ini 16:00; Sunday review 20:00 (menilai eksperimen 14-16 Des).
- 31 Des 2026: tenggat klaim Google AI Plus mahasiswa (17 hari dari 14 Des) dan tenggat pendaftaran AI Camp menurut postingan Dicoding 11 Des (verifikasi halaman resmi, ada postingan lain yang menulis 31 Jan 2027).
- Ongoing locks: jualan di luar IG, Pancingan OFF, giveaway ON HOLD. FB gate sejak 17 Nov, hari ke-28 pada 14 Des, belum ada postingan FB yang tayang sejak itu dan tidak ada retry membabi buta. No link in any post text on any platform; the edition link lives printed inside the visual as an admin-owned s.peka.ai.id shortlink, with one instruction sentence in the caption. Every new external link goes through s.peka.ai.id first; if shortening fails, STOP before posting. SPILL on Facebook stays one format per edition, default carousel. Threads tepat 1 hashtag #AI, tanpa em-dash/en-dash, tanpa perintah install di caption.

## Archive (experiments judged by Sunday review)

Judged Sun 2026-12-13 (weekly review, fresh CLI metrics 13 Dec ~20:00 WIB;
SPILL median Threads 7 likes / 392 views, IG 32; Gratisan Kiro 26/2.970;
Prompt median Threads 35 views; FB no posts all week, gate since 17 Nov):

- SPILL "mulai dari mana" opener v2 (slot 7 Des, #48): VOID (formal).
  Caption pola #11 standar, bukan pembuka eksperimen. Angka segar:
  Threads 3 likes / 106 views, IG 32 likes. VOID kedua, variabel
  ditutup, pengganti X vs Y terjadwal 14 Des.
- Tanya Jawab kutipan-asli v3 (slot 8 Des, #03): VOID (formal).
  Pembuka parafrase, bukan kutipan persis. Angka segar: Threads
  0 likes / 30 views, IG 3 likes. VOID ketiga, variabel ditutup,
  pengganti jawaban-dulu terjadwal 15 Des.
- Coba Dulu hasil-dulu v2 (slot 9 Des, #07 TTSMaker): KALAH (formal).
  Jalan sesuai desain, tapi Threads 1 like / 38 views / 0 balasan
  penonton vs target >=105 views + 1 balasan; IG 7 likes sinyal
  parsial saja. Tidak masuk playbook; pengganti biaya+waktu
  terjadwal 16 Des.

Checked 2026-12-10 (trend watch refresh, from posted.log + performance.log + caption files; formal verdict menunggu review Minggu 13 Des 20:00):

- SPILL "mulai dari mana" opener v2 (slot 7 Des 21:30, edisi #48, marker "exp: spill-mulai-dari-mana-v2" TIDAK ADA di posted.log): VOID. Baris 1 caption-threads.txt yang tayang ("SPILL REPO #48: SKILL OPENCODE. OpenCode kamu masih bayar API key? ...") adalah pola #11 standar, bukan pertanyaan "Mau belajar [stack] dari nol, mulai dari mana?". Gate grep baris 1 tidak diterapkan run. Angka (Threads 2 likes / 76 views, IG 31 likes) tidak menguji hipotesis. Ini VOID kedua buat variabel ini (v1 30 Nov juga VOID); jangan ajukan ulang tanpa perubahan generator. Variabel diganti "X vs Y" opener di refresh ini.
- Tanya Jawab kutipan-asli v3 (slot 8 Des 17:00, edisi #03, marker TIDAK ADA di posted.log): VOID. Baris 1 caption-threads.txt yang tayang ("Kemarin ada yang nanya di IG: 'kalo buka chat baru, gimana cara ai nya paham konteks sepenuhnya ya bang?' ...") adalah parafrase + kutip, bukan kutipan persis sebagai pembuka. Gate grep baris 1 tidak diterapkan run. Angka (Threads 0 likes / 15 views, 0 balasan penonton; IG 3 likes) tidak menguji hipotesis. Ini VOID ketiga buat variabel ini (v1 24 Nov, v2 tidak jalan 1 Des, v3 8 Des); variabel DROPPED, diganti "jawaban dulu" di refresh ini.
- Coba Dulu hasil-dulu v2 (slot 9 Des 17:00, edisi #07, marker "exp: coba-dulu-hasil-dulu-v2" ADA di posted.log): JALAN sesuai desain. Baris 1 caption-threads.txt yang tayang ("Aku coba TTSMaker, hasilnya teks 351 karakter jadi suara 24 detik dalam 49 detik.") cocok pola gate "Aku coba ..., hasilnya ...". Snapshot: Threads 1 like / 20 views / 0 balasan penonton, IG 7 likes (naik dari 2-3 di #06). Hipotesis BELUM TERPENUHI di snapshot (target views >= 105 + min 1 balasan penonton); IG membaik tapi Threads jauh di bawah kontrol #06 (6 likes / 105 views). Menunggu verdict formal review Minggu 13 Des 20:00. Variabel tidak diajukan ulang; diganti "biaya + waktu di baris 1" di refresh ini.

Judged Sun 2026-12-06 (weekly review, fresh CLI metrics 6 Dec ~20:00 WIB;
pillar medians this week: SPILL Threads 11 likes / 241 views, IG 36 likes;
Prompt Threads 3 likes / 29 views; HM IG 1,5 likes, Threads 20 views;
Bansos Threads 4 likes / 150 views; Gratisan Threads 2 likes / 196 views;
FB: no posts aired all week, gate 403 day 20):

- SPILL "mulai dari mana" opener (slot 30 Nov 21:30, edisi #41, marker
  "exp: spill-mulai-dari-mana" in posted.log): VOID. Caption file
  spill/out/2026-11-30/caption-threads.txt opens with the standard
  SPILL #11 pattern ("SPILL REPO #41: SKILL ANTIGRAVITY. Agent
  Antigravity kamu masih kerja polosan tanpa skill? ..."), not with a
  "Mau belajar [stack] dari nol, mulai dari mana?" first line naming
  the stack. Numbers (Threads 18 likes / 349 views, IG 106 likes) do
  not test the hypothesis. Do not re-propose without a gate that greps
  line 1 of caption-threads.txt before posting.
- Tanya Jawab kutipan-asli v2 (slot 1 Des 17:00): NOT RUN. Slot
  dibatalkan user ('ini gausah'); build 2026-12-01-antigravity-9router-
  disconnect-aman exists but never aired. Edisi #02 (5 Des) aired with
  a paraphrase + quote opener ("Kemarin ada yang nanya di IG: 'cara
  maksimalin antigravity...'") and no exp marker: Threads 2 likes /
  134 views, 0 viewer replies; IG reel 41 likes (best non-SPILL IG
  this week). Not the experiment; variable still untested.
- Gratisan Mahasiswa confusion-point opener (slot 3 Des 14:00, debut
  seri, marker "exp: gratisan-mahasiswa-confusion-opener"): KALAH.
  Ran as designed (line 1 = "Udah verifikasi atau mentok di langkah
  berapa?"). Threads 0 likes / 189 views / 0 replies / 1 repost; IG 4
  likes. Hypothesis FAILED on both sides (min 1 viewer reply, views
  >= 562). Confusion-point fork stays mid/end caption (proven 7-11
  Nov), never the opener. Guard added to playbook + peka-gratisan-
  mahasiswa cron.
- Komik Peka #03 pengakuan-opener (slot 25 Nov 19:00, from 23 Nov
  refresh): KALAH. Ran as designed ("Piko pernah bingung milih AI buat
  skripsi."). Threads 1 like / 40 views / 0 comments / 1 repost; IG 5
  likes. Hypothesis FAILED on both sides (min 1 viewer reply, views
  >= control #02 81 snapshot / 87 24j). Do not open Komik captions
  with a character confession; guard added to peka-komik-peka cron.
- Coba Dulu hook hasil-dulu (slot 23 Nov 17:00, edisi #01 Photopea):
  VOID (confirmed, see archive 30 Nov). First line aired was a problem
  statement, not a result; no exp marker. Variable still untested.
- Tanya Jawab kutipan-asli (slot 24 Nov 17:00, edisi #01 Ollama):
  VOID (confirmed, see archive 30 Nov). Opener aired was a paraphrase,
  not a verbatim quote. Variable still untested; v2 slot 1 Dec was
  cancelled (see above).

Checked 2026-11-30 (trend watch refresh, from posted.log + performance.log + caption files; Sunday review 29 Nov TIDAK jalan karena libur, engagement-review cron off selama libur; verdict formal menunggu review Minggu 6 Des 20:00):

- Coba Dulu hook hasil-dulu (slot 23 Nov 17:00, edisi #01 Photopea): VOID. Baris pertama caption-threads.txt yang tayang adalah pernyataan masalah ("Foto produk di meja berantakan, dipajang di katalog malah kayak barang hilang."), bukan hasil ("Aku coba X, hasilnya Y dalam Z menit"); hasil baru muncul di paragraf kedua. Tanpa marker exp di posted.log. Angka: IG reel 0 likes snapshot, 4 likes 24j; metrik Threads tidak tersedia (posted.log mencatat link Threads, tapi laporan harian 23 Nov tidak menemukan bukti tayang). Variabel belum teruji; jangan ajukan ulang tanpa gate grep baris 1 sebelum posting.
- Tanya Jawab kutipan-asli (slot 24 Nov 17:00, edisi #01 Ollama): VOID. Pembuka caption-threads.txt yang tayang adalah parafrase ("Kemarin ada yang nanya di Threads: Ollama lemot di laptop..."), bukan kutipan persis dalam tanda kutip. Tanpa marker exp di posted.log. Angka: Threads 2 likes / 176 views / 0 komentar; IG 2 likes snapshot, 8 likes 24j. Variabel belum teruji; diajukan ulang sebagai eksperimen 2 minggu ini, DENGAN gate grep baris 1 sebelum posting.
- Komik Peka #03 pengakuan-opener (slot 25 Nov 19:00, marker "exp: komik-pengakuan-opener" tidak ada di posted.log): JALAN sesuai desain. Baris pertama caption-threads.txt yang tayang ("Piko pernah bingung milih AI buat skripsi.") adalah pengakuan relatable tokoh komik, bukan hook topik. Angka: Threads 1 like / 40 views / 0 komentar / 1 repost; IG 5 likes. Hipotesis TIDAK TERPENUHI di kedua sisi: 0 balasan penonton (target min 1) dan 40 views di bawah kontrol #02 (81 views snapshot / 87 views 24j). Menunggu verdict formal review Minggu 6 Des.

Judged Sun 2026-11-22 (weekly review, fresh CLI metrics 22 Nov ~20:00 WIB;
pillar medians this week: SPILL Threads 12 likes / 604 views, IG 15 likes /
711 views; Prompt Threads 5 likes / 191 views; HM IG 2,5 likes / 58,5 views;
Bansos Threads 7 likes / 257 views; Gratisan Threads 14 likes / 635,5 views;
Tutorial Mirror Threads 3,5 likes / 151,5 views; BLUEPRINT #03 51 likes /
4.590 views):

- SPILL first-reply 5-minute challenge (slot 19 Nov 21:30, edisi #30):
  TIDAK JALAN / VOID. Balasan pertama berisi tantangan 5 menit TIDAK PERNAH
  tayang: `fetch-post-comments` root #30 (id 17875021917648704) total_count 0,
  tidak ada teks tantangan di folder out edisi, tidak ada marker exp di
  posted.log. Angka root #30 (Threads 12 likes / 246 views, IG 10 likes /
  505 views) tidak menguji hipotesis. Variabel belum teruji; jangan ajukan
  ulang desain slot yang sama tanpa memastikan balasan pertama benar-benar
  dibangun + terkirim sebelum dinilai.
- HM try-it step as the hook line (slot 20 Nov 09:36, IG + FB + blog):
  VOID. Hook caption IG yang tayang (media Df8ndq5j38U) adalah headline
  berita biasa ("Apple lagi bikin agen AI yang bisa menjalankan Mac kamu
  sendiri."), bukan langkah coba konkret; blok COBA SEKARANG di badan caption
  pun hanya persiapan ("catat 3 tugas berulang"), bukan eksekusi di tool.
  Angka (IG 2 likes / 34 views, Threads 1 like / 47 views) tidak menguji
  hipotesis. VOID kelima beruntun buat desain slot HM; jangan ajukan ulang
  desain slot yang sama tanpa memastikan hook benar-benar ditulis sebagai
  langkah coba sebelum tayang. Pelajaran yang dipetik dicatat di learnings.md
  22 Nov: COBA SEKARANG wajib langkah yang bisa dieksekusi, bukan persiapan.
- Gratisan AI free-vs-paid comparison caption (slot 21 Nov 14:00,
  JetBrains Student Pack): MENANG PARSIAL. JALAN sesuai desain (caption
  Threads memuat "Gratis dapat completion + trial AI chat dan agent. Pro
  $10/bulan dapat 10 kredit AI/bulan + Junie, Claude Agent, Codex." +
  "Tim gratis atau tim Pro?"). Threads 6 likes / 398 views, 2,5x kontrol
  Gamma (162 views), hipotesis views TERPENUHI; tapi 0 balasan penonton,
  hipotesis balasan GAGAL, dan views tetap di bawah target pilar 562 serta
  jauh di bawah Figma (873) dan AI Plus (1.619). Verdict: perbandingan
  gratis-vs-berbayar mengangkat views di atas kontrol lemah tapi bukan
  pendongkrak reach dan tidak menarik balasan. Dipromosikan ke playbook
  Gratisan sebagai varian caption OPSIONAL (bukan pengganti seleksi tawaran:
  segmen mahasiswa + nama besar + tawaran besar tetap didahulukan).

Checked 2026-11-19 (trend watch refresh, from posted.log and
performance.log; Sunday review 22 Nov 20:00 confirms the verdicts):

- Prompt Harian day-counter opener (slot 17 Nov 12:30, edisi #27):
  NOT RUN. Caption #27 aired with the story opener ("Deskripsi produk
  yang bikin pembeli langsung checkout", Threads 174 views, 8 likes,
  8 reposts); posted.log records "exp: prompt-day-counter NOT RUN
  (desain ganti pembuka cerita, bentrok aturan terkunci)". The variable
  conflicts with the locked story-opener rule (won 8 Nov), so it cannot
  run as a replacement opener in this slot design. Do not re-propose
  the same design. A day-counter SERIES LABEL that keeps the story
  opener intact is a different variable and may be proposed fresh.
- HM two-sided provocation "AI udah mentok?" (slot 18 Nov 09:36):
  VOID. HM 18 Nov aired "Bos AI Meta bikin deepfake Sam Altman, malah
  lolos aturan" (IG 2 likes, FB gate 403, Threads frozen), no
  "exp: hm-two-sided-provocation" marker in posted.log. Fourth
  topic-dependent VOID in a row for HM slot experiments (6 Nov
  Perplexity, 10 Nov Anthropic IPO, 13 Nov Hydrogen, 18 Nov deepfake).
  Lesson carried into the 19 Nov refresh: slot experiments must be
  VARIABLE-level (caption/reply pattern), independent of which news
  topic the HM run picks, or they keep going VOID. Do not re-propose
  a topic-locked HM slot design.

Judged Sun 2026-11-15 (weekly review, fresh CLI metrics 15 Nov 20:00 WIB;
pillar medians this week: SPILL Threads 42 likes / 1.533 views, IG 24,5
likes; Prompt Threads 3 likes / 135 views; HM IG carousel 3 likes;
Bansos Threads 9 likes; Gratisan Threads 7 likes):

- Prompt Harian before/after prompt (slot Fri 13 Nov 12:30, edisi
  #23): TIDAK JALAN sesuai desain. Caption Threads #23 ("Foto udah
  bagus, captionnya malah mentok...") + slide 1 (cover standar + satu
  prompt) TIDAK membawa perbandingan sebelum/sesudah sama sekali, dan
  posted.log tidak memuat marker "exp: prompt-before-after". Angka
  #23 (Threads 1 like / 127 views, IG 2 likes) tidak menguji hipotesis.
  Variabel belum teruji; jangan ajukan ulang desain slot yang sama
  tanpa memastikan generator benar-benar membangun slide + caption
  perbandingan sebelum tayang.
- HM Gemini 4 Carbon try-it step (slot Fri 13 Nov 09:36): VOID. HM
  13 Nov yang tayang bertopik Gemini 4 Hydrogen, bukan Carbon; marker
  di posted.log mencatat VOID. Ini pola berulang: variabel try-it
  model baru VOID ketiga kalinya karena topik tayang bukan model yang
  dirancang (6 Nov Perplexity, 10 Nov Anthropic IPO, 13 Nov Hydrogen).
  Jangan ajukan ulang desain slot yang sama; topik Carbon sendiri
  tetap layak jadi HM biasa.
- SPILL comparison slide (slot Fri 13 Nov 21:30, edisi #24): TIDAK
  JALAN sesuai desain. Slide 1 #24 adalah cover standar (daftar 5
  repo + star), tanpa tabel perbandingan dua kolom; caption pola #11
  biasa; posted.log tidak memuat marker "exp: spill-comparison-slide".
  Angka #24 (Threads 20 likes / 808 views, IG 32 likes / 39 saves /
  1.309 views) tidak menguji hipotesis. Variabel belum teruji; jangan
  ajukan ulang desain slot yang sama tanpa memastikan generator
  benar-benar membangun slide perbandingan sebelum tayang. Catatan
  samping: format perbandingan TERBUKTI menang di luar eksperimen ini
  lewat reel benchmark HM Hydrogen 13 Nov (IG 23 likes / 1.817 views
  vs carousel HM median 3 likes), jadi formatnya dipromosikan lewat
  jalur HM, bukan SPILL.
- Gratisan AI honest renewal price (slot Wed 11 Nov 14:00, dari
  refresh 9 Nov): MENANG PARSIAL. Jalan sesuai desain (harga perpanjang
  Rp75.000/bulan + sisa 50 hari + garpu SheerID). Threads 11 likes /
  1.619 views / 4 reposts, dan 1 komentar TERBUKTI balasan penonton
  asli ("Mauuu", Azmi Hafizharahman, terverifikasi via
  fetch-post-comments). Views setara kontrol #28 (1.654) dan 5x kontrol
  7 Nov (308), tapi likes di bawah #28 (18) dan IG/FB lemah (IG 2 likes
  / 1 save / 210 views, FB 18 views). Verdict: harga perpanjang jujur
  TIDAK membunuh reach dan menarik balasan penonton, tapi bukan
  pendongkrak reach. Dipromosikan ke playbook Gratisan sebagai praktik
  transparansi (cantumkan harga perpanjang jujur), bukan sebagai
  pendongkrak views.
- BLUEPRINT first-step framing on agent memory (retry Threads 13 Nov
  22:20): MENANG. Retry Threads edisi #02 claude-mem tayang: Threads
  3 likes / 307 views / 3 reposts; IG 7 likes / 7 saves / 353 views
  vs kontrol #01 (2 likes / 558 views), FB 231 vs 117 views. Framing
  langkah pertama menang di IG (likes + saves) dan FB (views), dan
  Threads retry solid. Dipromosikan ke playbook sebagai aturan
  BLUEPRINT: caption + slide wajib bingkai langkah pertama konkret.

Experiments from the 2026-11-09 refresh (checked 12 Nov from
posted.log and performance.log; judged Sun 2026-11-15 20:00 unless
noted VOID or not run):

- HM GIF try-it step on ChatGPT Images 2.6 (slot Tue 10 Nov 09:36):
  VOID. HM 10 Nov yang tayang bertopik Anthropic IPO (IG 1 like,
  FB views tidak tersedia), bukan Images 2.6; marker di posted.log
  mencatat VOID. Ini VOID kedua buat variabel yang sama (6 Nov juga
  VOID dengan topik Perplexity Teammates). Jangan ajukan ulang
  desain slot yang sama; topik Images 2.6 sendiri tetap layak jadi
  HM biasa bila ada slot kosong, lihat Hot topic carried di atas.
- Prompt Harian thesis Bab 3 checklist (slot Wed 11 Nov 12:30):
  TIDAK JALAN sesuai desain. Prompt #21 yang tayang bertema bisnis
  ("follow-up pembeli yang belum bayar", Threads 221 views, 1 like,
  1 balasan), tanpa marker "exp: prompt-bab3-checklist" di
  posted.log. Variabel belum teruji; jangan ajukan ulang desain
  slot yang sama tanpa memastikan tema tayang sesuai desain.
  Catatan: angka #21 (views 221, likes 1) jadi kontrol tambahan
  buat eksperimen before/after di atas.
- Gratisan AI honest renewal price (slot Wed 11 Nov 14:00): JALAN
  sesuai desain, menunggu verdict review Minggu 15 Nov 20:00.
  Caption membawa harga perpanjang Rp75.000/bulan + sisa 50 hari +
  garpu SheerID. Hasil snapshot 22:30: Threads 7 likes, 1 komentar,
  1.295 views, 1 repost; IG 0 likes; FB 0 likes, 9 views.
  Bandingkan kontrol 7 Nov (Threads 14 likes, 308 views, 2 balasan)
  dan #28 (18 likes, 1.654 views): views jauh di atas kontrol 7 Nov
  tapi likes setengahnya, IG 0. Hipotesis balasan (minimal 1 balasan
  penonton) terpenuhi secara angka komentar, tapi review Minggu
  yang memutuskan apakah komentar itu balasan penonton asli dan
  apakah verdictnya MENANG, PARSIAL, atau KALAH. Jangan kutip
  sebagai bukti sebelum verdict. VERDICT review 15 Nov 20:00:
  MENANG PARSIAL (lihat arsip 15 Nov di atas): komentar TERBUKTI
  balasan penonton asli ("Mauuu"), views 1.619 setara #28, tapi
  likes di bawah kontrol; harga perpanjang jujur dipromosikan ke
  playbook sebagai transparansi, bukan pendongkrak reach.

Judged Sun 2026-11-08 (weekly review, fresh CLI metrics 8 Nov 20:00 WIB;
pillar medians this week: SPILL Threads 14 likes, IG 31 likes; Prompt
Threads 3 likes; HM Threads 3 likes):

- HM gemini-try-it-step (slot Fri 6 Nov 09:36): VOID. HM 6 Nov yang
  tayang bertopik Perplexity Teammates (Threads 3 likes, 42 views,
  rantai 5/5 lengkap), bukan Gemini file editing; marker di posted.log
  mencatat VOID. Variabel tidak teruji dan tidak dipromosikan. Jangan
  ajukan ulang desain slot yang sama tanpa memastikan topik tayang
  sesuai desain.
- BLUEPRINT first-step framing on agent memory (slot Fri 6 Nov 20:00):
  TIDAK TERUJI di Threads. Edisi #02 claude-mem tayang di IG + FB
  dengan framing first-step SESUAI desain di caption ("Langkah
  pertama: pisahin aturan dan riwayat keputusan ke file terpisah"),
  tapi Threads gagal 429 dan belum tayang (retry diusulkan sebelum
  21:00 WIB 8 Nov). Sinyal parsial IG/FB: IG 7 likes / 353 views /
  7 saves vs kontrol #01 (2 likes / 558 views, usia seminggu), FB
  231 views vs #01 117 views. Hipotesis Threads tidak bisa dinilai;
  TIDAK dipromosikan ke playbook. Uji ulang lewat retry Threads,
  atau ajukan varian baru dengan pencatatan yang sama. UPDATE review
  15 Nov 20:00: retry Threads tayang 13 Nov 22:20 (3 likes / 307 views
  / 3 reposts) - verdict kini MENANG (lihat arsip 15 Nov di atas),
  aturan first-step dipromosikan ke playbook BLUEPRINT.
- Gratisan AI deadline plus verification catch, Threads re-test (slot
  Sat 7 Nov 14:00): MENANG PARSIAL. Jalan sesuai desain (deadline
  31 Des 2026 + sisa 54 hari + catch SheerID + garpu "mentok di
  langkah berapa?"). Threads 14 likes / 308 views / 8 reposts /
  2 balasan, dan 1 balasan penonton ASLI menanyakan titik gagal yang
  dirancang ("Yang bikin ribet SheerID-nya, email kampus aktif doang
  yang lolos?"), hipotesis balasan TERBUKTI. Tapi reach jauh di
  bawah kontrol #28 (1.654 views / 18 likes) dan IG/FB di bawah #31
  (IG 3 likes / 1 save / 171 views vs 8 / 8 / 353; FB 52 vs 117).
  Verdict: mekanisme garpu confusion-point dipromosikan ke playbook
  Gratisan (balasan terverifikasi); hitung mundur deadline saja
  tidak dipromosikan sebagai pendongkrak reach.
- Prompt Harian pembuka cerita relatable (izin user 4 Nov, edisi #14
  mulai 5 Nov, dinilai review ini): MENANG. Caption Threads dibuka
  1-2 kalimat cerita pengalaman mencoba di #14, #16, #17, #18:
  Threads views 111-260 (median ~215) dan likes median 4,5, vs
  #11-#13 tanpa cerita views median 58 dan likes median 2.
  Dipromosikan ke playbook sebagai aturan Prompt Harian.

Experiments from the 2026-11-02 refresh, NOT run as designed
(checked 5 Nov from posted.log and performance.log, before the
Sun 2026-11-08 review; recorded here so the new experiments above
do not re-propose them):

- HM two-sided close on the robots.txt opt-out (slot Tue 3 Nov
  09:36): VOID. HM 3 Nov aired "Claude Code dilarang bikin klon
  game" (Threads 323 views, chain complete) with no "exp:
  robots-two-sided" marker in posted.log. The designed test
  produced no result and the hypothesis was not judged. The topic
  itself was not aired, so it is carried to Hot topic 5 above as a
  first explainer, not as a judged experiment. Do not re-propose
  the same two-sided slot design.
- Prompt Harian student confusion-point (slot Tue 3 Nov 12:30):
  DROPPED. Prompt #12 that aired was the interview theme ("jawaban
  interview yang bikin HRD ingat kamu", Threads 55 views), with no
  "exp: prompt-student-confusion" marker. This was the fourth
  failure to run this variable (24 Okt, 27 Okt retry, 30 Okt, 3
  Nov). Per the 2 Nov refresh rule, the variable is DROPPED with
  no further re-proposal in this slot design. The student
  confusion-point content itself continues through other pillars
  (Gratisan experiment 3 above, Hot topic 2), but not as a Prompt
  Harian slot experiment.

Judged Sun 2026-11-01 (weekly review, fresh CLI metrics 1 Nov 20:00 WIB; pillar medians this week: SPILL Threads 8.5 likes, Prompt Threads 6.5 likes).

- SPILL Repo #09 first-step framing (29 Okt): TIDAK JALAN sesuai desain. posted.log has no "exp: first-step" marker and the #09 caption is plain spec framing with no first step, so the designed test produced no result. NOT promoted on #09 evidence. BUT the tactic itself was used unplanned in SPILL #11 (caption names the most-useful repo hermes-lcm + one concrete first step) and #11 broke out: Threads 121 likes, 4.149 views, 33 reposts, 19 follows, 2 viewer replies. Verdict: tactic MENANG on #11 evidence; promoted to the playbook SPILL rule 1 Nov. Do not cite #09 as the proof.
- Prompt Harian #08 student-task test (30 Okt, PPT sidang): TIDAK JALAN sesuai desain, third failure to run this variable (24 Okt, 27 Okt retry, 30 Okt). The edition that aired was rotation theme "harga jualan" (Threads 6 likes, 58 views). Variable still untested; no verdict on the hypothesis. Stop re-proposing the same slot design; run it explicitly with the theme logged, or drop the variable.
- Gratisan AI #31 confusion-point framing (31 Okt, Gemini API): JALAN sesuai desain (caption + spec carry the verified failure point "limit dihitung per project, bukan per key"). Threads result UNVERIFIED (429, post not found via search/profile), so the replies hypothesis is untested on Threads. IG (8 likes, 8 saves, 353 views) and FB (117 views) are the best Gratisan numbers on those platforms, but the IG reel format also changed (first animated 4K reel), so the win is confounded. Verdict: MENANG PARSIAL di IG/FB; confusion-point sentence pattern promoted to the playbook Gratisan rule with the Threads caveat; re-test on Threads next edition with the variant logged.
- SPILL #06 use-case framing (26 Okt): TIDAK DINILAI. The variant was never recorded in posted.log, so the variable cannot be verified as applied. Fresh numbers are strong (Threads 11 likes/391 views; IG 19 likes/1.400 views; FB photo 1.345 views) but topic (Claude, 431 ribu star) and FB photo format confound them. Not promoted.
- Prompt #04 retry SynthID hot-topic (27 Okt): TIDAK JALAN sesuai desain, second failure. The edition that aired was #05 "kalender konten 7 hari" (Threads 8 likes, 106 views), a rotation theme. Variable still untested; no verdict on the hypothesis.
- Gratisan AI #28 student-segment (28 Okt, Google AI Plus): JALAN sesuai desain. Threads 18 likes, 1.654 views, 7 reposts vs Copilot Free control (15 likes, 514 views, 7 reposts): likes +20%, views 3,2x. The single Threads reply was spam, so viewer replies = 0; IG stayed weak (2 likes, 45 views, carousel only). Verdict: MENANG di reach Threads, KALAH di balasan; student-segment targeting promoted to the playbook Gratisan rule with the reply caveat.
- Eksperimen tanpa-link (31 Okt, locked rule, judged at this review per playbook): LANJUT. Clean no-link editions topped Threads views (SPILL #11: 4.149; bansos ChatGPT Pro: 1.020); the one broken no-link edition (HM 31 Okt, empty root caption + 429 chain failure, 17 views snapshot) was the bottom. Fix execution (caption files must not live only in /tmp; retry 429 chains next day), keep the rule. Recorded in learnings.md 1 Nov.


- (seed, paused, NOT JUDGED) Store: test the choice question
  ("tim bulanan atau tahunan?") against the tag-a-friend close.
  PAUSED: jualan is FROZEN per user order 26 Okt 03:38 (the
  reactivation job for 29 Okt was disabled, no store posts until
  the user says otherwise), so the old "resumes 29 Okt" note is
  void. No verdict yet, do not run until jualan is unfrozen.

Experiments from the 2026-10-22 refresh, all judged Sun 2026-10-25:

- SPILL Repo #03 hook test (honest topical tie-in vs plain
  specific-number hook): verdict KALAH. Hipotesisnya balasan
  Threads naik; nyatanya komentar 1, sama dengan #04, dan IG likes
  2 di bawah #02 (9) dan #04 (7). Sinyal samping: FB views #03 708,
  tertinggi di pilar Spill, layak diuji ulang dengan desain yang
  lebih bersih, bukan dipromosikan sekarang.
- HM save-trigger add-on test (23 Okt, OpenAI): verdict KALAH,
  tidak terbukti. Saves tidak terekspos CLI manapun, komentar
  Threads tetap 0, dan edisi terganggu (IG tayang tanpa caption,
  rantai Threads terpotong), jadi uji ini tidak mengukur
  hipotesisnya.
- Prompt Harian hot-topic test (24 Okt, SynthID angle): verdict
  KALAH, tidak jalan sesuai desain. Edisi #02 yang tayang memakai
  tema rotasi "caption jualan" (bisnis), bukan tema hot-topic
  SynthID, jadi angkanya yang bagus (Threads 9-10 likes, 1 balasan,
  3 repost, 183 views) tidak menguji hipotesis. Variabel hot-topic
  masih belum teruji, hence the 27 Okt retry in the 26 Okt list,
  which itself failed to run as designed (see awaiting-verdict
  section above).

Seed experiments judged 25 Okt:

- (seed) HM closing debate question style (choice vs prediction):
  verdict KALAH, tidak terbukti. Varian per edisi tidak tercatat di
  posted.log, dan HM minggu ini tetap datar (Threads likes 5-7,
  balasan 0-4) tanpa pola varian yang jelas. Do not reuse as a
  tested tactic; log the variant per edition if retried.
- (seed) Prompt Harian Threads question (pain-point vs
  show-your-result): verdict KALAH, tidak terbukti. Edisi #01
  (pain-point) tidak tertangkap snapshot harian (snapshot mulai
  23 Okt), dan #03 yang memakai pertanyaan pain-point ("tugas apa
  yang paling sering kamu tunda?") meraih 0 balasan penonton.
