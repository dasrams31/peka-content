# MongoDB Atlas M0 Gratis Selamanya (Free Cluster) — bahan terverifikasi

- **Edisi tayang:** 10 Des 2026 20:00 WIB, slug `mongodb-atlas-m0-gratis-selamanya`
- **Sumber resmi dibaca live 10 Des 2026:** https://www.mongodb.com/pricing (tabel Free Cluster: M0 512 MB Shared Shared "Free forever") + https://www.mongodb.com/company/blog/product-release-announcements/free-your-genius-on-mongodb-atlas-free-tier ("It's Free — Forever... no credit card required") + https://www.mongodb.com/docs/atlas/troubleshoot-connection/ (auto-pause 30 hari) + https://www.mongodb.com/docs/agentengine/cli/agentengine_atlas_setup/ (limit 100 ops/detik, 500 koneksi). Target shortlink: https://www.mongodb.com/pricing

## Fakta terverifikasi (halaman resmi MongoDB)
- M0 Free Cluster: 512 MB storage, Shared RAM, Shared vCPU, harga "Free forever" (halaman pricing resmi, dibaca live 10 Des 2026).
- Blog resmi MongoDB: "You never have to pay for your free tier cluster, and you can keep it on for as long as you'd like... There's no credit card required."
- Satu cluster gratis per project (blog resmi: "you can always spin up one free tier cluster per project").
- Batas free cluster (dok resmi): maks 100 operasi baca+tulis per detik, maks 500 koneksi bersamaan, storage maks 512 MB termasuk index.
- Atlas otomatis pause cluster gratis yang tidak ada koneksi selama 30 hari; bisa di-resume (dok troubleshooting resmi + Cloud Subscription Agreement).
- Tanpa backup bawaan di free cluster; backup opsional berbayar $0,10/hari maks $3/bulan (dok Additional Services).
- Free tier ditujukan buat belajar dan prototipe, bukan produksi (panduan resmi MongoDB).

## Catch yang WAJIB disebut
- Cuma 512 MB, RAM dan vCPU-nya shared, maks 100 operasi per detik.
- Cluster otomatis pause kalau 30 hari tidak ada koneksi sama sekali (bisa di-resume, datanya tidak hilang).
- Tanpa backup bawaan; backup itu langganan opsional berbayar.
- Ini buat belajar dan prototipe, bukan buat aplikasi produksi.
- Tanpa kartu kredit (terverifikasi di blog resmi MongoDB).

## Yang TIDAK dipakai (tidak terverifikasi / jangan diklaim)
- JANGAN sebut angka harga hemat per bulan: M0 memang $0, tier berbayar paling murah M2 $9/bulan / Flex $8-30/bulan — boleh disebut sebagai pembanding, bukan sebagai "nilai" paket gratisnya.
- JANGAN klaim cluster gratis bisa dipakai produksi.
- JANGAN sebut region spesifik (mis. "ada di Singapura") tanpa cek: halaman pricing tidak mencantumkan daftar region free tier.
- Ephemeral Clusters (cluster instan tanpa signup, pause 48 jam + hapus 7 hari kalau tidak diklaim) adalah fitur lain, BUKAN M0 standar — jangan dicampur ke langkah klaim.

## Bar seleksi
- LOLOS (a): gratis permanen / selamanya, tanpa kartu kredit + (b) nama besar (MongoDB). Bukan ulangan: MongoDB belum pernah tayang di bansos. Tidak bentrok dengan pilar 10 Des (Gratisan Mahasiswa = Google AI Plus 14:00, HM = Claude Explore 15:48).
