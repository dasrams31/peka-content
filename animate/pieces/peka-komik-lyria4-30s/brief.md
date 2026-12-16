# Brief: Komik Peka #07 — Lyria 4 humming jadi lagu (30 detik)

## The idea in one sentence

Lyria 4 (Google DeepMind, 15 Des 2026) bikin lagu sampai 5 menit dari
humming/rekamanmu sendiri, satu instrumen bisa diganti tanpa ngulang
seluruh lagu, cobanya di Google Flow Music, ditutup pertanyaan pilihan
paksa humming atau nulis lirik.

## Format and spec

- Format: F2 morph chain, same skeleton as #03-#06 (night panel, morph
  at 10.0s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: burgundy night
  `#3d0f2b` + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow,
  locked), accent2 `#f2a7c3` (pink moon), episode accent coral
  `#d61c60` (waveform bars, stem meter), try-card sub teal `#0f766e`.
  Different from #06 (plum night, laptop + RAM meter): burgundy night
  and the visual hook is a studio waveform card with stem bars.
- Hero: Piko vector (logo mark). Moods: happy beats 1-2, confused
  beat 3 (sweat), happy beats 4-6.
- On-screen text: "5 MENIT lagu utuh", "15 DES", big "1 STEM bisa
  diganti", burst "JADI LAGU?!", studio card "Lyria 4" + waveform +
  "1 stem diganti" tag, try card "Flow Music / Upload humming
  pendekmu", forced-choice closer. No URL/link on screen, no install
  command, no theme name printed.

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-4.3 | Night burgundy, Piko happy, tag "5 MENIT", bubble "Lyria 4, lagu 5 menit!", strip "Lagu utuh sampai 5 menit" | pad, wake motif |
| 2 | 4.3-6.9 | Bubble "Hummingmu jadi bahan lagu!", date card "15 DES", strip "Humming jadi bahan lagu" | pluck |
| 3 | 6.9-10.0 | Big "1 STEM" tag, Piko confused + sweat, burst "JADI LAGU?!", strip "Rilis 15 Desember", quiet before morph | pluck, swish |
| 4 | 10.0-15.0 | Morning, studio waveform card pops in, bubble "Satu instrumen diganti aja!", strip "Sisanya tetap utuh" | warm chord, payoff hit |
| 5 | 15.0-19.7 | Stem meter + "1 stem diganti" tag, try card Flow Music, bubble "Upload humming, dengarkan!", strip "Buka Flow Music, upload humming" | pluck |
| 6 | 19.7-30.0 | Bubble "Humming atau nulis lirik?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Lyria empat bikin lagu sampai lima menit." (-12%),
  l2 "Hummingmu bisa jadi bahan lagunya.", l3 "Rilis lima belas
  Desember di Flow Music.", l4 "Satu instrumen bisa diganti, sisanya
  tetap utuh.", l5 "Buka Flow Music, upload humming pendek, lalu
  dengarkan.", l6 "Kamu tim humming atau tim nulis lirik?" (-20%).
  Timing: l1 1.20-3.38, l2 4.28-5.91, l3 6.81-8.94, l4 11.14-14.09,
  l5 14.99-18.41, l6 19.61-21.67; morph 10.0s inside the l3/l4 gap.
  Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 16 Des 2026)

- Google DeepMind announced Lyria 4 on 15 Dec 2026 (blog.google,
  official): plans a song before generating, builds around your own
  recordings (hummed melody, vocal/instrument uploads in Flow Music),
  edits a single section or stem while keeping the rest, tracks
  roughly 45 seconds to 5 minutes, rolling out in Google Flow Music,
  Gemini API, Google AI Studio, and Gemini app for eligible AI Ultra
  subscribers. Try-step uses Flow Music (available today per Google).
- Honest caveats, stated in captions: access rolls out in stages and
  varies by product/region; Gemini app preview is AI Ultra only; no
  "gratis" claim anywhere (API is paid, Flow Music pricing not stated
  by Google). Every track carries SynthID watermark (not on screen).
- Vendor quality claims ("best music model yet") not used on screen.
