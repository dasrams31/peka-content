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

## Experiments this week (refresh 2026-12-17, slot 21-24 Des)

Three experiments, one variable each, scheduled 21-24 Des and judged by the Sunday review 27 Des 20:00. The 14-16 Des experiments all aired but none ran as designed (checked 17 Des from caption files + posted.log, see Archive): SPILL #54 line 1 had no " vs ", Tanya Jawab 15 Des opened with the paraphrase opener the gate banned, Coba Dulu 16 Des line 1 had "gratis" but no time figure, and no exp marker was written for any of the three. That is the third refresh in a row where a caption-pattern gate written only in this file was ignored by the run. So this set moves the variable to TOPIC SELECTION, which the daily crons already control, and keeps only one caption gate (Prompt, where the pattern is already the locked rule). The run that airs an experiment MUST write its exp marker into its posted.log line the same day. If the aired topic differs from the design, the experiment is VOID, not a result, and the variable is not re-proposed. No experiment may break a locked rule: brand design, exactly 1 closing hashtag #AI, no em-dash or en-dash, honest numbers only, fixed slots, no sales posts on IG, no link in any post text, no install commands in captions.

1. Prompt Harian "cerita angka + waktu" v1 (slot 21 Des 12:30, marker "exp: prompt-cerita-angka-waktu"). VARIABLE: kalimat cerita pembuka memuat hasil terukur DAN waktu pengerjaan ("keluar 3 versi dalam 2 menit"), bukan angka saja. GATE: grep kalimat pertama caption-threads.txt sebelum posting, pastikan ada angka hasil dan kata "menit" atau "detik"; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: review 13 Des mewajibkan hasil terukur + waktu; #40 (16 Des) baru memuat angka tanpa waktu (3 versi, 36 kata) dan meraih Threads 61 views, di atas median pilar 35 tapi jauh di bawah target 212. HYPOTHESIS: Threads views >= 120 (terbaik Prompt minggu 7-13 Des). CONTROL: median Threads 35 views (review 13 Des), #40 61 views. Guardrail: cerita pengalaman mencoba yang beneran, angka dan waktu hasil coba run itu, jangan karang.

