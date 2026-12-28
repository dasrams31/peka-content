# Brief: Komik Peka #11 — Duo 1.2 (30 detik)

## The idea in one sentence

Duo 1.2 (inclusionAI, Ant Group, 28 Des 2026) avatar video yang bisa
diajak ngobrol 3 jam satu sesi tanpa wajahnya rusak, dia lihat dan
dengar kamu sambil jawab dan bisa disela, cobanya cari Duo 1.2 di
Hugging Face lalu cek GPU dulu, ditutup tim avatar atau tim teks.

## Format and spec

- Format: F2 morph chain, same skeleton as #03-#10 (night panel, morph
  at 12.0s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: deep indigo night
  `#241040` + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow,
  locked), accent2 `#ff8fb3` (pink moon), episode accent pink
  `#d6336c` (bars, 3 JAM tag, meter). Different from #10 (deep teal
  night, size tag 6,9 GB + burst "MENYUSUT 8x?!"): indigo night,
  3 JAM tag + burst "NGGAK PUTUS?!".
- Hero: Piko vector (logo mark). Moods: happy beats 1-2, confused
  beat 3 (sweat), happy beats 4-6.
- On-screen text: "Duo 1.2", "28 DES", big "3 JAM satu sesi",
  burst "NGGAK PUTUS?!", laptop card "Duo 1.2" + bars + "3 JAM LIVE"
  tag, try card "Hugging Face / Cari Duo 1.2", forced-choice closer.
  No URL/link on screen, no install command, no theme name.

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-5.5 | Night indigo, Piko happy, tag "Duo 1.2", bubble "Video call 3 jam?!", strip "Duo 1.2 video call 3 jam" | pad, wake motif |
| 2 | 5.5-9.5 | Bubble "Dia lihat dan dengar kamu!", date card "28 DES", strip "Lihat, dengar, jawab langsung" | pluck |
| 3 | 9.5-12.0 | Big "3 JAM" tag, Piko confused + sweat, burst "NGGAK PUTUS?!", strip "Rilis 28 Desember", quiet before morph | pluck, swish |
| 4 | 12.0-17.2 | Morning, laptop card pops in, bubble "Disela pun tetap nyambung!", strip "Bisa disela kayak telepon" | warm chord, payoff hit |
| 5 | 17.2-20.7 | Meter + "3 JAM LIVE" tag, try card Hugging Face, bubble "Cari Duo 1.2 dulu!", strip "Cari Duo 1.2, cek GPU dulu" | pluck |
| 6 | 20.7-30.0 | Bubble "Tim avatar atau tim teks?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Avatar AI ini bisa video call tiga jam." (-20%),
  l2 "Dia dengar, lihat, terus jawab langsung.",
  l3 "Keluar dua delapan Desember.",
  l4 "Disela pun dia tetap nyambung." (-10%),
  l5 "Cari Duo di Hugging Face." (-10%),
  l6 "Kamu tim avatar atau tim teks?" (-20%).
  Timing: l1 1.20-3.94, l2 5.54-8.28, l3 9.48-10.89, l4 13.46-15.09,
  l5 17.19-18.79, l6 20.70-22.68; morph 12.0s inside the l3/l4 gap.
  Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 28 Des 2026)

- inclusionAI (Ant Group) released Duo v1.2 weights on 28 Dec 2026
  (causal-base, distilled, quantized on Hugging Face): full-duplex
  audio-visual avatar that perceives camera and mic while responding
  in real time, natural turn-taking, can be interrupted, answers
  questions about what it sees (e.g. how many people in frame), and
  the team shows frames from a single 3-hour session with the face
  and background staying consistent. Sources: github.com/inclusionAI/Duo
  (official, 28 Dec 2026), neurohive.io and ailerondaily.com
  write-ups (28 Dec 2026).
- Honest caveats, stated in captions: the 3-hour evidence is the
  team's own frames, not an independent run; running it needs a
  server with eight NVIDIA GPUs and about 154 GB of weights, so it is
  not a laptop toy; code is Apache 2.0 but the weights carry the
  MiniMax H3 Community License, which excludes the US, EU, UK and
  South Korea.
