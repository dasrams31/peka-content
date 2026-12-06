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

## Experiments this week (refresh 2026-11-30)

Three experiments, one variable each. All three are CAPTION level on purpose: the last four refreshes lost every slot experiment that needed a NEW slide layout, because the generator aired the standard slide instead (Prompt before/after 13 Nov, SPILL comparison slide 13 Nov, HM try-it VOID three times), and the 16 Nov set lost both topic-locked designs the same way (see archive). Do NOT design an experiment that needs a slide the generator has never built, and do NOT design an experiment that needs one specific news topic to air. The run that airs an experiment MUST write its exp marker into its posted.log line the same day, with the exact theme that aired. If the aired theme differs from the design, the experiment is VOID, not a result, and the variable is not re-proposed. No experiment may break a locked rule: brand design, exactly 1 closing hashtag per tag-watch.md, no em-dash or en-dash, honest numbers only, fixed slots, no sales posts on IG, no link in any post text. This week is the first FULL week after libur (30 Nov - 6 Des). Judged by the Sunday review 6 Des 20:00, together with the three 23 Nov experiments (see archive, checked 30 Nov).

1. SPILL "mulai dari mana" opener (slot Senin 30 Nov 21:30, edisi #41, marker "exp: spill-mulai-dari-mana"). VARIABLE: baris pertama caption adalah pertanyaan belajar-dari-nol pembaca yang menyebut stack ("Mau belajar [stack] dari nol, mulai dari mana?"), angka spesifik dari sumber resmi pindah ke baris kedua. Caption lain tetap pola #11 (repo paling kepakai + langkah pertama konkret + pertanyaan pilihan paksa). WHY: FYP 30 Nov: #Belajar top post @ipootre "pengen belajar Claude dan GitHub mulai darimana ya?" 2.945 likes; #Belajar rata-rata likes 590 (n=5), tag teratas minggu ini; question 27% di TOP 30 Nov, naik dari 17% 23 Nov. SPILL adalah pilar terkuat, jadi variabel diuji di sini. HYPOTHESIS: Threads likes >= 10 dan views >= 282 (target median SPILL). CONTROL: SPILL median Threads 10 likes / 282 views. Guardrail: baris 1 WAJIB menyebut stack konkret; angka spesifik tetap wajib ada di caption (aturan angka jujur). If the first line does not name the stack, mark VOID.

2. Tanya Jawab kutipan-asli v2, dengan gate eksekusi (slot Selasa 1 Des 17:00, marker "exp: tanya-jawab-kutipan-asli-v2"). VARIABLE: sama seperti 24 Nov (caption root dibuka kutipan persis pertanyaan penonton, 1 kalimat, dalam tanda kutip, sebelum ringkasan jawaban), tapi kali ini dengan GATE: run WAJIB grep caption-threads.txt SEBELUM posting dan memastikan baris 1 diawali tanda kutip; bila tidak, tulis ulang atau tandai VOID sebelum tayang. WHY: variabel 24 Nov VOID karena pembuka yang tayang parafrase, bukan kutipan; aturan arsip: jangan ajukan ulang tanpa gate eksekusi. Tanya Jawab #01 sudah 176 views, dekat dengan kontrol 212, jadi variabel ini layak diuji bersih. HYPOTHESIS: minimal 1 balasan penonton dan Threads views >= 212. CONTROL: Prompt Harian median Threads 212 views; Tanya Jawab #01 176 views. Guardrail: kutipan harus kata-kata asli penanya (dari sumber pertanyaan nyata yang dipakai edisi itu); jangan karang kutipan. If the opener is a paraphrase instead of a quote, mark VOID.

3. Gratisan Mahasiswa confusion-point opener (slot Kamis 3 Des 14:00, debut seri, marker "exp: gratisan-mahasiswa-confusion-opener"). VARIABLE: baris pertama caption adalah garpu pengalaman soal titik gagal yang paling sering terjadi ("Udah verifikasi atau mentok di langkah berapa?") sebelum nama tawaran, bukan sesudah isi. Caption lain tetap standar Gratisan (segmen mahasiswa + harga perpanjang jujur + satu pertanyaan pilihan paksa). WHY: confusion-point + garpu pengalaman terbukti menarik balasan penonton asli (Gratisan 7 Nov, 11 Nov), tapi selama ini ditaruh di tengah/akhir caption; debut seri mahasiswa adalah slot bersih untuk menguji apakah menaruhnya di baris pertama mengangkat balasan tanpa mengorbankan reach. HYPOTHESIS: minimal 1 balasan penonton dan Threads views >= 562 (target pilar Gratisan). CONTROL: Gratisan median Threads 562 views. Guardrail: titik gagal harus titik gagal nyata yang terverifikasi dari tawaran itu (mis. SheerID), bukan karangan; tawaran tetap dipilih dari segmen mahasiswa + nama besar + tawaran besar dulu.

NOT re-proposed: Coba Dulu hasil-dulu (VOID 23 Nov, baris pertama yang tayang pernyataan masalah, bukan hasil; tanpa marker exp; lihat arsip). Variabel parkir minggu ini; ajukan ulang hanya dengan gate yang sama seperti eksperimen 2 (grep baris 1 caption-threads.txt sebelum posting, pola "Aku coba X, hasilnya Y dalam Z menit"). SPILL first-reply 5-minute challenge tetap parkir (VOID 19 Nov, butuh gate eksekusi yang sama).

## Hot topics (refresh 2026-11-30)

1. Claude blokir massal, Tim Sweeney ikut kena. Anthropic klaim pertahanan barunya memangkas pencurian reasoning 90-99%, puluhan ribu akun dibanned (sering dalam 2 jam sejak kampanye terdeteksi), dan Usage Policy baru 12 Nov melarang distilasi. 25 Nov CEO Epic Games Tim Sweeney menulis di X bahwa Claude memblokir kerja teori himpunannya dengan tuduhan distilasi, posting dilihat 510 ribu+ kali; Anthropic belum menjawab publik per 25 Nov. V2EX terpanas: 49 balasan membela Anthropic ("blokir sampai merah, tapi jujur tidak salah dia") + 36 balasan soal Claude minta KYC habis bayar. Angle for Peka: HM debat dua sisi "Claude blokir puluhan ribu akun, kamu tim lindungi model atau tim pengguna kena imbas?" + SATU langkah coba konkret (cek Usage Policy / cek status akun di halaman resmi). Guardrails: labeli semua angka sebagai klaim Anthropic; kasus Sweeney adalah klaimnya, bukan vonis; classifier Anthropic sendiri mengakui salah tandai di bawah 0,1% kasus.

2. Gemini gratis vs berbayar, dan harga naik 1 Des. V2EX nomor 1 minggu ini (54 balasan): "Gemini gratis udah bagus, kenapa masih bayar Pro?" + 29 balasan "beli tahunan Google AI Pro worth it?". Besok 1 Des: Gemini 4 Carbon naik $2/$10 ke $4/$20, dan Claude Sonnet 4.5 pensiun 30 Nov (pengganti Sonnet 5.5); tiga kelompok model pensiun antara 30 Nov - 11 Des. Angle for Peka: Bandingin Model "Gemini gratis vs Pro, mana yang cukup buat kamu?" atau HM "harga naik besok, pindah atau bertahan?" dengan pertanyaan pilihan paksa. Guardrails: verifikasi harga di hari pakai (harga Black Friday beda tiap region); jangan jadikan satu model pemenang mutlak.

3. Belajar Claude + GitHub dari nol, gratis. FYP 30 Nov: #Belajar top post @ipootre "pengen belajar Claude dan GitHub mulai darimana ya?" 2.945 likes; #Belajar rata-rata likes 590 (n=5), tag teratas minggu ini; Threads 25 Nov: jalur belajar Claude gratis dari nol 1K likes; IG reel "Fable 5.2 gratis via v0" 5K likes / 2,2K komentar, tapi komentar ramai meragukan karena kredit $5 cepat habis. Angle for Peka: SPILL repo belajar / Prompt Harian roadmap "belajar Claude + GitHub dari nol" / Coba Dulu "bangun repo pertama pakai Claude". Guardrails: langkah harus nyata dan gratis beneran; jangan klaim "gratis" untuk tawaran yang cuma kredit tipis (komentar penonton langsung mengecek ini); jangan janji jago dalam sehari.

4. Dua agent AI debat, plus tombol mati agent. V2EX 31 balasan: "pakai agy dan codex CLI, gimana satu pertanyaan biar dua-duanya diskusi?" (bolak-balik paste capek). OpenAI umumkan Control Room, kill switch 35 detik buat agent internal. Claude Meetings beta (Claude ikut meeting). Angle for Peka: Coba Dulu "dua agent debat, hasilnya?" dengan langkah coba konkret; SPILL repo orkestrasi multi-agent. Guardrails: verifikasi repo/tool di hari pakai; Control Room itu buat job riset internal OpenAI, labeli begitu, jangan klaim tersedia buat semua pengguna.

5. Gelombang skripsi + workshop 5 Des. Workshop gratis "Skripsi 1 Bulan Kelar Pakai AI?" 5 Des (100 pendaftar pertama, Educativa x KelasRiset); Gratisan Mahasiswa debut 3 Des 14:00; Google AI Plus mahasiswa klaim sampai 31 Des (31 hari lagi dari 30 Nov). Komik #03 tier-list skripsi tayang 25 Nov (Threads 40 views, lemah, jangan ulangi sudut tier-list minggu ini). Angle for Peka: Gratisan Mahasiswa debut + Prompt Harian checklist skripsi. Guardrails: framing kejujuran akademik tetap (AI itu asisten, bukan penulis skripsi); sebut batasan gratis tiap tool; jangan janji "skripsi selesai 1 hari".

Carried, still true and still not aired: Anthropic IPO sudah tayang sebagai HM 19 + 22 Nov (datar, jangan ulangi sudut IPO). Klaim Riemann (20 Nov) masih belum ada verifikasi independen baru yang ditemukan 30 Nov; sudut yang tersisa adalah verifikasi + lomba manusia vs AI, bukan klaimnya lagi, dan jangan sebut hadiah $1 juta seolah sudah dimenangkan. Gemini Decision 1 (11 Nov, model keputusan pertama Google, $0,10 per juta token input, sampai 1.000 pertanyaan per request): kandidat HM singkat atau BLUEPRINT, verifikasi di halaman Google hari pakai. Claude Meetings, Sheets, Whiteboards, Data (beta, 10-11 Nov) plus konektor Adobe, Atlassian, Box; Businesses in ChatGPT (beta, 10 Nov); Claude for Manufacturing (12 Nov, 17 workflow skills); Claude Managed Agents self-hosted private beta (12 Nov). GitHub Copilot pensiunkan beberapa model Claude dan GPT (16 Nov): kandidat SPILL atau Prompt Harian praktis, verifikasi daftar model di changelog GitHub hari pakai. Agent AI yang jalan sendiri (California gugat OpenAI 17 Nov; ChatGPT Wallet AS saja; Perplexity Multiagent sampai 16 agent): kandidat HM debat dua sisi, verifikasi di sumber primer hari pakai, jangan klaim Wallet tersedia di Indonesia. Images 2.6 GIF (4 Nov, gratis di semua paket; dua kali VOID sebagai eksperimen karena topik tayang bukan Images 2.6, jadi jangan ajukan lagi sebagai eksperimen slot, tapi tetap layak jadi topik HM biasa bila ada slot kosong). The shared robots.txt token "__usage_ai-training" (Hot topic 5, 5 Nov refresh) is still a draft with staggered timelines and nobody honors it yet as of 3 Nov; keep for a future HM slot only if a concrete reader step exists, do not force it. Mistral Large 4 "Le Chonk" (1T parameter, open weights, klaim coding terkuat open-weight), Cursor Live Apps (deskripsi jadi app live dengan database), dan Google Canvas (sketsa tangan jadi app jalan) jadi kandidat SPILL atau BLUEPRINT; verifikasi repo dan angka di hari pakai. Meta Muse Ember 1.0 (9 Nov, model kecil buat subtask agent, $0,10 per juta token input) jadi latar, bukan topik utama. DeepSeek harness dan gelombang open-weight coding sudah dicover Komik Peka #02 yang tayang 22 Nov; jangan ulangi sebagai HM. Inkling 2 Mini (Thinking Machines, 26,4 miliar parameter, 3,4 miliar aktif, dirancang jalan di laptop): kandidat BLUEPRINT lanjutan sudut gratis-lokal, slot 4 Des; verifikasi kebutuhan minimum di hari pakai. Gemini 4 Carbon harga intro berakhir 30 Nov, pindah ke topik 2 di atas.

Format note, still winning: checklist and self-score formats keep winning in the student wave (steps, checklists, boleh vs tidak-boleh, red flags vs green flags, this-or-that) because they give the reader a score or a side to pick. Format perbandingan dua kolom (X vs Y, sebelum vs sesudah) bergabung sebagai format menang, dibuktikan reel IPK 3 vs Cum Laude 2,8 ribu likes (11 Nov) dan reel benchmark HM Hydrogen 13 Nov (IG 23 likes / 1.817 views). Format TIER-LIST / ranking (S/A/B/C/D) menang di niche mahasiswa Indonesia (reel 3,3 ribu likes 11 Nov, FB reel 2,3 ribu likes); tapi Komik #03 tier-list skripsi 25 Nov lemah di Threads (40 views), jadi jangan ulangi sudut tier-list minggu ini. Format DAY-COUNTER ("DAY 1: ...") MATI di TOP (0% TOP 30 Nov, 0% juga 23-25 Nov; top post #AI "DAY 1: Mecut AI" 3.445 likes masih bertahan tapi tidak naik). Story dan question imbang di TOP 30 Nov (keduanya 27%; question naik dari 17% 23 Nov, didorong pertanyaan "mulai dari mana" 2.945 likes). TOP posts 30 Nov rata-rata 30 kata dan 0,8 hashtag. Tag-watch 30 Nov: #Belajar rata-rata likes 590 (n=5, max 2.945), #Coding 298, #Teknologi 219; tag penutup tetap #AI karena kunci manual user 6 Nov (n<10 per tag, belum cukup buat ganti). Social search 30 Nov: "gratis beneran" adalah kata kunci kepercayaan, penonton langsung mengecek klaim gratis di komentar (kasus ebook Claude yang link-nya menagih Rp5.000 dan kredit v0 $5 yang cepat habis), jadi klaim gratis di caption harus bisa dibuktikan di langkah coba. Copy the comparison and ranking structures inside the locked design system and the two-sided pick-a-side close where the playbook allows it. Do NOT turn a complaint thread into a claim about a vendor's pricing without an official source.

## Moments and calendar to ride this week

- 30 Nov: trend watch refresh 08:15 (this file); libur berakhir 06:00, semua cron normal lagi; Kiro Pro: hari terakhir batalkan trial sebelum tagihan $20 pertama 1 Des; Gemini 4 Carbon harga intro berakhir ($2/$10 naik ke $4/$20 1 Des); Claude Sonnet 4.5 pensiun (pengganti Sonnet 5.5). Prompt Harian 12:30; Coba Dulu 17:00; SPILL 21:30 (experiment 1 slot).
- 1 Des: Bandingin Model 10:30; Tutorial Mirror 15:36; Tanya Jawab 17:00 (experiment 2 slot); SPILL 21:30.
- 2 Des: Prompt Harian 12:30; Coba Dulu 17:00; SPILL 21:30.
- 3 Des: Gratisan Mahasiswa debut 14:00 (experiment 3 slot); SPILL 21:30.
- 4 Des: Prompt Harian 12:30; Coba Dulu 17:00; BLUEPRINT 20:00; SPILL 21:30.
- 5 Des: workshop skripsi gratis (Educativa x KelasRiset, 100 pendaftar pertama); Tanya Jawab 17:00; SPILL 21:30.
- 6 Des: AI Pekan Ini 16:00; Sunday review 20:00 (menilai eksperimen minggu ini + tiga eksperimen 23 Nov).
- 17 Des: Gemini Gems deleted permanently.
- 31 Des 2026: Google AI Plus student claim deadline (31 hari dari 30 Nov).
- Ongoing locks: jualan FROZEN, Pancingan OFF, giveaway ON HOLD. HM Threads freeze SUDAH DICABUT 19 Nov 2026 (perintah user 'hm juga boleh'); HM tayang normal ke Threads sejak 20 Nov - bukan lock lagi, jangan masukkan ke daftar lock. No link in any post text on any platform; the edition link lives printed inside the visual as an admin-owned s.peka.ai.id shortlink, with one instruction sentence in the caption. Every new external link goes through s.peka.ai.id first; if shortening fails, STOP before posting. SPILL on Facebook stays one format per edition, default carousel.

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
