# Bahan — Kaggle GPU Gratis (Bansos 2026-11-30)

Tawaran: Kaggle Notebooks — GPU T4 x2 + TPU gratis, kuota mingguan, tanpa kartu.
Riset segar 30 Nov 2026 (antrean Caffeine 23 Nov + Altare 25 Nov sudah habis;
rekomendasi subagent Google AI Plus DITOLAK: sudah tayang Gratisan AI 11 Nov
dan disimpan buat debut Gratisan Mahasiswa 3 Des).

## Verifikasi (dibaca langsung 30 Nov 2026)

Sumber resmi: https://www.kaggle.com/docs/notebooks (dibaca langsung, 644 baris)
- "Adding a free GPU" — GPU gratis, tambah lewat Settings > Accelerator > GPU.
  "Free GPU availability is limited: in busy times, you might be placed in a queue."
- "Adding a free TPU" — TPU v3-8 gratis (dokumen ini masih tulis v3-8; per
  panduan Nov 2026 TPU gratis saat ini v5e-8).
- Spesifikasi resmi (tabel Technical Specifications):
  - T4 x2 GPU: 2 Nvidia Tesla T4, 4 CPU cores, 29 GB RAM
  - 12 jam eksekusi sesi CPU/GPU, 9 jam TPU
  - 20 GB disk auto-saved (/kaggle/working); scratch di luar itu hilang pas sesi berakhir
  - Idle 20 menit, sesi interaktif berakhir (Save & Run All buat job panjang)
  - "We provide the hardware, you need only worry about the code."
- Colab Pro/Pro+ yang di-link ke Kaggle dapat 15/30 jam GPU ekstra per minggu
  (implikasi: ada kuota GPU gratis dasar).

Kuota mingguan 30 jam GPU (atau kadang lebih) + 20 jam TPU: dari halaman resmi
Kaggle efficient-gpu-usage ("The quota resets weekly and is 30 hours or
sometimes higher depending on demand and resources") — dikutip verbatim oleh
3 panduan independen Nov 2026 (fastero.com/blog/kaggle-gpu, dicek 20 Nov 2026
lewat CLI docs Kaggle; fastero.com/blog/kaggle-notebooks; medium.com
@hari12.nhk). Halaman itu sendiri 429 saat dibaca crawler 30 Nov, jadi angka
kuota ditulis persis sesuai kutipan resmi ("30 jam atau kadang lebih").

Verifikasi nomor HP: dokumen resmi di atas tidak menyebutnya; 3 panduan
independen Nov 2026 (fastero, howtogeek, medium) sama-sama menyatakan GPU +
internet butuh akun terverifikasi nomor HP. Ditulis sebagai langkah akun,
bukan klaim nilai.

## Fakta tayang

- Program: Kaggle Notebooks (milik Google)
- Nilai: GPU T4 x2 (2x NVIDIA T4 16 GB) gratis, ~30 jam/minggu, reset mingguan;
  TPU ~20 jam/minggu; sesi 12 jam; 20 GB disk tersimpan; dataset + model gratis
- Deadline: tanpa deadline, gratis selamanya (kuota mingguan berulang)
- Untuk: siapa aja, cukup akun Kaggle; mahasiswa + developer yang mau latihan AI
- Target shortlink: https://www.kaggle.com/docs/notebooks
- Kartu: tidak ada — seluruh platform notebook Kaggle gratis, tidak ada tier berbayar
  buat notebook (upgrade berbayar hanya via Google Cloud / Colab Pro linking)

## Catch (Wajib jujur)

- Kuota GPU dihitung selama sesi terbuka, bukan cuma saat kode jalan; idle 20 menit
  sesi berhenti
- Pas ramai bisa antre dulu sebelum dapat GPU
- T4 itu kartu lama (2018), bukan GPU terbaru; 4 CPU core bisa lambat buat load data
- File di luar /kaggle/working hilang saat sesi berakhir; cuma 20 GB yang tersimpan
- Kuota habis = nunggu reset minggu depan (atau sambung Colab Pro berbayar buat jam ekstra)

## Bar seleksi

LOLOS (a) gratis permanen, kuota mingguan berulang + (b) nama besar (Google/Kaggle).
Belum pernah tayang di Bansos; tidak bentrok pilar 30 Nov (HM gated, Prompt #35
produktivitas, Coba Dulu Squoosh, SPILL #41 Antigravity 21:30).
