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

## Experiments this week (refresh 2026-12-28, slot 29-31 Des, dinilai review 3 Jan 2027)

Three experiments, one variable each, scheduled 29-31 Des. The 25-28 Des set is checked below in Archive: Coba Dulu 25 Des and SPILL 26 Des did not run their designed topics, and Prompt Harian 28 Des 12:30 is still pending at this refresh (08:15 WIB), so its formal verdict waits for the Sunday review 3 Jan 2027. This set stays on TOPIC SELECTION, which the daily crons already control, and every run that airs an experiment MUST write its exp marker into its posted.log line the same day. If the aired topic differs from the design, the experiment is VOID, not a result, and the variable is not re-proposed. No experiment may break a locked rule: brand design, exactly 1 closing hashtag #AI, no em-dash or en-dash, honest numbers only, fixed slots, no sales posts on IG, no link in any post text, no install commands in captions.

1. Bandingin Model "biaya tugas harian, bukan skor" v1 (slot 29 Des 10:30, marker "exp: bandingin-biaya-tugas"). VARIABLE: pemilihan topik dan taruhan, yang dibandingkan adalah biaya kerja harian Kimi K3.2 Flash lawan Claude Sonnet 5.6, bukan skor benchmark. Baris 1 wajib taruhan uang tertulis: harga yang diumumkan Kimi 0,30 dolar input dan 1,20 dolar output per 1 juta token lawan Sonnet 5.6 di 2 dolar dan 10 dolar, plus tugas bernama yang layak pindah (ringkas dokumen panjang, draf awal, kerja bervolume tinggi) dan tugas yang tetap di model flagship. WHY: Bandingin skor tanpa taruhan datar dua edisi beruntun di Threads (47 dan 54 views, review 27 Des), sementara pain kuota dan biaya adalah pemicu terkuat di akun sendiri. HYPOTHESIS: Threads views >= 100, sekitar dua kali kontrol. CONTROL: Bandingin #07 47 views dan #08 54 views. Guardrail: harga Kimi adalah harga API yang diumumkan, API-nya belum buka untuk umum per 22 Des, jadi caveat itu wajib di tengah caption dan jangan klaim tokennya sudah bisa dibeli hari ini; verifikasi harga resmi kedua vendor hari pakai; konteks 1 juta token Kimi labeli klaim vendor.

2. Bansos "pilih jalur beasiswa sebelum tenggat segmen" v1 (slot 30 Des 20:00, marker "exp: bansos-pilih-jalur-tenggat"). VARIABLE: pemilihan topik, edisi ini membandingkan dua jalur beasiswa AI Dicoding yang tenggat segmennya beda, bukan mengulang pengumuman satu program. Beasiswa Pijak 2027 IBM x Dicoding tutup pendaftaran 31 Des 2026, jalur Intensif AI Camp DBS Foundation khusus murid SMK juga tutup 31 Des 2026, tapi Microlearning AI Camp masih buka sampai 31 Jan 2027. Baris 1 nama besar + nilai gratis + segmen spesifik, caveat kelayakan di tengah caption (kedua program mensyaratkan tidak sedang aktif beasiswa Dicoding lain), penutup pertanyaan pilih jalur dengan opsi eksplisit. WHY: carousel AI Camp Dicoding 24 Des meraih 1.200 likes di Instagram dan AI Camp edisi kita 17 Des meraih Threads 11 likes / 524 views, jadi nama besar plus cek segmen diri terbukti jalan; sudut pilih jalur plus tenggat segmen adalah sudut baru, bukan tayang ulang. HYPOTHESIS: Threads views >= 250. CONTROL: median Bansos review 27 Des 1 like / 54 views. Guardrail: verifikasi tenggat, syarat usia dan segmen, dan aturan satu beasiswa di halaman resmi Dicoding hari pakai; jangan janjikan peserta pasti lolos; bedakan tenggat SMK, tenggat Pijak, dan tenggat Microlearning, jangan dicampur jadi satu tanggal.

