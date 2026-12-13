# Brief: Komik Peka #06 — Qwen4 ingat 1 juta token (30 detik)

## The idea in one sentence

Qwen4-35B-A3B ingatannya 1 juta token dan gratis diunduh, burst
"DI LAPTOP?!" jadi hook, lalu Peka jujur soal syaratnya: butuh RAM
24 GB ke atas, cobanya lewat LM Studio, ditutup pertanyaan pilihan
paksa laptop atau PC gaming.

## Format and spec

- Format: F2 morph chain, same skeleton as #03/#04/#05 (night panel,
  morph at 12.0s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: plum night
  `#2b153d` + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow,
  locked), accent2 `#c9b8e8` (lavender moon), episode accent purple
  `#7c3aed` (laptop screen, RAM meter), try-card sub orange `#c2410c`.
  Different from #05 (deep teal, blue depth lines): plum night and
  the visual hook is a laptop with a RAM meter, not a desk photo.
- Hero: Piko vector (logo mark). Moods: happy beat 1, confused
  beats 2-3 (sweat), happy beats 4-6.
- On-screen text: "1 JUTA token konteks", "4 DES", big "35B / 3B yang
  aktif", burst "DI LAPTOP?!", laptop card with "Qwen4" + RAM meter +
  "RAM 24 GB" tag, try card "LM Studio / Cari Qwen4, cek RAM dulu",
  forced-choice closer. No URL/link on screen, no install command,
  no theme name printed (internal label: "qwen4 / plum + cream").

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-4.5 | Night plum, Piko happy, tag "1 JUTA", bubble "Qwen4 ingat 1 juta token!", strip "Ingatannya satu juta token" | pad, wake motif |
| 2 | 4.5-8.4 | Bubble "Teks, gambar, video dibaca!", date card "4 DES", strip "Teks, gambar, video sekaligus" | pluck |
| 3 | 8.4-12.0 | Big "35B" tag, Piko confused + sweat, burst "DI LAPTOP?!", strip "Gratis diunduh", quiet before morph | pluck, swish |
| 4 | 12.0-15.5 | Morning, laptop card pops in, bubble "Cek RAM laptopmu dulu!", strip "Butuh RAM 24 GB ke atas" | warm chord, payoff hit |
| 5 | 15.5-20.2 | RAM meter + "RAM 24 GB" tag, try card LM Studio, bubble "24 GB ke atas, gas coba!", strip "Buka LM Studio, cari Qwen4" | pluck |
| 6 | 20.2-30.0 | Bubble "Laptop atau PC gaming?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Ada AI baru namanya Qwen empat, ingatannya satu juta
  token.", l2 "Teks, gambar, sampai video bisa dia baca sekaligus.",
  l3 "Rilis empat Desember dan gratis diunduh.", l4 "Tapi cek dulu,
  laptopmu butuh RAM dua puluh empat giga.", l5 "Kalau cukup, buka
  LM Studio, cari Qwen empat, lalu coba.", l6 "Kamu tim laptop atau
  PC gaming?". Timing: l1 1.20-4.54, l2 4.99-8.42, l3 8.87-10.94,
  l4 12.44-15.52, l5 15.97-20.21, l6 20.66-22.28; morph 12.0s inside
  the l3/l4 gap. Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 13 Des 2026)

- Alibaba Qwen released Qwen4-35B-A3B, weights on Hugging Face 3 Dec,
  announced 4 Dec 2026, Apache 2.0, first open-weight Qwen4.
  Multimodal (text/image/video in), native 1,048,576-token context,
  35B total with about 3B active per token. Sources: freshsynapse,
  datafloq, techorcoffee, webreon coverage read 13 Dec 2026.
- Honest hardware caveat, stated on screen and in captions: 4-bit
  build needs roughly 21-25 GB memory (Unsloth sizing via datafloq);
  "24 GB ke atas" is the rounded honest floor, NOT any laptop.
  Day-zero support includes LM Studio and Ollama (same coverage).
- Vendor benchmarks not used on screen (independent runs pending).