2. SPILL "pain memori agent" v1 (slot 22 Des 21:30, marker "exp: spill-pain-memori"). VARIABLE: pemilihan topik, kelima repo edisi itu memecahkan pain memori/konteks/kuota agent (agent lupa konteks, output tool memenuhi konteks, sesi panjang makin mahal), hook baris 1 pain + stack/platform + angka spesifik sesuai playbook. WHY: repo memori/konteks adalah gelombang GitHub minggu ini (Hindsight +8.856 star 9-16 Des, context-mode +5.826, dua-duanya belum ada di posted.log per 17 Des) dan pain kuota/akun adalah pemicu balasan terkuat di akun sendiri (peringatan razia Antigravity 24.704 views). SPILL 14-15 Des yang generik datar di Threads (#54 171 views, #55 92 views vs median review 392). HYPOTHESIS: Threads likes >= 7 dan views >= 392 (median SPILL review 13 Des). CONTROL: median itu. Guardrail: repo segar (cek posted.log), tambahkan ke tools.json sebelum posting, angka star dari halaman repo resmi hari pakai, jangan klaim gratis penuh bila tetap butuh API key berbayar.

3. Gratisan Mahasiswa "cek status diri H-7" v1 (slot 24 Des 14:00, marker "exp: gratisan-cek-status-h7"). VARIABLE: pemilihan tawaran + bingkai, tawaran nama besar dengan tenggat akhir tahun (Google AI Plus mahasiswa, klaim terakhir 31 Des, sisa 7 hari di slot ini) dibingkai sebagai cek status diri: syarat mentok (SheerID, usia 18+, metode bayar wajib, otomatis Rp75.000/bulan sesudah 12 bulan) disebut di tengah caption, bukan pembuka, tutup garpu pengalaman. WHY: pola nama besar + syarat spesifik menang besar (Kiro Students Threads 26 likes / 2.970 views) sementara Google AI Plus edisi sebelumnya cuma 6 likes / 223 views tanpa bingkai tenggat dan cek status; Tanya Jawab 15 Des soal dosen swasta dan Google AI Plus membuktikan pertanyaan syaratnya nyata. HYPOTHESIS: Threads views >= 562 (target pilar Gratisan). CONTROL: Google AI Plus mahasiswa 223 views, target pilar 562. Guardrail: verifikasi tenggat dan syarat di halaman resmi Google hari pakai; Rp1 itu verifikasi metode bayar, bukan harga; jangan janjikan semua mahasiswa lolos.

NOT re-proposed: SPILL X vs Y opener, Tanya Jawab jawaban-dulu, Coba Dulu biaya + waktu baris 1 (ketiganya tidak jalan sesuai desain 14-16 Des, variabel caption-pattern ditutup sampai ada perubahan generator yang menegakkan gate, bukan cuma tulisan di file ini). SPILL mulai-dari-mana, Tanya Jawab kutipan-asli, Coba Dulu hasil-dulu, Gratisan confusion-point opener, Komik pengakuan-opener, Prompt cerita polos tanpa angka (semua sudah divonis atau ditutup sebelumnya).

## Hot topics (refresh 2026-12-17)

1. Agent paralel dan memori agent menguasai GitHub minggu ini. Snapshot 9-16 Des: stablyai/orca +19.879 star (total sekitar 187 ribu, agent IDE buat jalanin banyak coding agent dari langganan yang sudah dibayar), hindsightai/hindsight +8.856 (memori agent), mksglu/context-mode +5.826 (output tool disimpan lokal, konteks tidak penuh), DietrichGebert/ponytail +6.805 (skill bikin agent ngoding seperlunya), NousResearch/hermes-agent +3.788. Delapan dari empat belas slot leaderboard mingguan adalah tooling agent. Pain-nya konkret dan dekat ke pembaca Peka: agent lupa konteks, kuota habis, banyak agent barengan berantakan. Angle for Peka: SPILL pain memori 22 Des (eksperimen 2, kandidat Hindsight dan context-mode, belum ada di posted.log per 17 Des); Orca kandidat SPILL pain jalanin agent paralel, jangan diulang sebagai tanding X vs Y. Guardrails: angka star berubah tiap hari, ambil dari halaman repo resmi hari pakai; cek posted.log dan tambahkan repo ke tools.json sebelum posting; Orca memakai langganan Claude Code/Codex yang sudah dibayar, jangan klaim gratis penuh.

2. Agent yang menggerakkan komputer jadi gratis, tapi belum buat Indonesia. Gemini computer use di Mac gratis mulai 15 Des buat akun personal dewasa berbahasa Inggris di AS, India, Jepang, Korea (Indonesia tidak termasuk); OpenAI Skydive 14 Des menggerakkan aplikasi Mac lewat suara/teks; versi open source-nya langsung muncul (Opensky MIT buat Mac/Windows/Linux dengan model lokal Ollama, Freefall MIT 15 Des dengan dry-run bawaan). Ini taruhan akun dan keamanan langsung: agent melihat layar dan menjalankan aplikasi. Angle for Peka: HM peringatan ketersediaan ("gratis, tapi Indonesia belum kebagian, ini yang bisa dicoba sekarang") dengan langkah cek konkret, atau BLUEPRINT versi lokal open source (sudut gratis-lokal terkuat di pilar itu). Guardrails: jangan klaim tersedia di Indonesia tanpa verifikasi hari pakai; sebut risiko agent memegang layar dan file, jangan ajari mengakali batas wilayah; verifikasi lisensi dan syarat model lokalnya hari pakai.

3. Beasiswa dan pelatihan AI gratis Indonesia lagi ramai, tenggat akhir tahun dekat. Social search 17 Des: carousel AI Camp DBS Foundation x Dicoding 11 Des 3,1 ribu likes, webinar sosialisasi Kemenko PMK 16 Des 950 likes, programnya pelatihan AI gratis bersertifikat buat 80.000 murid SMK; Program Pijak IBM x Dicoding sudah tayang di Peka 16 Des (IG 4 likes, Threads gagal 429, belum tayang di Threads); Google AI Plus mahasiswa klaim terakhir 31 Des 2026, sisa 14 hari dari 17 Des, wajib metode bayar dan otomatis Rp75.000/bulan sesudah 12 bulan. Ini pola menang akun sendiri: nama besar + nilai konkret + syarat yang bikin orang cek status dirinya (Kiro Students 26 likes / 2.970 views). Angle for Peka: Gratisan Mahasiswa 24 Des eksperimen 3 (cek status diri H-7); Bansos AI Camp satu program per edisi bila lolos bar seleksi, syarat mentok dan jalan keluarnya di tengah caption. Guardrails: verifikasi tenggat dan syarat AI Camp di halaman resmi hari pakai (postingan sosial soal tenggatnya tidak kompak); jangan ulang Pijak dengan sudut sama, Threads-nya saja yang belum tayang.

4. Model open weight buat keputusan dan riset agent rilis beruntun. Perplexity Hydra 1 Flash 16 Des (open weight, lisensi MIT, dilatih koordinasi agent riset, klaim peringkat satu Legal Research Bench v2 dari Perplexity); NVIDIA Nemotron 3.5 Decision 15 Des (8,49 miliar parameter, bobot bisa diunduh, memberi probabilitas pilihan buat agent); DeepSeek V4.1-Flash-1214 14 Des (tool calling paralel, computer use, harga API tidak berubah menurut liputan). Angle for Peka: BLUEPRINT gratis-lokal (jalanin model keputusan kecil di laptop, langkah pertama konkret) atau Bandingin Model dengan angka terverifikasi, bukan HM pengumuman model. Guardrails: klaim benchmark dari vendor sendiri, labeli sebagai klaim; verifikasi lisensi, ukuran unduhan, dan kebutuhan perangkat hari pakai; topik abstrak tanpa taruhan jangan jadi HM (aturan review 6 Des).

5. Format question + story makin kuat di FYP, bahasa belajar mengalahkan bahasa AI. FYP 17 Des: TOP (n=22) question 36 persen, story 23 persen, day-counter 0 persen, rata-rata 41 kata; tag-watch 7 hari: #Belajar median 86 likes, #AI median 15, #Kuliah median 6, #Coding median 42. Postingan #AI teratas minggu ini adalah demo Astra yang bisa dicoba langsung di browser (3.867 likes), bukan pengumuman. Angle for Peka: tag penutup tetap #AI (kunci manual user 6 Nov), pinjam bahasa belajar/kuliah/semester di hook; utamakan demo dan langkah coba yang bisa dilakukan pembaca dalam hitungan menit dibanding berita rilis; Prompt cerita angka + waktu (eksperimen 1); caption root sekitar 40 kata, pertanyaan pilihan paksa tetap penutup. Guardrails: sampel TOP kecil dan top post yang sama bertahan berhari-hari, ini sinyal arah bukan hukum; jangan tiru topik politik kampus yang lagi viral, di luar niche dan rawan.

Carried, still true: V2EX hot 17 Des memuat keluhan Google AI Ultra $199 yang akunnya terkunci lima hari kemudian (64 balasan), pola peringatan akun/uang yang terbukti menang di akun sendiri, angle cek status akun dan jalur resmi saja, jangan ajari muterin TOS. Anthropic melaporkan sekitar 43.000 agent jalan bersamaan di platform internalnya Oktober lalu (latar abstrak, jangan jadi HM tanpa taruhan konkret). Claude for Outlook GA di semua paket berbayar 17 Des (kandidat Coba Dulu buat pekerja kantoran, verifikasi paket Indonesia hari pakai). Bansos infra developer terbukti jalan: Neon Postgres 14 Des Threads 8 likes / 423 views, Firebase Spark dan PostHog Threads-nya masih tertahan staged, jangan tayang ulang sudutnya sebelum yang tertahan jelas. Sudah tayang dan datar, jangan ulangi sudutnya: HM Gemini Live agent 15 Des (Threads 24 views), Bandingin Astra vs Fable 15 Des (Threads 27 views), HM Gemini Decision 2 16 Des (Threads 33 views), Komik Lyria 4 16 Des (Threads 37 views), Prompt #39 belum tayang IG/Threads sejak 14 Des.

Format note, update 17 Des: question dan story di TOP naik tiga hari beruntun (question 28 ke 42 ke 36 persen, story 24 ke 29 ke 23 persen pada 14-17 Des), day-counter tetap 0 persen. Di akun sendiri 14-16 Des: yang jalan adalah tawaran infra gratis (Neon 423 views) dan SPILL pain spesifik walau di bawah median (#54 171, #55 92 views); yang datar adalah berita model dan agent tanpa taruhan langsung (HM dan Bandingin 24-33 views Threads) dan Prompt tanpa waktu (61 views). Tiga eksperimen caption 14-16 Des tidak jalan sesuai desain, jadi eksperimen berikutnya pindah ke pemilihan topik. FB masih gate sejak 17 Nov, tidak ada postingan FB tayang 14-16 Des.

## Moments and calendar to ride this week

- 17 Des: trend watch refresh 08:15 (this file); Gratisan Mahasiswa 14:00 (AI Camp bila lolos bar seleksi dan terverifikasi resmi, atau Google AI Plus sisa 14 hari).
- 18 Des: Bandingin Model 10:30 (kandidat Hydra 1 Flash vs model riset lain, angka klaim vendor dilabeli); Prompt Harian 12:30; Tutorial Mirror 15:36; Coba Dulu 17:00.
- 19 Des: Tanya Jawab 17:00 (hanya pertanyaan nyata penonton).
- 20 Des: AI Pekan Ini 16:00; Sunday review 20:00 (menilai eksperimen 14-16 Des, ketiganya tidak jalan sesuai desain menurut cek 17 Des).
- 21 Des: Prompt Harian 12:30 (experiment 1 slot: cerita angka + waktu); Coba Dulu 17:00; SPILL 21:30.
- 22 Des: Bandingin Model 10:30; Tutorial Mirror 15:36; Tanya Jawab 17:00; SPILL 21:30 (experiment 2 slot: pain memori agent).
- 23 Des: Prompt Harian 12:30; Coba Dulu 17:00.
- 24 Des: Gratisan Mahasiswa 14:00 (experiment 3 slot: cek status diri H-7 Google AI Plus).
- 27 Des: Sunday review 20:00 (menilai eksperimen 21-24 Des).
- 31 Des 2026: tenggat klaim Google AI Plus mahasiswa (14 hari dari 17 Des).
- Ongoing locks: jualan di luar IG, Pancingan OFF, giveaway ON HOLD. FB gate sejak 17 Nov, belum ada postingan FB yang tayang sejak itu dan tidak ada retry membabi buta. No link in any post text on any platform; the edition link lives printed inside the visual as an admin-owned s.peka.ai.id shortlink, with one instruction sentence in the caption. Every new external link goes through s.peka.ai.id first; if shortening fails, STOP before posting. SPILL on Facebook stays one format per edition, default carousel. Threads tepat 1 hashtag #AI, tanpa em-dash/en-dash, tanpa perintah install di caption.

## Archive (experiments judged by Sunday review)

Judged Sun 2026-12-20 (weekly review, fresh CLI metrics 20 Dec ~20:00 WIB;
SPILL median Threads 7 likes / 400 views, IG 8; HM median IG 0,5,
Threads 0 / 27,5 views; FB resumed 17 Dec, 13 posts, median 7 views):

- SPILL "X vs Y" opener v1 (slot 14 Des, #54): VOID (formal). Baris 1
  tanpa " vs ", bukan tanding dua repo. Angka segar: Threads 6 likes /
  237 views, IG 18 likes. Tidak masuk playbook, variabel ditutup.
- Tanya Jawab "jawaban dulu" v1 (slot 15 Des): VOID (formal). Pembuka
  parafrase yang dilarang gate. Angka segar: Threads 2 likes / 43 views,
  IG 4 likes. Tidak masuk playbook, variabel ditutup.
- Coba Dulu "biaya + waktu di baris 1" v1 (slot 16 Des, LanguageTool):
  VOID (formal). Baris 1 tanpa angka waktu. Angka segar: Threads 0 likes /
  26 views, IG 2 likes. Tidak masuk playbook, variabel ditutup.
- Eksperimen 21-24 Des (Prompt cerita angka+waktu, SPILL pain memori,
  Gratisan Mahasiswa cek status H-7) belum tayang, dinilai 27 Des.

Checked 2026-12-17 (trend watch refresh, from posted.log + performance.log + caption files; formal verdict menunggu review Minggu 20 Des 20:00):

- SPILL "X vs Y" opener v1 (slot 14 Des 21:30, edisi #54 skill Claude, marker "exp: spill-x-vs-y-opener" TIDAK ADA di posted.log): TIDAK JALAN sesuai desain. Baris 1 caption-threads.txt yang tayang ("SPILL REPO #54: SKILL CLAUDE. Iklanmu jalan di Meta dan TikTok tapi auditnya masih manual? ...") tidak mengandung " vs " dan bukan tanding dua repo buat satu stack; gate grep baris 1 tidak diterapkan run. Angka (Threads 4 likes / 171 views, IG 7 likes snapshot, 17 likes 24j) tidak menguji hipotesis. Variabel caption-pattern ditutup sampai ada perubahan generator.
- Tanya Jawab "jawaban dulu" v1 (slot 15 Des 17:00, edisi dosen swasta Google AI Plus, marker TIDAK ADA di posted.log): TIDAK JALAN sesuai desain. Baris 1 caption yang tayang diawali "Kemarin ada yang nanya di Threads: ..." persis pembuka parafrase yang dilarang gate; jawaban baru muncul di kalimat kedua. Angka (Threads 2 likes / 30 views, IG 4 likes, 0 balasan penonton terverifikasi) tidak menguji hipotesis. Variabel ditutup.
- Coba Dulu "biaya + waktu di baris 1" v1 (slot 16 Des 17:00, edisi LanguageTool, marker TIDAK ADA di posted.log): TIDAK JALAN sesuai desain. Baris 1 memuat "gratis tanpa daftar" tapi tidak ada angka waktu ("menit"/"detik"); gate grep tidak diterapkan run. Angka (Threads 0 likes / 15 views, IG 1 like, 0 balasan penonton) tidak menguji hipotesis. Variabel ditutup.
- Pola berulang: tiga refresh beruntun eksperimen caption-pattern dengan gate tertulis di file ini tidak dijalankan run harian. Eksperimen 21-24 Des pindah ke pemilihan topik (Prompt tetap satu gate karena polanya sudah aturan terkunci).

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
