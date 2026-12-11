# GitHub Codespaces Gratis 60 Jam per Bulan — bahan terverifikasi

- **Edisi tayang:** 11 Des 2026 20:00 WIB, slug `github-codespaces-gratis-60-jam-per-bulan`
- **Sumber resmi dibaca live 11 Des 2026 ~20:03 WIB:** https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-codespaces/about-billing-for-github-codespaces (tabel kuota gratis + aturan blokir) + https://docs.github.com/en/codespaces/customizing-your-codespace/setting-your-timeout-period-for-github-codespaces (idle timeout 30 menit default, umur maks 12 jam). Target shortlink: https://github.com/codespaces (cek curl 11 Des: 200 sesudah redirect ke halaman login, wajar karena Codespaces butuh login GitHub).
- **Kandidat:** pilihan 1 dari tawaran ke user 11 Des 16:57 WIB (vs Cloudflare free tier sebagai pilihan 2); user belum menjawab sampai 20:00 WIB, cron riset sendiri dan memilih Codespaces sesuai catatan memory ("bila tidak dijawab, cron riset sendiri seperti biasa"). Cloudflare tetap tersedia buat run berikutnya.

## Fakta terverifikasi (halaman resmi GitHub)
- Akun GitHub Free personal: kuota gratis 15 GB-month storage + 120 core-hours compute per bulan, reset penuh tiap awal siklus tagihan (tabel resmi di halaman billing Codespaces).
- Mesin 2-core punya pengali (multiplier) 2, jadi 120 core-hours = 60 jam per bulan di mesin 2-core; 4-core pengali 4 = 30 jam per bulan.
- Kalau akun tidak punya kartu tersimpan, pemakaian DIBLOKIR begitu kuota habis (bukan ditagih). Lanjut lagi setelah kuota reset bulan depan, atau ekspor perubahan ke branch.
- Storage dihitung per jam selama codespace ADA (walau sedang berhenti), terakumulasi sepanjang bulan, reset ke nol tiap siklus.
- Idle timeout default 30 menit: codespace berhenti sendiri setelah 30 menit tanpa aktivitas. Umur maks satu codespace 12 jam, apa pun pengaturan timeout-nya.
- Compute tetap terhitung selama codespace aktif, walau tidak dipakai; kalau kartu tersimpan dan kuota terlampaui, mesin 2-core ditagih $0,18 per jam.
- Kuota gratis HANYA buat akun personal GitHub; paket organisasi dan enterprise tidak dapat kuota gratis.
- Tanpa deadline: ini free tier tetap yang reset tiap bulan, bukan promo berbatas waktu.

## Catch yang WAJIB disebut
- Bukan unlimited: 120 core-hours per bulan, habis ya diblokir sampai reset bulan depan kalau tanpa kartu.
- Storage tetap terhitung walau codespace berhenti (dihitung per jam selama codespace ada), jatah cuma 15 GB-month.
- Idle 30 menit, codespace berhenti sendiri; umur maks 12 jam per codespace.
- Kalau simpan kartu dan lewati kuota, ditagih $0,18 per jam mesin 2-core, jadi jangan simpan kartu kalau cuma mau yang gratis.
- Hanya akun personal GitHub Free; akun organisasi/enterprise tidak dapat kuota gratis.

## Yang TIDAK dipakai (tidak terverifikasi / jangan diklaim)
- JANGAN sebut "tanpa kartu kredit" sebagai syarat klaim: halaman billing tidak menyatakan kartu tidak dibutuhkan buat daftar; yang terverifikasi adalah pemakaian diblokir (bukan ditagih) bila tidak ada kartu tersimpan. Daftar GitHub sendiri gratis tanpa kartu, tapi itu bukan klaim dari halaman Codespaces.
- JANGAN sebut angka hemat per bulan sebagai "nilai" paket (mis. 60 jam x $0,18 = $10,80): itu hitungan sendiri, bukan nilai resmi.
- JANGAN klaim semua repo bisa dibuka sebagai codespace tanpa batas: repo milik managed user account tidak bisa (dok resmi), dan kebijakan organisasi bisa membatasi.
- JANGAN sebut region/lokasi server codespace: halaman billing tidak mencantumkan daftar region.

## Bar seleksi
- LOLOS (a): gratis berulang tiap bulan (120 core-hours + 15 GB-month, reset tiap siklus) + (b) nama besar (GitHub). Bukan ulangan: grep codespaces = 0 di bansos/posted.log, posted.log, dan bansos.json (33 entri). Tidak bentrok dengan pilar 11 Des (HM = Gemini, Bandingin #04, Prompt #38, Katalog #10, Coba Dulu #08 = AudioTools vocal remover).
