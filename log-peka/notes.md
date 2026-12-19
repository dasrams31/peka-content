# LOG PEKA — dated observations

Appended by every LOG PEKA edition run. Facts only: what changed, what
the numbers showed, where the number came from. Never invent metrics.

## 2026-10-31

- Aturan TANPA LINK DI TEKS POSTINGAN dikunci ~17:06 WIB, diperluas
  17:19 WIB ke semua platform (Threads, IG, FB, TikTok), slide maupun
  reels. Link edisi dicetak di visual; caption membawa satu kalimat
  instruksi. Playbook + 5 template reel + generator + cron diperbarui
  sore itu juga.
- Data 31 Okt KOTOR buat menilai eksperimen: caption root HM kosong
  (file caption di /tmp hilang saat service restart) + Threads 429
  memblokir balasan rantai HM dan carousel Gratisan AI. Views katalog
  tidak terekspos di read-back Threads.
- Tayang 31 Okt: katalog Peka perdana (~14:25-14:37 WIB, Threads
  carousel + IG/FB reels + IG Story), Prompt #09, HM + Gratisan AI
  (IG/FB reels + blog, Threads kena 429), bansos ChatGPT OSS 19:36,
  BLUEPRINT Cindy 20:00 (5 slide + reel halaman repo), SPILL #11
  HERMES 21:30.
- Aturan view 1-3 dikunci malam 31 Okt (perintah user "Boleh 1-4"):
  caption mandiri, pertanyaan pilihan paksa, rantai maks 5 + balas
  komentar. Berlaku semua cron konten mulai edisi berikutnya.
- Seri LOG PEKA dibuat 31 Okt malam. Edisi perdana: Sabtu 7 Nov 2026
  16:00 WIB = Hari ke-7 eksperimen ini (hari penuh pertama 1 Nov).

- Edisi #01 tayang TELAT 18:03-18:19 WIB (re-run dari chat atas perintah user "boleh"). Threads carousel 4 slide + rantai 3 balasan, IG/FB reel 15 dtk. Penyebab telat: kartu approval run cron 16:10 habis waktu (timed out 16:36), bukan konten. Series 1->2.

## 2026-11-14 — Edisi #02, Hari ke-14 (hari terakhir) eksperimen #1 "Tanpa link di teks postingan"

- Verdict eksperimen #1 sudah tercatat di learnings.md 1 Nov 2026: LANJUT. Aturan tanpa-link jadi aturan permanen, bukan lagi eksperimen. experiment.json baru diperbarui hari ini: status "running" sejak 31 Okt ternyata basi, verdict sudah ada tapi state tidak ikut berubah.
- 3 angka kunci (semua dari performance.log snapshot 22:30 + live read 14 Nov 16:00 WIB):
  1. Median Threads views 14 edisi bersih tanpa-link 8-13 Nov: 156 views (rentang 43-1.295). Baseline pra-eksperimen 28-30 Okt: SPILL #10 21 views, Prompt #07 24 views. Median naik sekitar 7x dari titik terendah.
  2. Gratisan AI 11 Nov (Google AI Plus, exp renewal-price): Threads 1.295 views, 7 likes, 1 komentar, 1 repost. Edisi tanpa-link terkuat minggu ini di luar SPILL #11 (4.149 views).
  3. SPILL #24 live read 14 Nov 16:00: 19 likes di Threads, naik dari 5 likes saat snapshot 22:44 13 Nov. Views tidak terekspos di read-back (no_data di performance.log). IG SPILL #21: 92 likes di snapshot 24 jam, naik dari 4 likes awal.
