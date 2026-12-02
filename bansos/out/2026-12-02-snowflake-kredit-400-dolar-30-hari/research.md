# Bansos research — Snowflake AI Data Cloud Trial ($400, 30 hari)
Researched: 2026-12-02 ~15:10 WIB. Verified ONLY on official Snowflake pages.
Status: LOLOS bar seleksi, siap dibangun jadi edisi 20:00 WIB.

## Program
- **Nama:** Snowflake Trial — AI Data Cloud (Snowflake AI Data Cloud Trial)
- **Official URL:** https://www.snowflake.com/en/snowflake-trial/
- **Signup:** https://signup.snowflake.com (linked from the official trial page + docs)
- **Docs (official):** https://docs.snowflake.com/en/user-guide/admin-trial-account
- **Slug rencana:** `snowflake-kredit-400-dolar-30-hari`

## Yang kamu dapat (angka resmi)
- **$400 kredit gratis** untuk trial AI Data Cloud penuh.
- Ada opsi kedua di halaman yang sama: Cortex Code CLI trial dengan **$40 free inferences** (juga 30 hari). Opsi utama yang dipakai edisi: yang **$400**.
- Yang bisa dilakukan selama trial: load dan query data dari cloud storage (S3, Azure, GCS), data sampel Tasty Bytes yang sudah dimuat, data terstruktur + semi-terstruktur (JSON, Parquet), Snowpark (Python/Java), bikin aplikasi Streamlit, konek BI tools (Tableau, Power BI), time travel, zero-copy cloning, data sharing.
- Sisa saldo bisa dicek kapan saja di Snowsight (tile saldo di navigasi kiri).

## Durasi
- **30 hari sejak daftar ATAU sampai kredit $400 habis, mana yang duluan.** Bukan free tier permanen.

## Syarat
- Cuma butuh **email valid. Tanpa kartu, tanpa info pembayaran, tanpa syarat kualifikasi lain.** (Docs resmi: "all you need is a valid email address; no payment information or other qualifying information is required.")
- Saat daftar harus pilih cloud platform (AWS / Azure / GCP), region, dan edisi Snowflake. Pilihan ini **TIDAK BISA diubah sesudahnya** — kalau salah pilih, harus bikin akun trial baru.

## Cara klaim (dari docs resmi)
1. Buka signup.snowflake.com, isi form (nama, email valid, perusahaan — boleh isi "Student" kalau bukan dari perusahaan).
2. Pilih cloud platform, region (pilih yang dekat), dan edisi (Enterprise direkomendasikan buat belajar, fiturnya paling lengkap).
3. Klik link aktivasi di email, lalu buat username + password (akun admin).
4. Langsung coba: query data sampel `SNOWFLAKE_SAMPLE_DATA` atau ikut tutorial load data di docs.
5. Tips hemat kredit (dari docs): pakai warehouse ukuran Small/Medium saja, dan JANGAN matikan auto-suspend — set 5 menit atau kurang supaya kredit tidak kebakar saat warehouse idle.

## Catch / batasan — WAJIB jujur di edisi (slide + caption + blog)
1. **Trial berakhir di hari ke-30 atau saat $400 habis, mana duluan.** Sesudah itu akun di-SUSPEND: masih bisa login tapi tidak bisa jalanin apa pun (tidak bisa query, load data, atau pakai warehouse). Kredit sisa hangus. Data bisa hilang kalau tidak upgrade sebelum trial habis — jadi backup/download data penting sebelum hari ke-30.
2. **Fitur AI MATI secara default di trial self-service.** Cortex dan fitur AI lain baru kebuka kalau tambah kartu kredit ke akun. Penting: tambah kartu TIDAK meng-upgrade ke berbayar dan TIDAK mengakhiri trial — trial tetap jalan 30 hari.
3. **Beberapa fitur dibatasi / tidak tersedia penuh di trial** sampai tambah pembayaran: external network access, hybrid tables, Openflow (di halaman trial disebut dibatasi 10 kredit/hari sampai tambah payment).
4. **Bukan free tier permanen.** Ini trial sekali pakai; tidak ada paket gratis selamanya dari Snowflake.
5. Upgrade ke berbayar = tambah kartu lalu klik Upgrade; trial berakhir dan pindah ke tagihan on-demand, tapi sisa kredit gratis tetap berlaku.

## Kenapa lolos bar seleksi
- (a) Durasi jelas **30 hari = 1 bulan**, memenuhi "gratis minimal 1 bulan".
- (b) **$400 dari nama besar** — nilai terbesar di seri kredit cloud Bansos sejauh ini (Google Cloud $300/90 hari, DigitalOcean $200/60 hari). Plus tanpa kartu, hook kuat buat audiens.
- Bukan ulangan: Snowflake belum pernah tayang (dicek di bansos/posted.log + posted.log utama). Tidak bentrok dengan pilar hari ini (Gratisan AI 2 Des = Cursor).

## Kandidat cadangan (sudah dicek, belum diverifikasi halaman resmi langsung)
- **Akamai Cloud (Linode): $100 kredit, 60 hari, pelanggan baru.** Angka ini muncul di snippet halaman resmi linode.com/lp/free-credit-100-5000/ (hasil pencarian) tapi halaman resminya BELUM saya buka langsung. Catch dari snippet: butuh kartu/PayPal buat verifikasi identitas (tidak ditagih selama trial), GPU tidak termasuk, kredit hangus di hari ke-60, server yang masih jalan sesudahnya ditagih ke kartu. Kalau Snowflake batal, verifikasi dulu halaman resminya sebelum dipakai.

## Sumber (semua resmi Snowflake, dibaca langsung 2 Des 2026)
- https://www.snowflake.com/en/snowflake-trial/ (crawl 2026-12-02 08:06 UTC)
- https://docs.snowflake.com/en/user-guide/admin-trial-account (crawl 2026-12-02 08:06 UTC)
