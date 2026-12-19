# Brief: Komik Peka #08 — Glimmer 1.5 jalan lokal (30 detik)

## The idea in one sentence

Muse Glimmer 1.5 (Meta, 18 Des 2026) model 30B open-weight Apache 2.0
yang jalan lokal di satu GPU consumer / Mac 32GB dengan konteks 1 juta
token, cobanya cek RAM lalu unduh bobot 4-bit di Hugging Face, ditutup
pertanyaan pilihan paksa tim lokal atau tim cloud.

## Format and spec

- Format: F2 morph chain, same skeleton as #03-#07 (night panel, morph
  at 10.0s, morning panel). 30s = 720 frames, 1080x1920, 24fps.
- Style: `peka-komik` + variant `src/options.js`: navy night `#10243e`
  + cream day `#f5f1e8`, accent `#ffd60a` (Piko yellow, locked),
  accent2 `#7ee0c3` (mint moon), episode accent blue `#2563eb` (code
  bars, RAM meter), try-card sub teal `#0f766e`. Different from #07
  (burgundy night, studio waveform): navy night and the visual hook is
  a laptop card with code bars + RAM meter.
- Hero: Piko vector (logo mark). Moods: happy beats 1-2, confused
  beat 3 (sweat), happy beats 4-6.
- On-screen text: "30B model lokal", "18 DES", big "32 GB RAM cukup",
  burst "JALAN LOKAL?!", laptop card "Glimmer 1.5" + code bars +
  "Apache 2.0" tag, try card "Hugging Face / Unduh bobot 4-bitnya",
  forced-choice closer. No URL/link on screen, no install command, no
  theme name printed.

## Beats

| # | t (s) | what happens | sound |
|---|---|---|---|
| 1 | 0.0-4.5 | Night navy, Piko happy, tag "30B", bubble "Glimmer 1.5, 30B lokal!", strip "Model 30B jalan di laptop" | pad, wake motif |
| 2 | 4.5-7.7 | Bubble "1 juta token, RAM 32 GB!", date card "18 DES", strip "Konteks 1 juta token" | pluck |
| 3 | 7.7-10.0 | Big "32 GB" tag, Piko confused + sweat, burst "JALAN LOKAL?!", strip "Rilis 18 Desember", quiet before morph | pluck, swish |
| 4 | 10.0-14.5 | Morning, laptop card pops in, bubble "Tanpa internet, tanpa tagihan!", strip "Tanpa bayar per token" | warm chord, payoff hit |
| 5 | 14.5-18.3 | RAM meter + "Apache 2.0" tag, try card Hugging Face, bubble "Cek RAM laptopmu dulu!", strip "Cek RAM, unduh bobot 4-bit" | pluck |
| 6 | 18.3-30.0 | Bubble "Tim lokal atau tim cloud?", strip "Kamu tim yang mana?", tail | warm close |

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Lines: l1 "Tiga puluh B, jalan di laptop sendiri.",
  l2 "Satu juta token, RAM tiga dua cukup.",
  l3 "Rilis delapan belas Desember.",
  l4 "Tanpa internet, tanpa bayar per token.",
  l5 "Cek RAM laptopmu, unduh bobot empat bitnya.",
  l6 "Kamu tim lokal atau tim cloud?" (-15%).
  Timing: l1 1.20-3.56, l2 4.46-6.76, l3 7.66-9.14, l4 11.34-13.59,
  l5 14.49-17.05, l6 18.25-19.91; morph 10.0s inside the l3/l4 gap.
  Word times estimated (no faster-whisper).
- Mix: voice over score at -60 dB, loudness to about -14 LUFS.

## Claims + sources (checked 19 Des 2026)

- Meta released Muse Glimmer 1.5 on 18 Dec 2026: 30B dense multimodal
  open-weight model, Apache 2.0, weights on Hugging Face (meta-models
  collection) and dev.meta.ai, full precision + INT4/NVFP4 4-bit
  checkpoints. 1M-token context fits 32GB RAM with 4-bit KV cache
  (weights + KV about 22 GiB per Meta); 24GB GPU fits about 512K.
  Runs locally on Mac/PC with a single consumer GPU, no internet
  needed. Sources: allthingsmuse.com release coverage, llmsranked.com,
  toolworthy.ai, informopedia.com guide (all 19 Dec 2026, citing Meta
  release post + HF model card).
- Honest caveats, stated in captions: full precision needs about 59GB,
  jadi yang realistis bobot 4-bit; RAM 16GB ke bawah belum cukup,
  minimal praktis 24GB GPU / 32GB Mac; Meta tidak melayani model ini
  di API-nya saat rilis, jadi jalurnya unduh bobot sendiri. No
  "gratis" claim beyond Apache 2.0 weights (hardware tetap modal).
- Vendor benchmark claims (DeepSWE 74.1) not used on screen.