- Perbandingan vs baseline: tidak ada lagi edisi bersih tanpa-link di bawah 43 views minggu ini; sebelum eksperimen, dua edisi beruntun mentok di 21-24 views. Views pulih dan bertahan selama 2 minggu.
- Temuan:
  1. Tanpa-link itu lantai, bukan mesin. Semua edisi minggu ini tanpa-link, tapi hasilnya menyebar dari 43 views (Prompt #20) sampai 1.295 views (Gratisan 11 Nov). Yang membedakan tetap kekuatan tawaran + pola caption #11 (repo paling kepakai + langkah pertama konkret).
  2. HM masih bisa ramai di Threads meski freeze: HM Hydrogen 13 Nov lolos ke Threads (padahal freeze 7 Nov-7 Des) dan meraih 301 views + 5 komentar, di atas median minggu ini. Sinyal topik model baru masih kuat, tapi kebocoran freeze-nya perlu ditutup.
  3. Rantai distribusi masih bocor di gate: SPILL #22 FB reel ditolak 11 Nov 21:49 dan belum tayang ulang; SPILL #23 nyangkut di approval gate sejak 21:33 12 Nov; SPILL #24 IG/FB/blog belum tayang per 22:44 13 Nov. Aturannya jalan, eksekusinya yang sering putus.
- LOG PEKA #01 sendiri: tidak ditemukan di read-back Threads live 14 Nov 16:00 (count 0), sama seperti laporan 7 Nov (tidak ditemukan di daftar instagram-cli, snapshot awal 0 like). Metrik edisi #01 tetap belum terukur.
- Pergantian eksperimen: eksperimen #2 "Format perbandingan dua kolom (X vs Y / sebelum vs sesudah) di caption + slide 1" dikunci 14 Nov, mulai 15 Nov, verdict di review Minggu 22 Nov 20:00. Hipotesis: format perbandingan mengangkat median Threads views Prompt di atas 103 (median 9-13 Nov) dan likes SPILL di atas 5 (median snapshot 9-13 Nov). Gate: pilot slot 13 Nov (Prompt before/after + SPILL comparison slide) dinilai review Minggu 15 Nov 20:00; bila keduanya KALAH atau VOID, eksperimen #2 dibatalkan sebelum edisi pertamanya dan diganti topik lain dari trending.md. Edisi LOG PEKA berikutnya (21 Nov) = Hari ke-7 eksperimen #2.

## 2026-11-21 — Edisi #03, Hari ke-7 eksperimen #2 "Format perbandingan dua kolom (X vs Y / sebelum vs sesudah) di caption + slide 1"

- Status: eksperimen masih "running" di experiment.json; verdict baru jatuh di review Minggu 22 Nov 20:00. Edisi ini TIDAK memberi verdict, hanya mencatat hari ke-7.
- 3 angka kunci (semua dari performance.log snapshot 22:30 + live read threads-cli 21 Nov 16:00 WIB):
  1. Median Threads views Prompt Harian 15-20 Nov: 212 views (edisi terukur: #25 247, #27 177, #29 408, #30 71; #26 tidak tercatat di performance.log, #28 tidak tayang karena jeda Threads 18-19 Nov). Baseline median 9-13 Nov: 103 views.
  2. Likes SPILL Threads: median snapshot 22:30 edisi #27-#30 = 8 likes (#27 8, #28 8, #29 13, #30 8); SPILL #31 live read 21 Nov 16:00 naik ke 27 likes (dari 2 likes saat snapshot 22:30 20 Nov, baru 16 menit tayang) + 3 repost. Baseline median snapshot 9-13 Nov: 5 likes. Views SPILL tidak terekspos di read-back.
  3. Variabel perbandingan: 0 dari 13 edisi Prompt (#25-#31) + SPILL (#26-#31) 15-21 Nov yang membawanya. posted.log 15-21 Nov tanpa satu pun marker exp perbandingan; caption Threads ketujuh Prompt terverifikasi memakai pembuka cerita standar, keenam SPILL memakai pola #11 standar; grep caption tidak menemukan struktur sebelum/sesudah atau dua kolom.
- Perbandingan vs baseline: angka minggu ini di atas baseline di kedua pilar (views Prompt 212 vs 103, likes SPILL 8 vs 5, SPILL #31 live 27 likes), TAPI kenaikan ini tidak boleh dibaca sebagai bukti format perbandingan, karena formatnya tidak pernah tayang. Penjelasan yang lebih jujur: aturan yang sudah menang (pembuka cerita Prompt 8 Nov, pola #11 + hook stack SPILL 15 Nov) yang bekerja.
- Temuan:
  1. Eksperimen #2 TIDAK TERUJI sampai hari ke-7. Pilot 13 Nov sudah TIDAK JALAN sesuai desain (Prompt #23 dan SPILL #24, arsip review 15 Nov), dan minggu 15-21 Nov mengulang pola yang sama: generator mengeluarkan format standar, bukan slide + caption perbandingan. Gate di experiment.json (batalkan bila pilot KALAH atau VOID) tidak ditegakkan di review 15 Nov, eksperimen jalan tanpa variabel yang teruji.
  2. Angka minggu ini tetap naik tanpa variabel, jadi review 22 Nov berisiko salah baca bila hanya membandingkan median. Verdict yang jujur untuk eksperimen #2 adalah TIDAK TERUJI, bukan MENANG atau KALAH; bila mau diuji sungguhan, generator perbandingan harus dibangun dan diverifikasi dulu sebelum tayang, atau topik diganti dari trending.md.
  3. Data minggu ini kotor di dua tempat: FB gate 403 sejak 17 Nov (0 postingan FB 18-21 Nov; Prompt #30, HM 20 Nov, SPILL #31 semua gagal atau unknown di FB) dan jeda Threads 18-19 Nov (Prompt #28 tidak tayang sama sekali). Sisi terang: eksperimen lain di luar #2 justru jalan, Gratisan JetBrains 21 Nov 14:00 tayang dengan caption gratis vs Pro sesuai desain (marker exp: gratisan-free-vs-paid di posted.log, caption terverifikasi live: 4 likes / 4 repost saat live read 16:00, views belum terukur karena tidak terekspos read-back). Itu bukti eksperimen level caption bisa jalan bila variabelnya tidak butuh slide baru.
- LOG PEKA #02 sendiri: tetap belum terukur (edisi internal, tidak diposting; sesuai perintah user, tidak ada metrik postingan untuk edisi internal).

## 2026-12-05 — Edisi #04, Hari ke-21 eksperimen #2 "Format perbandingan dua kolom (X vs Y / sebelum vs sesudah) di caption + slide 1"

- Status: eksperimen masih "running" di experiment.json; verdict_due review Minggu 22 Nov 20:00 SUDAH LEWAT 13 hari tanpa verdict tercatat di learnings.md maupun notes.md. Review 22 Nov menilai restruktur + verdict Gratisan free-vs-paid, tapi tidak mencatat verdict eksperimen #2; review 29 Nov tidak jalan karena libur. Penilaian jatuh ke review Minggu 6 Des 20:00. Edisi ini TIDAK memberi verdict, hanya mencatat hari ke-21. Status TIDAK diubah ke "decided" karena tidak ada verdict yang tercatat.
- 3 angka kunci (performance.log snapshot 22:30 + live read threads-cli 5 Des 16:00-16:15 WIB):
  1. Median Threads views Prompt Harian 22 Nov-5 Des: 20 views (edisi terukur: #33 11 views snapshot 25 Nov, #35 29 views live 5 Des; #32 tidak tayang di Threads, #34 libur blog-only, slot 2 + 4 Des hilang karena blokir scheduler). Baseline median 9-13 Nov: 103 views; minggu lalu (15-20 Nov): 212 views. Catatan: #35 root-nya tayang TANPA caption (caption hidup di balasan), jadi angka ini bukan ukuran caption yang sehat.
  2. Likes SPILL Threads: median 9 likes dari 6 edisi terukur (#33 5 likes snapshot 187 views, #34 7 likes snapshot, #41 18 likes live 330 views, #42 11 likes live 135 views, #44 2 likes live 235 views, #45 92 likes live 2.619 views). Baseline median snapshot 9-13 Nov: 5 likes; minggu lalu: 8 likes. Median naik tipis, tapi sebarannya ekstrem (2 sampai 92) dan satu edisi (#45) yang mengangkat median.
  3. Variabel perbandingan: 0 dari 9 edisi Prompt (#33, #35) + SPILL (#33, #34, #35, #41, #42, #44, #45) yang tayang di Threads 22 Nov-5 Des yang membawanya. Grep posted.log tanpa satu pun marker exp perbandingan; caption live terverifikasi standar (Prompt #33 pembuka cerita, #35 root tanpa caption; SPILL #41/#42/#44/#45 pola #11 + hook stack-spesifik, tanpa struktur sebelum/sesudah atau dua kolom). Bandingin Model #02 (27 Nov) memang berformat perbandingan (Opus 5.5 vs Fable 5.1), tapi tayang blog-only saat libur tanpa metrik sosial, jadi bukan bukti eksperimen #2.
- Perbandingan vs baseline: angka SPILL di atas baseline (median likes 9 vs 5) dan Prompt jauh di bawah baseline (median views 20 vs 103), TAPI keduanya tidak boleh dibaca sebagai bukti format perbandingan, karena formatnya tidak pernah tayang. Kenaikan SPILL hampir seluruhnya dari satu ledakan (#45), dan Prompt hanya punya n=2 yang salah satunya rusak.
- Temuan:
  1. Eksperimen #2 TIDAK TERUJI sampai hari ke-21, dan verdict-nya sudah lewat jatuh tempo 13 hari. Ini kegagalan eksekusi yang sama seperti yang dicatat edisi #03: generator mengeluarkan format standar, bukan slide + caption perbandingan, di semua 9 edisi yang tayang. Bila review 6 Des mau menilai jujur, verdictnya TIDAK TERUJI; bila mau diuji sungguhan, generator perbandingan harus dibangun dan diverifikasi dulu sebelum tayang, atau topik diganti dari trending.md.
  2. Data jendela ini kotor di empat tempat sekaligus: libur 26-29 Nov (4 hari blog-only, 0 metrik sosial), blokir scheduler 1-4 Des (Prompt 2 + 4 Des hilang; laporan harian 22:30 tidak jalan 3-4 Des sehingga SPILL #42/#44/#45 tanpa snapshot sama sekali), FB gate 403 hari ke-19 (0 postingan FB sejak 17 Nov), dan Prompt #35 root tanpa caption. Dari 20 slot Prompt + SPILL di jendela ini, hanya 9 yang tayang di Threads dan 8 yang punya angka.
  3. Di luar eksperimen #2, tiga eksperimen trending 30 Nov: (a) SPILL "mulai dari mana" #41 VOID, marker exp ada di posted.log tapi caption yang tayang hook standar pola #11 tanpa baris pertanyaan belajar-dari-nol; angka live-nya (330 views, 18 likes, 8 repost) TIDAK menguji hipotesis; (b) Tanya Jawab kutipan-asli v2 TIDAK TAYANG, slot 1 Des dibatalkan user ("ini gausah"), blog dihapus ke 404; (c) Gratisan Mahasiswa confusion-opener JALAN sesuai desain (baris 1 garpu "Udah verifikasi atau mentok di langkah berapa?" terverifikasi live) tapi hipotesis GAGAL: 184 views, 0 likes, 0 balasan penonton vs target min 1 balasan + 562 views. Sisi terang: SPILL #45 meledak (2.619 views, 92 likes, 27 shares, 11 follows, 2.511 views dari non-follower), terbesar sejak SPILL #21, dengan hook stack-spesifik (Antigravity di Windows mentok proxy), bukti pola #11 + hook stack tetap mesinnya. Verdict formal ketiga eksperimen ini menunggu review Minggu 6 Des 20:00.
- LOG PEKA #03 sendiri: tetap belum terukur (edisi internal, tidak diposting; sesuai perintah user, tidak ada metrik postingan untuk edisi internal).

## 2026-12-12 — Edisi #05, Hari ke-28 eksperimen #2 "Format perbandingan dua kolom (X vs Y / sebelum vs sesudah) di caption + slide 1"

- Status: eksperimen masih "running" di experiment.json; verdict_due review Minggu 22 Nov 20:00 sudah lewat 20 hari tanpa verdict tercatat di learnings.md maupun notes.md. Review 6 Des menilai SPILL pain-platform, peringatan razia, dan HM abstrak, tapi lagi-lagi tidak mencatat verdict eksperimen #2. Penilaian berikutnya jatuh ke review Minggu 13 Des 20:00. Edisi ini tidak memberi verdict, hanya mencatat hari ke-28. Status tidak diubah ke "decided" karena tidak ada verdict yang tercatat.
- 3 angka kunci (performance.log snapshot harian 6-11 Des, tanpa live read tambahan):
  1. Median Threads views Prompt Harian 6-12 Des: 20 views (edisi terukur: #36 20 views, #37 10 views dengan root tanpa caption, #38 82 views). Baseline median 9-13 Nov: 103 views. Jendela lalu (22 Nov-5 Des): 20 views. Prompt masih jauh di bawah baseline, dan satu dari tiga edisi lagi-lagi rusak di root.
  2. Likes SPILL Threads: median 2 likes dari 5 edisi terukur (#47 6 likes / 28 views, #48 2 / 76, #49 1 / 27, #50 2 / 28, #51 9 / 234). Baseline median snapshot 9-13 Nov: 5 likes. Jendela lalu: median 9 likes, tapi itu diangkat satu ledakan #45. Minggu ini SPILL Threads dingin, walau IG-nya tetap hidup (#47 naik ke 39 likes 24 jam, #49 ke 42, #50 ke 30).
  3. Variabel perbandingan: 0 dari 8 edisi Prompt (#36, #37, #38) + SPILL (#47-#51) yang tayang di Threads 6-12 Des yang membawanya. posted.log tanpa marker exp perbandingan; baris 1 caption terverifikasi standar semua (Prompt pembuka cerita, SPILL pola #11 + hook stack), tanpa struktur sebelum/sesudah atau dua kolom.
- Perbandingan vs baseline: kedua pilar di bawah baseline minggu ini (Prompt views 20 vs 103, SPILL likes 2 vs 5), tapi angka ini tidak boleh dibaca sebagai bukti format perbandingan gagal, karena formatnya tidak pernah tayang. Yang terukur minggu ini cuma format standar yang lagi dingin di Threads.
- Temuan:
  1. Eksperimen #2 tidak teruji sampai hari ke-28, dan verdict-nya sudah lewat jatuh tempo 20 hari. Polanya sama persis dari hari ke-7: generator mengeluarkan format standar, bukan slide + caption perbandingan, di semua 8 edisi minggu ini. Kalau review 13 Des mau jujur, verdictnya tetap TIDAK TERUJI.
  2. Penerusnya sudah disiapkan dengan cara yang lebih masuk akal: trending.md 10 Des menjadwalkan SPILL "X vs Y" opener v1 di slot 14 Des 21:30, level caption saja, dengan gate grep baris 1 wajib mengandung " vs " + stack sebelum posting. Itu pengakuan bahwa versi slide dua kolom tidak pernah bisa dibangun generator. Kalau gate itu benar-benar dijalankan, ini uji perbandingan pertama yang beneran tayang.
  3. Data minggu ini masih kotor: FB gate 403 hari ke-26 pada 11 Des (0 postingan FB sejak 17 Nov), Prompt #37 root tanpa caption lagi, dan SPILL #48/#49 telat tayang berjam-jam karena macet di gate approval. Sisi terang: IG SPILL tetap kuat di 24 jam (39, 42, 30 likes) walau Threads-nya dingin, jadi masalahnya distribusi Threads minggu ini, bukan topiknya.
- LOG PEKA #04 sendiri: tetap belum terukur (edisi internal, tidak diposting; sesuai perintah user, tidak ada metrik postingan untuk edisi internal).

## 2026-12-19 — Edisi #06, Hari ke-35 eksperimen #2 "Format perbandingan dua kolom (X vs Y / sebelum vs sesudah) di caption + slide 1"

- Status: eksperimen masih "running" di experiment.json; verdict_due review Minggu 22 Nov 20:00 sudah lewat 27 hari tanpa verdict tercatat di learnings.md maupun notes.md. Review 13 Des menilai SPILL pain-platform, Gratisan cek status diri, dan Prompt cerita angka, tapi lagi-lagi tidak mencatat verdict eksperimen #2. Penilaian berikutnya jatuh ke review Minggu 20 Des 20:00. Edisi ini tidak memberi verdict, hanya mencatat hari ke-35. Status tidak diubah ke "decided" karena tidak ada verdict yang tercatat.
- 3 angka kunci (performance.log snapshot harian 13-18 Des, tanpa live read tambahan):
  1. Threads views Prompt Harian 13-19 Des: cuma 1 edisi terukur, #40 61 views / 0 likes (16 Des). #39 (14 Des) tidak tayang di Threads dan IG (timeout lalu HTTP 500, terverifikasi live kosong), #41 (18 Des) tidak tayang di Threads (gate timeout 900 dtk). Baseline median 9-13 Nov: 103 views. Jendela lalu (6-12 Des): median 20 views. Satu-satunya angka minggu ini di atas jendela lalu, tapi masih di bawah baseline, dan n=1 itu bukan median yang bisa dipegang.
  2. Likes SPILL Threads: median 4 likes dari 5 edisi terukur (#53 3 / 80 views, #54 4 / 171, #55 5 / 92, #57 11 / 261, #58 1 / 186 snapshot sekitar 1 jam sesudah tayang; #56 belum tayang di Threads). Baseline median snapshot 9-13 Nov: 5 likes. Jendela lalu: median 2 likes. Naik dari minggu lalu, masih tipis di bawah baseline. IG-nya lagi-lagi beda arah: #53 naik ke 50 likes 24 jam, #57 ke 31, #54 ke 17.
  3. Variabel perbandingan: 0 dari 6 edisi yang tayang di Threads minggu ini (Prompt #40 + SPILL #53, #54, #55, #57, #58) yang membawanya. posted.log tanpa marker exp perbandingan; baris 1 caption terverifikasi standar semua (Prompt pembuka cerita angka, SPILL pola #11 + hook pain stack), tanpa struktur sebelum/sesudah atau dua kolom. Penerusnya pun sudah ditutup: SPILL "X vs Y" opener yang dijadwalkan 14 Des (#54) tidak jalan sesuai desain, baris 1 tidak mengandung " vs ", dan trending.md 17 Des menutup variabel caption-pattern sampai ada perubahan generator yang menegakkan gate.
- Perbandingan vs baseline: kedua pilar masih di bawah baseline (Prompt 61 views n=1 vs 103, SPILL likes median 4 vs 5), tapi angka ini tidak boleh dibaca sebagai bukti format perbandingan gagal, karena formatnya tidak pernah tayang, minggu ini pun tidak.
- Temuan:
  1. Eksperimen #2 tidak teruji sampai hari ke-35, dan verdict-nya sudah lewat jatuh tempo 27 hari. Ini bukan lagi soal generator slide dua kolom yang tidak pernah dibangun: versi ringannya yang cuma level caption (X vs Y opener 14 Des) juga tidak jalan, dan tiga refresh beruntun eksperimen caption-pattern dengan gate tertulis di trending.md diabaikan run harian. Kalau review 20 Des mau jujur, verdictnya tetap TIDAK TERUJI, dan eksperimen berikutnya sudah pindah ke pemilihan topik (Prompt cerita angka + waktu 21 Des, SPILL pain memori 22 Des, Gratisan cek status diri 24 Des) karena variabel itu yang benar-benar dikendalikan run harian.
  2. Prompt Harian minggu ini praktis lumpuh di Threads: dari 3 slot, cuma 1 yang tayang dan terukur (#40, 61 views). Dua lainnya gagal di gate dan upload (#39 HTTP 500, #41 gate timeout), bukan di isi. Jadi angka Prompt minggu ini mengukur keandalan pipa posting, bukan kekuatan caption.
  3. SPILL tetap hidup di IG walau Threads-nya tipis: #53 50 likes 24 jam dan #57 31 likes, sementara Threads edisi yang sama cuma 3 dan 11 likes. Pola yang sama seperti minggu lalu, masalahnya distribusi Threads, bukan topiknya. Sisi lain: FB mulai tayang lagi di beberapa edisi minggu ini (#58 carousel FB live 18 Des) sesudah gate 403 sejak 17 Nov, tapi itu di luar eksperimen ini.
- LOG PEKA #05 sendiri: tetap belum terukur (edisi internal, tidak diposting; sesuai perintah user, tidak ada metrik postingan untuk edisi internal).