3. SPILL "tool coding tutup, pindah ke mana" v1 (slot 31 Des 21:30, marker "exp: spill-migrasi-tool-tutup"). VARIABLE: pemilihan topik, kelima repo edisi itu adalah jalan pindah atau penyelamat sesi buat pengguna tool coding yang tutup akhir tahun: Google Jules tutup 31 Des 2026 sesudah read-only sejak 11 Nov 2026, dan layanan hosted Cline berhenti dengan kredit bisa dipakai sampai 15 Jan 2027 sesudah timnya bergabung ke Replit. Hook baris 1 pain + platform + angka sesuai playbook, misalnya data sesi Jules yang hilang bila tidak diekspor hari ini. WHY: taruhannya akun dan kerjaan nyata dengan tenggat hari yang sama, pola cek status diri yang menang di akun sendiri (SPILL #61 kuota Antigravity Threads 71 likes / 1.896 views), dan ini variabel beda dari pain kuota monitor 26 Des yang tidak jalan. HYPOTHESIS: Threads likes >= 8 dan views >= 400. CONTROL: median SPILL review 27 Des 7,5 likes / 314,5 views. Guardrail: repo segar (cek posted.log, OpenClaw dikecualikan permanen), tambahkan ke tools.json sebelum posting, angka star dari halaman repo resmi hari pakai; bedakan ekstensi Cline sumber terbuka yang tetap ada lawan layanan hosted-nya yang berhenti; kode dan pull request Jules di GitHub tetap aman, yang hilang hanya data khusus Jules, dan ekspornya bisa memuat variabel lingkungan teks polos jadi beri peringatan jangan dibagikan.

NOT re-proposed: Coba Dulu impor memori Gemini (tidak jalan 25 Des, edisi tayang DeepL), SPILL pain kuota monitor lintas agent (tidak jalan 26 Des, edisi #66 tayang CV ATS), SPILL pain memori agent, Gratisan Mahasiswa cek status diri H-7, SPILL X vs Y opener, Tanya Jawab jawaban-dulu, Coba Dulu biaya + waktu baris 1, SPILL mulai-dari-mana, Tanya Jawab kutipan-asli, Coba Dulu hasil-dulu, Gratisan confusion-point opener, Komik pengakuan-opener, Prompt cerita polos tanpa angka (semua sudah divonis, tidak jalan, atau ditutup sebelumnya).

## Hot topics (refresh 2026-12-28)

1. Google AI Plus mahasiswa tenggatnya 31 Des, kontennya masih meledak di Indonesia. Hari ini 28 Des, klaim gratis 12 bulan senilai Rp900.000 itu tinggal hitungan hari. Social search 21-28 Des: reel mahasiswa soal tawaran ini meraih 3.000 likes pada 22 Des dan 2.300 likes pada 23 Des, carousel hitung mundur tayang 27 Des, dan reel "sisa 4 hari" juga tayang 27 Des. Syaratnya tetap: mahasiswa aktif usia 18+, akun Google pribadi, verifikasi SheerID, metode bayar valid, otomatis Rp75.000 per bulan sesudah masa gratis. Pola nama besar + syarat cek status diri terbukti menang di akun sendiri (Kiro Students Threads 26 likes / 2.970 views, AI Camp 11 likes / 524 views), tapi pembuka larangan terbukti kalah (Bansos ChatGPT Business pembuka skip-dulu cuma 1 like / 42 views). Angle for Peka: Gratisan Mahasiswa 31 Des 14.00 slot hari tenggat hanya bila sudutnya baru, misalnya titik gagal SheerID yang paling sering dan cara lewatinnya, atau yang bukan mahasiswa dapat apa. Guardrails: verifikasi tenggat dan syarat di halaman resmi Google hari pakai; verifikasi SheerID terikat ke akun yang dipakai dan tidak bisa dipindah; jangan janjikan semua mahasiswa lolos; jangan tayang ulang sudut pengumuman yang sama persis.

2. Tool coding tutup akhir tahun, data sesi bisa hilang. Google Jules read-only sejak 11 Nov 2026 dan tutup 31 Des 2026: kode, branch, dan pull request di GitHub tetap aman, tapi pengaturan, variabel lingkungan, tugas terjadwal, memori, dan riwayat sesi khusus Jules hilang bila tidak diekspor sebelum tutup. Di sisi lain tim Cline bergabung ke Replit, pendaftaran baru layanan hosted-nya tutup 16 Des, dan kredit Cline bisa dipakai atau diminta kembali sampai 15 Jan 2027, sementara ekstensi sumber terbukanya tetap ada. Ini taruhan akun dan kerjaan dengan langkah cek konkret hitungan menit, bukan berita model abstrak. Angle for Peka: SPILL 31 Des eksperimen 3 di atas; HM hanya bila bawa taruhan akun tertulis di baris 1-2 plus langkah ekspor konkret. Guardrails: verifikasi tenggat di pengumuman resmi Google dan Cline hari pakai; ekspor Jules bisa memuat variabel lingkungan teks polos, beri peringatan jangan dibagikan; jangan klaim data Jules pindah otomatis ke Antigravity.

3. Pain kuota coding agent makin ramai, repo pantau kuota bermunculan. Pencarian 28 Des menemukan sidekick-agent-hub (peta aktivitas, token, biaya, konteks, dan kuota Claude Code, Codex, Antigravity, OpenCode), ai-usage-monitor (bilah kuota tanpa bakar token buat Claude Code, Codex, Antigravity, dan provider lain), antigravity-context-viewer yang rilis v1.2.12 pada 27 Des, dan token-monitor yang melacak token, biaya, dan limit lintas 59+ tool. Pain-nya sama: kuota habis tanpa tahu sisa dan sesi panjang makin mahal. Di akun sendiri ini sudut SPILL terkuat dua minggu beruntun (#61 Threads 71 likes / 1.896 views, #65 IG 39 likes, #57 Threads 76 likes / 2.047 views). Angle for Peka: SPILL biasa di luar eksperimen boleh dahulukan repo pantau kuota atau konteks di stack bernama, hook baris 1 pain + platform + angka. Guardrails: cek posted.log dan tools.json dulu (keempat repo di atas belum ada di keduanya per 28 Des), angka star dari halaman repo resmi hari pakai, jangan anjurkan pindah akun buat mengakali limit, dan jangan jadikan ini eksperimen kuota monitor lagi karena variabel itu sudah ditutup.

4. Beasiswa AI Dicoding dua jalur, tenggat segmennya beda dan sama-sama mepet. AI Camp powered by DBS Foundation adalah beasiswa pelatihan AI 100% gratis bareng Dicoding: Microlearning buka 20 Nov 2026 sampai 31 Jan 2027, tapi pendaftaran Intensif khusus murid SMK tutup lebih awal 31 Des 2026, dan Intensif juga terbuka buat mahasiswa D3/D4/S1. Beasiswa Pijak 2027 IBM SkillsBuild x Dicoding tutup pendaftaran 31 Des 2026 dengan sasaran usia 18-34 yang tidak sedang pendidikan formal atau murid SMK dan mahasiswa vokasi aktif. Carousel AI Camp Dicoding 24 Des meraih 1.200 likes, dan edisi AI Camp kita 17 Des meraih Threads 11 likes / 524 views. Angle for Peka: Bansos 30 Des eksperimen 2 di atas, sudut pilih jalur. Guardrails: kedua program mensyaratkan tidak sedang aktif beasiswa Dicoding lain; verifikasi syarat dan tenggat resmi hari pakai; jangan campur tenggat SMK, Pijak, dan Microlearning jadi satu tanggal; jangan janjikan lolos seleksi.

5. Format cerita hasil bikin sesuatu lagi naik, bahasa kuliah dan belajar yang menang. FYP 28 Des TOP n=19: story 42 persen (naik dari 20 persen pada 24 Des), question 21 persen, day-counter 0 persen, rata-rata 35 kata, hashtag rata-rata 1,3. Tag-watch 7 hari: #Kuliah median 309,5 likes, #Belajar median 46 likes dengan max 3.947, #AI median 41,5 likes dengan max 3.477. Postingan teratasnya antara lain pertanyaan belajar otodidak (3.947 likes), game versi Jakarta dibikin 3 jam pakai AI (1.064 likes), dan foto Vespa yang sama beda 11 prompt (919 likes). Di akun sendiri polanya sejalan: Prompt cerita angka + waktu + tugas bernama menang parsial (#42 CV ATS Threads 205 views), tema ucapan musiman generik datar (0 likes / 12 views). Angle for Peka: baris 1 cerita atau pengakuan hasil terukur plus waktu, caption root sekitar 35 kata, pinjam bahasa kuliah dan belajar di hook, pertanyaan pilihan paksa tetap penutup. Guardrails: tag penutup tetap #AI terkunci; sampel TOP kecil dan postingan yang sama bertahan berhari-hari, sinyal arah bukan hukum; cerita harus pengalaman mencoba yang nyata, bukan cerita personal karangan.

Carried, still true: limit dobel Claude paket berbayar yang memenuhi syarat jalan sampai 4 Jan 2027 07.00 WIB, tapi sudut reset limit sekali pakai sudah hangus 25 Des dan ditutup, jangan ditawarkan lagi. Model murah Kimi K3.2 Flash konteks 1 juta token dengan harga API yang diumumkan 0,30 dan 1,20 dolar per 1 juta token, tapi API-nya belum buka untuk umum, jadi hanya layak dibahas dengan taruhan biaya tertulis plus caveat itu. Bansos infra developer terbukti jalan (Neon 13 likes / 1.095 views, WorkOS AuthKit 1 juta user tayang telat 27 Des). FB tayang lagi sejak 17 Des, SPILL tetap carousel di FB, story FB masih sering timeout dan jangan retry buta. Sudah tayang dan datar, jangan ulangi sudutnya: HM dan Bandingin skor benchmark tanpa taruhan uang, akun, kuota, atau kerjaan.

Format note, update 28 Des: story di TOP FYP naik ke 42 persen, tertinggi dalam sampel 24-28 Des, question 21 persen, day-counter tetap 0 persen. Di akun sendiri yang jalan tetap cek status diri, risiko habis, dan tugas bernama; yang datar tetap berita model dan tema musiman tanpa taruhan. Eksperimen 29-31 Des berbasis pemilihan topik, dinilai review 3 Jan 2027; eksperimen 25-28 Des juga dinilai review yang sama.

## Moments and calendar to ride this week

- 28 Des: trend watch refresh 08:15 (this file); Prompt Harian 12:30 (eksperimen 25-28 Des: audit langganan AI, masih pending saat refresh); Coba Dulu 17:00; Bansos 20:00; SPILL 21:30.
- 29 Des: Bandingin Model 10:30 (eksperimen 1: biaya tugas harian); Tanya Jawab 17:00 (hanya pertanyaan nyata); Bansos 20:00; SPILL 21:30.
- 30 Des: Prompt Harian 12:30 (tugas bernama, cerita angka + waktu); Coba Dulu 17:00; Bansos 20:00 (eksperimen 2: pilih jalur beasiswa); SPILL 21:30.
- 31 Des: tenggat klaim Google AI Plus mahasiswa, tenggat Pijak, tenggat Intensif AI Camp khusus SMK, dan Jules tutup; trend watch refresh 08:15; Gratisan Mahasiswa 14:00 hanya sudut baru; Bansos 20:00; SPILL 21:30 (eksperimen 3: tool coding tutup).
- 1 Jan 2027: Bandingin Model 10:30 dan Prompt Harian 12:30 hanya bila taruhan atau tugas bernama tertulis; jangan pakai tema ucapan musiman generik.
- 3 Jan 2027: AI Pekan Ini 16:00; Sunday review 20:00 (menilai eksperimen 25-28 Des dan 29-31 Des).
- 4 Jan 2027 07:00 WIB: limit dobel Claude berakhir; sudut reset limit sudah ditutup, jangan ditawarkan lagi.
- 15 Jan 2027: kredit layanan hosted Cline terakhir bisa dipakai.
- Ongoing locks: jualan di luar IG, Pancingan OFF, giveaway ON HOLD. FB tayang lagi sejak 17 Des tapi story FB sering timeout, jangan retry buta. No link in any post text on any platform; the edition link lives printed inside the visual as an admin-owned s.peka.ai.id shortlink, with one instruction sentence in the caption. Every new external link goes through s.peka.ai.id first; if shortening fails, STOP before posting. SPILL on Facebook stays one format per edition, default carousel. Threads tepat 1 hashtag #AI, tanpa em-dash/en-dash, tanpa perintah install di caption. Setiap edisi IG wajib share ke IG Story dan edisi FB Page wajib ke FB Page Story, soft-fail.

## Archive (experiments judged by Sunday review)

Checked 2026-12-28 (trend watch refresh, from posted.log + performance.log + learnings review 27 Des; formal verdict menunggu review Minggu 3 Jan 2027):

- Coba Dulu "pindah AI tanpa mulai dari nol" v1 (slot 25 Des 17:00, marker "exp: coba-dulu-impor-gemini" TIDAK ADA di posted.log): TIDAK JALAN sesuai desain. Edisi yang tayang DeepL terjemah abstrak skripsi (Threads 0 likes / 31 views, IG 1 like), bukan impor memori Gemini. Variabel tidak teruji dan tidak diajukan ulang.
- SPILL "pain kuota monitor lintas agent" v1 (slot 26 Des 21:30, edisi #66, marker TIDAK ADA di posted.log): TIDAK JALAN sesuai desain. Edisi yang tayang skill Claude CV ATS (Threads 1 like / 38 views, IG 4 likes), bukan lima repo pantau kuota. Variabel tidak teruji dan tidak diajukan ulang; SPILL 31 Des memakai variabel beda (migrasi tool yang tutup).
- Prompt Harian "audit langganan AI akhir tahun" v1 (slot 28 Des 12:30): BELUM TAYANG saat refresh ini (08:15 WIB), dinilai review 3 Jan 2027 bila tayang sesuai desain dan marker "exp: prompt-audit-langganan" ditulis di posted.log.

Judged Sun 2026-12-27 (weekly review, fresh CLI metrics 27 Dec ~20:00 WIB;
SPILL median Threads 7,5 likes / 314,5 views, IG 6; Prompt median Threads
0 / 59 views; Gratisan Antigravity 8/948; komentar IG 0 di 32 edisi):

- Prompt Harian "cerita angka + waktu" v1 (slot 21 Des, #42 CV ATS):
  MENANG parsial. Jalan sesuai desain, Threads 3 likes / 205 views,
  terbaik pilar minggu ini dan di atas median 0/59, nyaris target 212;
  tapi pola sama di #43 (0/59) dan #44 (0/12) datar. Yang dipromosikan
  ke playbook: cerita angka+waktu + tugas bernama (CV/karier, kuliah),
  bukan polanya sendirian.
- SPILL "pain memori agent" v1 (slot 22 Des, #62): VOID. Tidak jalan,
  edisi tayang skill Claude Office (IG 6, Threads/FB tidak ditemukan
  live). Variabel tidak teruji, tidak diajukan ulang.
- Gratisan Mahasiswa "cek status diri H-7" v1 (slot 24 Des): VOID.
  Tidak jalan, edisi tayang Autodesk Education (IG 3, FB 2 views,
  Threads tidak tayang), bukan Google AI Plus H-7. Variabel tidak
  teruji, tidak diajukan ulang.
- Catatan interim eksperimen 25-28 Des (verdict formal 3 Jan 2027):
  Coba Dulu 25 Des tayang DeepL abstrak (Threads 0/31, IG 1), bukan
  impor Gemini; SPILL 26 Des #66 tayang CV ATS (Threads 1/38, IG 4),
  bukan kuota monitor. Keduanya tidak menguji hipotesisnya.

Checked 2026-12-24 (trend watch refresh, from posted.log + caption files; formal verdict menunggu review Minggu 27 Des 20:00):

- Prompt Harian "cerita angka + waktu" v1 (slot 21 Des 12:30, edisi #42 karier, marker "exp: prompt-cerita-angka-waktu" TIDAK ADA di posted.log): JALAN sesuai desain. Kalimat pertama caption-threads.txt yang tayang memuat hasil terukur dan waktu ("keluar ringkasan 2 kalimat dan 9 bullet CV dalam waktu di bawah 1 menit"). Marker exp tidak ditulis run, dicatat apa adanya; angka dinilai review 27 Des.
- SPILL "pain memori agent" v1 (slot 22 Des 21:30, edisi #62, marker TIDAK ADA di posted.log): TIDAK JALAN. Edisi yang tayang skill Claude Office (GenOffice, file .docx dan .xlsx), bukan lima repo pain memori, konteks, atau kuota. Variabel tidak teruji dan tidak diajukan ulang; eksperimen SPILL 26 Des memakai variabel beda (alat pantau kuota).
- Gratisan Mahasiswa "cek status diri H-7" v1 (slot 24 Des 14:00): BELUM TAYANG saat refresh ini (08:15 WIB), dinilai review 27 Des bila tayang sesuai desain dan marker ditulis.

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
