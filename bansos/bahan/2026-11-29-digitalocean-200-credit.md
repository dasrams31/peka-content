# Bahan terverifikasi: DigitalOcean Free Trial, kredit $200, 60 hari

Sumber resmi dibaca langsung 29 Nov 2026:
- https://try.digitalocean.com/cloud/ (halaman penawaran trial, generic landing)
- https://try.digitalocean.com/deploy-laravel/ (halaman penawaran trial, FAQ lengkap)
- https://www.digitalocean.com/pricing/droplets (harga Droplet, dibaca via hasil pencarian resmi)

## Fakta terverifikasi

- Program: DigitalOcean Free Trial buat pelanggan baru.
- Nilai: kredit $200, berlaku 60 hari sejak daftar.
- Syarat lolos: pelanggan baru yang belum pernah jadi pelanggan berbayar DigitalOcean dan belum pernah daftar Free Trial sebelumnya; butuh kartu kredit yang valid.
- Cara daftar: buka try.digitalocean.com/cloud, daftar pakai email, GitHub, atau Google, lalu verifikasi kartu.
- Selama trial: tidak ada tagihan sama sekali, tidak ada auto-charge. Kartu dipakai buat verifikasi identitas dan cegah penipuan. DigitalOcean bisa mengirim temporary pre-authorization ke bank, langsung dilepas oleh DigitalOcean tapi bisa butuh beberapa hari sampai hilang dari rekening koran bank.
- Kredit bisa dipakai buat semua layanan infrastruktur DigitalOcean, contohnya semua paket Droplet, Spaces Object Storage, Block Storage, dan Load Balancer.
- Gambaran harga (halaman pricing resmi): Droplet Basic paling kecil 512 MiB / 1 vCPU / 10 GB SSD / 500 GB transfer = $4/bulan; 1 GiB = $6/bulan; 2 GiB / 1 vCPU = $12/bulan; 2 GiB / 2 vCPU = $18/bulan; 4 GiB / 2 vCPU = $24/bulan.
- Pembayaran yang diterima: Visa, Mastercard, American Express, Discover, PayPal, dan Google Pay (dengan kartu terkait).

## Catch yang WAJIB disebut

- Butuh kartu pas daftar (cuma verifikasi identitas, tidak ditagih selama trial; pre-authorization sementara langsung dilepas).
- Kredit $200 harus dipakai dalam 60 hari; sisa yang tidak terpakai hangus.
- Kalau pemakaian lewat $200 selama 60 hari, selisihnya (overage) langsung ditagih ke kartu.
- Setelah 60 hari, server/layanan yang masih aktif ditagih harga normal. Hapus resource yang tidak dipakai sebelum masa trial habis kalau tidak mau ditagih.
- Hanya satu trial per orang: yang sudah pernah jadi pelanggan berbayar atau sudah pernah ikut trial tidak bisa daftar lagi.

## Bar seleksi

- LOLOS (a): trial gratis dengan durasi jelas 60 hari, di atas minimal 1 bulan.
- LOLOS (b): nilai $200 dari nama besar (DigitalOcean).
- Belum pernah tayang di Bansos (cek posted.log 29 Nov 2026: tidak ada DigitalOcean).
- Tidak bentrok dengan pilar 29 Nov (AI Pekan Ini Gemini Notebook, Kabar Harian seniman IG, SPILL #40 OpenCode, Coba Dulu + Tutorial Agent tidak bertopik cloud).

## Shortlink

- Target resmi: https://try.digitalocean.com/cloud/
- Kode dibuat langsung di DB shortlink sebagai admin (user_id 1), 6 karakter unik, verifikasi redirect 307.
