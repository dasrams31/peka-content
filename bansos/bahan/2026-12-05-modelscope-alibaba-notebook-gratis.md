# Bahan Bansos — ModelScope (Alibaba) Notebook Gratis: CPU 8 vCPU + 32GB RAM Jangka Panjang + GPU A10 36 Jam

Sumber bahan: user (Dipa-kun), 5 Des 2026 12:11 WIB (slot Bansos 20:00).
Slot: Bansos 5 Des 2026 20:00 (keputusan user 5 Des 15:51, pilihan 1: ModelScope malam ini, AWS besok).
Status: TERVERIFIKASI DI HALAMAN RESMI — siap bangun. Halaman resmi
modelscope.cn/docs/notebook/intro dibaca live 5 Des 2026 12:12 WIB
("Notebook介绍 · 文档中心"). Bukan ulangan: Alibaba Cloud / ModelScope
BELUM PERNAH tayang di Bansos (27 edisi arsip bansos.peka.ai.id dicek 5 Des
— tidak ada judul Alibaba/ModelScope; yang mirip cuma VPS Oracle/Altare,
beda produk).

## Fakta terverifikasi — halaman resmi modelscope.cn/docs/notebook/intro
(dibaca live 5 Des 2026 12:12 WIB)

- CPU Notebook: 8 vCPU + RAM 32GB, "长期使用" (pemakaian jangka panjang,
  bukan trial berbatas jam). Tabel fitur: "CPU核数及内存 — 8核32G".
- GPU: 8 vCPU + RAM 32GB + VRAM 24GB, kuota gratis 36 jam SEKALI buat akun
  baru ("免费初始算力资源" / "免费初始额度"); halaman tidak bilang
  berulang tiap bulan. Halaman resmi TIDAK menyebut model GPU-nya
  (A10 cuma dari tulisan pihak ketiga) — edisi tulis "GPU 24GB" saja.
- Sesi maks 10 jam per instance ("实例单次运行最大时长不超过10小时").
- Idle lebih dari 1 jam otomatis mati ("空闲状态超过1个小时无活动，
  Notebook将超时自动关闭"); halaman menyarankan matikan manual biar
  kuota tidak kebakar.
- Storage persisten gratis 100GB di /mnt/workspace; data di luar itu
  otomatis hilang saat instance mati. Tanpa SLA; akun tidak aktif
  >365 hari bisa dibersihkan storagenya.
- Syarat klaim di halaman ini: daftar/login ModelScope + bind akun Alibaba
  Cloud (centang "全部选项" saat otorisasi, kalau tidak gagal). Sesudah
  bind, akun Alibaba Cloud itu harus login tiap kali pakai Notebook.
  Halaman ini TIDAK menyebut kartu kredit, verifikasi identitas, atau nomor
  HP — syarat verifikasi identitas itu dari sisi akun Alibaba Cloud
  (menurut sumber sekunder), bukan dari halaman ModelScope ini.
- Tidak ada tanggal kedaluwarsa kalender buat kuota gratis. Kalau kuota GPU
  habis, pindah ke CPU, ekspor file, atau beli layanan komersial.

## Bar seleksi

- Gratis permanen (tier CPU jangka panjang, tanpa batas waktu dinyatakan)
  + nama besar Alibaba. LOLOS.

## Catatan jujur (wajib disebut di edisi)

- [TERJAWAB RESMI] Bahan user bilang "maks 8 jam per sesi" — halaman resmi
  bilang maks 10 jam per instance. Pakai 10 jam di edisi.
- INI NOTEBOOK, BUKAN VPS/SERVER: Jupyter buat ngoding, latih, dan jalanin
  model. Tidak ada inbound port, tidak bisa jadi hosting web atau server
  24 jam. Judul edisi JANGAN bilang "Cloud Server" — pakai "Notebook" /
  "mesin ngoding gratis".
- Verifikasi identitas: halaman ModelScope cuma minta bind akun Alibaba
  Cloud; halaman ini tidak menyebut kartu kredit atau verifikasi identitas.
  Tapi akun Alibaba Cloud sendiri (menurut sumber sekunder) butuh real-name
  verification. Tulis jujur: "wajib bind akun Alibaba Cloud; akun Alibaba
  Cloud umumnya minta verifikasi identitas" — jangan klaim halaman resmi
  bilang begitu, dan jangan klaim "gampang daftar dari Indonesia".
- GPU 36 jam cuma sekali buat akun baru, bukan tiap bulan; CPU tetap gratis
  sesudah GPU habis. Model GPU jangan disebut A10 di edisi — halaman resmi
  cuma bilang VRAM 24GB.
- Storage 100GB persisten tapi bisa dibersihkan kalau akun tidak aktif
  >365 hari, tanpa SLA — bukan tempat simpan permanen.
- Hugging Face diblokir dari dalam instance (menurut onehack.st); model
  diambil dari mirror China / ModelScope sendiri.

## Versi yang boleh tayang (draf)

- Judul: Notebook Gratis 8 vCPU + 32GB RAM dari ModelScope (Alibaba), Buat
  Ngoding dan Latih Model AI.
- Fakta: daftar ModelScope -> bind akun Alibaba Cloud -> dapat Notebook CPU
  8 vCPU/32GB gratis jangka panjang + storage 100GB; bonus sekali 36 jam
  GPU 24GB buat akun baru.
- Cara: buka modelscope.cn/my/mynotebook -> daftar/login -> bind akun
  Alibaba Cloud (centang semua opsi saat otorisasi) -> buat Notebook CPU.
- Catch (wajib): ini Notebook Jupyter, bukan server hosting (tidak ada
  inbound port, sesi maks 10 jam, idle 1 jam auto-mati); wajib bind akun
  Alibaba Cloud; GPU 36 jam sekali saja; storage bisa dibersihkan kalau akun
  mati >365 hari.
- JANGAN sebut: "Cloud Server" / "VPS" (bukan itu), "8 jam per sesi"
  (resmi: 10 jam), "GPU A10" (resmi cuma bilang VRAM 24GB), "tanpa
  verifikasi", janji daftar gampang dari Indonesia, konversi jam GPU
  ke Rupiah.
- Link: https://modelscope.cn/my/mynotebook (shortlink admin dibuat saat build).

## JANGAN dipakai malam ini

- Sudah terverifikasi resmi — tidak ada penghalang. Satu-satunya yang
  masih ditunggu: keputusan user, tayang 20:00 malam ini gantiin AWS
  atau antre besok.
