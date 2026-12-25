# Brief: Komik Peka #10 — Loyal Puli 1.5 (30 detik)

## The idea in one sentence

Loyal Puli 1.5 (Loyal AI, 24 Des 2026) model 30B lokal yang
menyusut dari 55,7 GB jadi 6,9 GB (8x lebih kecil), konteks 131 ribu
token, cobanya cari namanya di Hugging Face lalu cek ruang disk,
ditutup pertanyaan pilihan paksa tim lokal atau tim cloud.

## Format and spec

- Format: F2 morph chain, same skeleton as #03-#09 (night panel, morph
  at 12.0s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: deep teal night
  `#0b2e2a` + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow,
  locked), accent2 `#7fe7c4` (mint moon), episode accent teal
  `#0e9f8a` (bars, size tag, meter). Different from #09 (violet night,
  price tag $0,30 + burst "CEPAT BANGET?!"): teal night, size tag
  6,9 GB + burst "MENYUSUT 8x?!".
- Hero: Piko vector (logo mark). Moods: happy beats 1-2, confused
  beat 3 (sweat), happy beats 4-6.
- On-screen text: "Puli 1.5", "24 DES", big "6,9 GB dari 55,7 GB",
  burst "MENYUSUT 8x?!", laptop card "Puli 1.5" + bars + "131K token"
  tag, try card "Hugging Face / Cari Loyal Puli 1.5", forced-choice
  closer. No URL/link on screen, no install command, no theme name.

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-5.5 | Night teal, Piko happy, tag "Puli 1.5", bubble "Model 30B, cuma 6,9 GB!", strip "Puli 1.5 cuma 6,9 GB" | pad, wake motif |
| 2 | 5.5-9.5 | Bubble "Dulu 55 GB, sekarang kecil!", date card "24 DES", strip "8x lebih kecil dari aslinya" | pluck |
| 3 | 9.5-12.0 | Big "6,9 GB" tag, Piko confused + sweat, burst "MENYUSUT 8x?!", strip "Rilis 24 Desember", quiet before morph | pluck, swish |
| 4 | 12.0-17.2 | Morning, laptop card pops in, bubble "Ingat 131 ribu token!", strip "Konteks 131 ribu token" | warm chord, payoff hit |
| 5 | 17.2-21.4 | Meter + "131K token" tag, try card Hugging Face, bubble "Cari Puli 1.5 dulu!", strip "Cari Puli 1.5, unduh 6,9 GB" | pluck |
| 6 | 21.4-30.0 | Bubble "Tim lokal atau tim cloud?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Model tiga puluh B, cuma enam koma sembilan giga.",
  l2 "Dulu lima puluh lima giga, sekarang menyusut.",
  l3 "Rilis dua empat Desember.",
  l4 "Tetap ingat seratus tiga puluh satu ribu token.",
  l5 "Cari Puli satu koma lima di Hugging Face.",
  l6 "Kamu tim lokal atau tim cloud?" (-20%).
  Timing: l1 1.20-4.14, l2 5.54-8.08, l3 9.48-10.86, l4 13.46-15.59,
  l5 17.19-19.40, l6 21.40-23.16; morph 12.0s inside the l3/l4 gap.
  Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 25 Des 2026)

- Loyal AI released Loyal Puli 1.5 on 24 Dec 2026: a 30B-class
  (27.85B parameters) ternary build of Muse Glimmer 1.5 30B, almost
  every weight stored as -1, 0 or +1, so the download is 6.9 GB
  instead of 55.71 GB at 16-bit (8x smaller), keeping the 131K-token
  context, thinking and tool calls, text only. Sources: loyal.ai
  release page (published 24 Dec 2026), Hugging Face model card
  LoyalAI/Loyal-Puli-1.5-30B, xerj.org and technewslist.com
  write-ups (24-25 Dec 2026).
- Honest caveats, stated in captions: benchmark rata-rata sekitar
  90% dari model penuh itu hasil tes Loyal sendiri, belum ada tes
  independen; teks saja, tidak bisa baca gambar; jalan lokalnya
  butuh Mac Apple silicon atau GPU CUDA (atau berkas GGUF dengan
  penyesuaian khusus), obrolan pendek di Mac tercatat puncak memori
  9,6 GB, jadi laptop RAM kecil belum tentu nyaman; lisensinya
  khusus, bukan bebas tanpa syarat.
