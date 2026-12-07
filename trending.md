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

## Experiments this week (refresh 2026-12-07)

Three experiments, one variable each. All three are CAPTION level on purpose: the last four refreshes lost every slot experiment that needed a NEW slide layout, because the generator aired the standard slide instead (Prompt before/after 13 Nov, SPILL comparison slide 13 Nov, HM try-it VOID three times), and the 16 Nov set lost both topic-locked designs the same way (see archive). Do NOT design an experiment that needs a slide the generator has never built, and do NOT design an experiment that needs one specific news topic to air. The run that airs an experiment MUST write its exp marker into its posted.log line the same day, with the exact theme that aired. If the aired theme differs from the design, the experiment is VOID, not a result, and the variable is not re-proposed. No experiment may break a locked rule: brand design, exactly 1 closing hashtag per tag-watch.md, no em-dash or en-dash, honest numbers only, fixed slots, no sales posts on IG, no link in any post text. This week is the first FULL week after the 6 Dec review. Judged by the Sunday review 13 Des 20:00.

1. SPILL "mulai dari mana" opener v2, WITH gate (slot Senin 7 Des 21:30, edisi #48, marker "exp: spill-mulai-dari-mana-v2"). VARIABLE: baris pertama caption adalah pertanyaan belajar-dari-nol pembaca yang menyebut stack ("Mau belajar [stack] dari nol, mulai dari mana?"), angka spesifik dari sumber resmi pindah ke baris kedua. Caption lain tetap pola #11 (repo paling kepakai + langkah pertama konkret + pertanyaan pilihan paksa). GATE (baru, wajib): run WAJIB grep baris 1 caption-threads.txt SEBELUM posting dan memastikan baris 1 diawali "Mau belajar" dan menyebut stack; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: v1 VOID 30 Nov karena baris 1 yang tayang pola #11 standar, bukan pertanyaan "mulai dari mana"; aturan arsip: jangan ajukan ulang tanpa gate. FYP masih mendukung: #Belajar top post 1 Des 2.945 likes ("pengen belajar Claude dan GitHub mulai darimana ya?") dan 6 Des 2.685 likes (belajar AI dari fundamental). HYPOTHESIS: Threads likes >= 11 dan views >= 241 (median SPILL minggu 30 Nov-6 Des). CONTROL: SPILL median Threads 11 likes / 241 views. Guardrail: baris 1 WAJIB menyebut stack konkret; angka spesifik tetap wajib ada di caption (aturan angka jujur). If the first line does not name the stack, mark VOID.

2. Tanya Jawab kutipan-asli v3, WITH gate (slot Selasa 8 Des 17:00, marker "exp: tanya-jawab-kutipan-asli-v3"). VARIABLE: caption root dibuka kutipan persis pertanyaan penonton, 1 kalimat, dalam tanda kutip, sebelum ringkasan jawaban. GATE (wajib): run WAJIB grep caption-threads.txt SEBELUM posting dan memastikan baris 1 diawali tanda kutip; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: v1 VOID 24 Nov (pembuka parafrase), v2 NOT RUN 1 Des (slot dibatalkan user, bukan variabelnya; edisi #02 5 Des tayang parafrase + kutip, tanpa marker). Variabel tetap belum teruji bersih. HYPOTHESIS: minimal 1 balasan penonton dan Threads views >= 212. CONTROL: Prompt Harian median Threads 212 views; Tanya Jawab #01 176 views, #02 134 views. Guardrail: kutipan harus kata-kata asli penanya (dari sumber pertanyaan nyata yang dipakai edisi itu); jangan karang kutipan. If the opener is a paraphrase instead of a quote, mark VOID.

3. Coba Dulu hasil-dulu v2, WITH gate (slot Rabu 9 Des 17:00, marker "exp: coba-dulu-hasil-dulu-v2"). VARIABLE: baris pertama caption adalah hasil mencoba ("Aku coba X, hasilnya Y dalam Z menit"), bukan pernyataan masalah. GATE (wajib): run WAJIB grep baris 1 caption-threads.txt SEBELUM posting dan memastikan pola "Aku coba ..., hasilnya ..."; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: v1 VOID 23 Nov (baris 1 yang tayang pernyataan masalah, hasil baru di paragraf kedua), tanpa marker exp. Variabel belum teruji. HYPOTHESIS: Threads views >= 105 dan minimal 1 balasan penonton. CONTROL: Coba Dulu 2 Des Threads 6 likes / 105 views. Guardrail: hasil Y dan waktu Z harus hasil coba beneran di run itu, bukan karangan; bila tool gagal dicoba, tandai VOID, jangan karang hasil. If the first line is a problem statement instead of a result, mark VOID.

NOT re-proposed: Gratisan Mahasiswa confusion-point opener (KALAH 6 Des, jangan buka caption dengan garpu confusion-point; garpu tetap di tengah/akhir). Komik pengakuan-opener (KALAH 6 Des). SPILL first-reply 5-minute challenge (VOID 19 Nov, butuh gate eksekusi balasan pertama; parkir).

## Hot topics (refresh 2026-12-07)

1. Gelombang blokir akun AI masih panas, sekarang ada panduan amannya. Peringatan razia Antigravity Peka 30 Nov meraih 24.704 views + 10 balasan penonton, terbesar minggu lalu di semua pilar; SPILL #45 hook pain-platform ("Antigravity kamu di Windows masih mentok proxy?") meraih Threads 99 likes / 2.868 views + IG 36 likes. Gelombang berlanjut: postingan FB 1 Des soal akun Antigravity tumbang ramai 62 komentar; reel IG Alkhaya 3 Des ("hindari banned Antigravity") menjelaskan Clause 6 Google per 30 Nov: yang dicabut hanya akses Antigravity, bukan Gmail/Drive, plus 3 tips aman (jalur resmi, sebut file spesifik, mode Agent-Assisted + cek /usage); V2EX terpanas minggu ini ada panduan "100% Claude anti-banned" (19 balasan) dan akun Google AI Ultra Turki kena banned (21 balasan). Angle for Peka: HM "cek status akunmu" dengan langkah cek konkret (cek /usage, cek akses di halaman resmi) + debat dua sisi "lindungi model atau lindungi pengguna?"; Tanya Jawab "Antigravity aman dipakai gimana?"; SPILL repo yang memecahkan pain di satu platform (pola menang #45). Guardrails: tekankan jalur resmi, JANGAN ajari cara muterin TOS; labeli angka sebagai klaim vendor; bedakan "akses Antigravity dicabut" vs "akun Google diblokir".

2. Gemini 4 Live + Live Translate: ngobrol lintas bahasa real-time. Google rilis 2 Des: time-to-first-audio 0,39 detik (dari di atas 1 detik), latensi terjemahan di bawah 2 detik, 70+ bahasa, 2.000+ suara, skor Tau Voice v2 79,6% (dari 65,1%); hadir di app Gemini, Search Live, Translate, Meet, dan mode suara Antigravity, menjelang kacamata pintar 10 Des. Angle for Peka: Coba Dulu "ngobrol sama bule pakai Live Translate, hasilnya?" dengan langkah coba konkret (buka app Gemini, nyalakan Live Translate, ucapkan satu kalimat); Bandingin Model Live vs voice biasa. Guardrails: HM 2 Des sudah tayang singkat soal ini (44 views, unlogged), jadi JANGAN ulang sebagai HM biasa, pakai sudut coba-dulu; verifikasi ketersediaan di Indonesia hari pakai.

3. Google AI Plus mahasiswa: klaim tinggal 24 hari, Rp1 itu verifikasi bukan harga. Top post #Gemini 6 Des: "dapat 400GB Google Drive and Gemini AI hanya dengan Rp. 1" (2.839 likes, @zi.mimzy5); tiga program resmi terbuka buat mahasiswa Indonesia per 27 Nov: Google AI Plus 12 bulan (klaim paling lambat 31 Des 2026, wajib metode bayar, auto Rp75.000/bulan sesudahnya), GitHub Copilot Student (gratis tanpa kartu), Copilot Chat akun kampus. Gratisan 5 Des GitHub Student Developer Pack meraih IG 16 likes, terbaik IG Gratisan minggu lalu. Angle for Peka: Gratisan Mahasiswa Kamis 10 Des "sisa 24 hari, klaim sekarang atau bayar Rp75.000/bulan tahun depan" + confusion-point SheerID di TENGAH/AKHIR caption (bukan pembuka, verdict KALAH 6 Des). Guardrails: Rp1 itu biaya verifikasi metode bayar, BUKAN harga paket; sebut tagihan otomatis Rp75.000/bulan dengan jujur; nama paket Indonesia = Google AI Plus, bukan AI Pro (AI Pro itu program AS).

4. ChatGPT Dots: agent yang kerja sendiri, kini buat Plus $20/bulan. OpenAI perluas Dots (agen proaktif) dari Pro ke Plus $20/bulan mulai 3 Des; V2EX 17 balasan soal ChatGPT Dot baru (koleksi video Douyin/Bilibili memicu diskusi Dot otomatis). Angle for Peka: HM debat dua sisi "agent yang kerja sendiri, bantu atau ngeri?" dengan langkah cek konkret (cek halaman Dots / coba satu tugas proaktif); Coba Dulu "kasih satu tugas ke Dots, dikerjain sampai mana?". Guardrails: verifikasi ketersediaan Dots di Indonesia hari pakai; jangan klaim gratis; bedakan Dots (agen proaktif ChatGPT) dari Dot (fitur koleksi video).

5. Belajar AI dari fundamental lagi naik + Obsidian buka konektor buat agent. #Belajar 6 Des: video Raymond Chin "Belajar AI" + ailene.learn ("diajarin dari fundamental") 2.685 likes; postingan LIST kegiatan worth it ketimbang doomscrolling 2.611 likes (format list menang di TOP); #AI 2.096 likes: Obsidian kini punya konektor resmi buat semua agent (akses shared knowledge base). Angle for Peka: Prompt Harian roadmap "belajar AI dari nol, langkah pertama apa?"; SPILL repo belajar / BLUEPRINT Obsidian + agent lokal (sudut gratis-lokal menang #03 Ollama 4.590 views). Guardrails: langkah harus gratis beneran; jangan janji jago dalam sehari; verifikasi repo/konektor di hari pakai.

Carried, still true and still not aired: Gemini gratis vs Pro, harga naik 1 Des ke $4/$20 (verifikasi harga hari pakai, jangan jadikan satu model pemenang mutlak). Dua agent AI debat, plus tombol mati agent (Control Room OpenAI itu buat job riset internal, labeli begitu). Gemini Decision 1 (11 Nov, model keputusan pertama Google, $0,10 per juta token input): kandidat HM singkat atau BLUEPRINT, verifikasi di halaman Google hari pakai. Claude Meetings, Sheets, Whiteboards, Data (beta, 10-11 Nov) plus konektor Adobe, Atlassian, Box; Businesses in ChatGPT (beta, 10 Nov); Claude for Manufacturing (12 Nov, 17 workflow skills); Claude Managed Agents self-hosted private beta (12 Nov). GitHub Copilot pensiunkan beberapa model Claude dan GPT (16 Nov): kandidat SPILL atau Prompt Harian praktis, verifikasi daftar model di changelog GitHub hari pakai. Agent AI yang jalan sendiri (California gugat OpenAI 17 Nov; ChatGPT Wallet AS saja; Perplexity Multiagent sampai 16 agent): kandidat HM debat dua sisi, verifikasi di sumber primer hari pakai, jangan klaim Wallet tersedia di Indonesia. Images 2.6 GIF (4 Nov, gratis di semua paket; dua kali VOID sebagai eksperimen karena topik tayang bukan Images 2.6, jadi jangan ajukan lagi sebagai eksperimen slot, tapi tetap layak jadi topik HM biasa bila ada slot kosong). The shared robots.txt token "__usage_ai-training" (Hot topic 5, 5 Nov refresh) is still a draft with staggered timelines and nobody honors it yet as of 3 Nov; keep for a future HM slot only if a concrete reader step exists, do not force it. Mistral Large 4 "Le Chonk" (1T parameter, open weights, klaim coding terkuat open-weight), Cursor Live Apps (deskripsi jadi app live dengan database), dan Google Canvas (sketsa tangan jadi app jalan) jadi kandidat SPILL atau BLUEPRINT; verifikasi repo dan angka di hari pakai. Meta Muse Ember 1.0 (9 Nov, model kecil buat subtask agent, $0,10 per juta token input) jadi latar, bukan topik utama. DeepSeek harness dan gelombang open-weight coding sudah dicover Komik Peka #02 yang tayang 22 Nov; jangan ulangi sebagai HM. Inkling 2 Mini (Thinking Machines, 26,4 miliar parameter, 3,4 miliar aktif, dirancang jalan di laptop): kandidat BLUEPRINT lanjutan sudut gratis-lokal, verifikasi kebutuhan minimum di hari pakai. Cognition/Devin valuasi $78 miliar (4 Des): abstrak, tanpa taruhan pembaca, jangan jadi HM. Klaim Riemann (20 Nov) masih belum ada verifikasi independen baru yang ditemukan 7 Des; sudut yang tersisa adalah verifikasi + lomba manusia vs AI, bukan klaimnya lagi, dan jangan sebut hadiah $1 juta seolah sudah dimenangkan. Enkripsi/post-quantum SUDAH tayang HM 6 Des (15 views, datar, jangan ulangi). Sora tutup SUDAH tayang AI Pekan Ini #04 6 Des (22 views, jangan ulangi). Codex Cloud kini bisa pakai browser + desktop di VM sendiri (30 Nov, Plus/Pro/Business): kandidat SPILL/BLUEPRINT, verifikasi di hari pakai.

Format note, still winning: checklist and self-score formats keep winning in the student wave (steps, checklists, boleh vs tidak-boleh, red flags vs green flags, this-or-that) because they give the reader a score or a side to pick. Format perbandingan dua kolom (X vs Y, sebelum vs sesudah) bergabung sebagai format menang, dibuktikan reel IPK 3 vs Cum Laude 2,8 ribu likes (11 Nov) dan reel benchmark HM Hydrogen 13 Nov (IG 23 likes / 1.817 views). Format LIST bernomor menang di TOP 6-7 Des (LIST kegiatan worth it ketimbang doomscrolling 2.611 likes, #Belajar): daftar 3-5 item yang bisa dihitung pembaca. Format TIER-LIST / ranking (S/A/B/C/D) menang di niche mahasiswa Indonesia (reel 3,3 ribu likes 11 Nov, FB reel 2,3 ribu likes); tapi Komik #03 tier-list skripsi 25 Nov lemah di Threads (40 views), jadi jangan ulangi sudut tier-list minggu ini. Format DAY-COUNTER ("DAY 1: ...") MATI di TOP (0% TOP 30 Nov, 0% juga 23-25 Nov, 0% 5-7 Des; top post #AI "DAY 1: Mecut AI" 3.445 likes masih bertahan tapi tidak naik). Story 14-19% di TOP 5-7 Des, question 0-6% di TOP (turun dari 27% 30 Nov): pertanyaan tetap PENUTUP pilihan paksa, bukan pembuka. TOP posts 5-7 Des rata-rata 35-39 kata dan 1,7-2,0 hashtag; caption root Peka tetap 30-40 kata + tepat 1 #AI (terkunci). Tag-watch 7 Des: #AI rata-rata likes 3.194 (n=8, max 22.690), #Mahasiswa 1.198 (n=4), #Belajar 953 (n=7); tag penutup tetap #AI karena kunci manual user 6 Nov (n<10 per tag, belum cukup buat ganti). Social search 7 Des: "gratis beneran" tetap kata kunci kepercayaan, penonton langsung mengecek klaim gratis di komentar (kasus Rp1 Google AI Plus dan kredit v0 $5 yang cepat habis), jadi klaim gratis di caption harus bisa dibuktikan di langkah coba. Copy the comparison and ranking structures inside the locked design system and the two-sided pick-a-side close where the playbook allows it. Do NOT turn a complaint thread into a claim about a vendor's pricing without an official source.

## Moments and calendar to ride this week

- 7 Des: trend watch refresh 08:15 (this file); Prompt Harian 12:30; Coba Dulu 17:00; SPILL 21:30 (experiment 1 slot).
- 8 Des: Bandingin Model 10:30; Tutorial Mirror 15:36; Tanya Jawab 17:00 (experiment 2 slot); SPILL 21:30.
- 9 Des: Prompt Harian 12:30; Coba Dulu 17:00 (experiment 3 slot); SPILL 21:30.
- 10 Des: Gratisan Mahasiswa 14:00; SPILL 21:30; kacamata pintar Gemini (terkait Gemini 4 Live) dijadwalkan 10 Des.
- 11 Des: Prompt Harian 12:30; Coba Dulu 17:00; BLUEPRINT 20:00; SPILL 21:30.
- 12 Des: Tanya Jawab 17:00; SPILL 21:30.
- 13 Des: AI Pekan Ini 16:00; Sunday review 20:00 (menilai eksperimen minggu ini).
- 17 Des: Gemini Gems deleted permanently.
- 31 Des 2026: Google AI Plus student claim deadline (24 hari dari 7 Des).
- Ongoing locks: jualan FROZEN, Pancingan OFF, giveaway ON HOLD. FB gate 403 hari ke-20 pada 6 Des, belum ada postingan FB seminggu ini. No link in any post text on any platform; the edition link lives printed inside the visual as an admin-owned s.peka.ai.id shortlink, with one instruction sentence in the caption. Every new external link goes through s.peka.ai.id first; if shortening fails, STOP before posting. SPILL on Facebook stays one format per edition, default carousel.

## Archive (experiments judged by Sunday review)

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
