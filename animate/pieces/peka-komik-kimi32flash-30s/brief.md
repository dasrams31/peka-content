# Brief: Komik Peka #09 — Kimi K3.2 Flash (30 detik)

## The idea in one sentence

Kimi K3.2 Flash (Moonshot, 22 Des 2026) Flash pertama Kimi: konteks
1 juta token, input gambar + video, harga API rencana $0,30 per 1M
token input, cobanya buka aplikasi Kimi lalu pilih modelnya, ditutup
pertanyaan pilihan paksa tim cepat atau tim pintar.

## Format and spec

- Format: F2 morph chain, same skeleton as #03-#08 (night panel, morph
  at 10.5s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: violet night
  `#24133f` + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow,
  locked), accent2 `#f0a6c8` (pink moon), episode accent violet
  `#7c3aed` (bars, price tag, meter). Different from #08 (navy night,
  laptop lokal + RAM meter): violet night, price tag $0,30 + burst
  "CEPAT BANGET?!".
- Hero: Piko vector (logo mark). Moods: happy beats 1-2, confused
  beat 3 (sweat), happy beats 4-6.
- On-screen text: "K3.2 Flash", "22 DES", big "$0,30 per 1M token",
  burst "CEPAT BANGET?!", card "K3.2 Flash" + bars + "1M token" tag,
  try card "Aplikasi Kimi / Pilih model K3.2 Flash", forced-choice
  closer. No URL/link on screen, no install command, no theme name.

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-4.2 | Night violet, Piko happy, tag "K3.2 Flash", bubble "Kimi K3.2 Flash datang!", strip "Flash pertama dari Kimi" | pad, wake motif |
| 2 | 4.2-7.9 | Bubble "1 juta token, baca video!", date card "22 DES", strip "Konteks 1 juta token" | pluck |
| 3 | 7.9-10.5 | Big "$0,30" tag, Piko confused + sweat, burst "CEPAT BANGET?!", strip "Rilis 22 Desember", quiet before morph | pluck, swish |
| 4 | 10.5-14.8 | Morning, card pops in, bubble "Cepat buat kerja harian!", strip "Buat kerja harian yang cepat" | warm chord, payoff hit |
| 5 | 14.8-19.2 | Meter + "1M token" tag, try card Aplikasi Kimi, bubble "Buka aplikasi Kimi dulu!", strip "Buka Kimi, pilih Flash" | pluck |
| 6 | 19.2-30.0 | Bubble "Tim cepat atau tim pintar?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Kimi punya model Flash pertamanya.",
  l2 "Satu juta token, bisa baca video.",
  l3 "Rilis dua dua Desember.",
  l4 "Cepat buat kerja harianmu.",
  l5 "Buka aplikasi Kimi, pilih Flash-nya.",
  l6 "Kamu tim cepat atau tim pintar?" (-20%).
  Timing: l1 1.20-2.82, l2 4.22-6.47, l3 7.87-9.24, l4 11.85-13.23,
  l5 14.83-17.17, l6 19.17-21.08; morph 10.5s inside the l3/l4 gap.
  Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 22 Des 2026)

- Moonshot released Kimi K3.2 Flash on 22 Dec 2026, its first Flash
  model: 1M-token context, native image + video input, text output,
  rolling out same day (up to about 12h) to Kimi Work, Kimi Code,
  Kimi.ai and the Kimi app. Planned API price $0.30 input / $1.20
  output / $0.006 cached per 1M tokens. Sources: Moonshot official
  launch post via modelbrief.app, testedintelligence.com, ifai.io,
  ysk.hk (all 22 Dec 2026, citing kimi.ai blog).
- Honest caveats, stated in captions: API + open weights belum ada,
  menyusul beberapa minggu lagi, jadi harga $0,30 itu harga rencana
  API, bukan yang dibayar hari ini; rollout bertahap sampai 12 jam,
  belum muncul di akun itu normal; benchmark dari Moonshot sendiri
  (Terminal-Bench 60.6, di bawah DeepSeek V4.1 Flash 61.1) dan
  Moonshot sendiri bilang ada jarak ke model frontier, K3.1 Pro
  tetap lebih kuat buat tugas berat; cenderung over-explain dan
  overthink di setting Max.
