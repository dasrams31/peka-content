# Brief: Komik Peka #04 — Gemini 4 Carbon naik 2x (30 detik)

## The idea in one sentence

Piko senang pakai Gemini 4 Carbon yang murah ($2/$10), kalender balik ke
1 Des dan tag harganya membesar 2x ($4/$20), Piko kaget, lalu Peka
menjawab: harga perkenalan habis 30 Nov, cek pemakaian dulu, kalau cuma
buat coba-coba pindah ke Gemini 3.8 Flash yang gratis di AI Studio,
ditutup pertanyaan pilihan paksa.

## Format and spec

- Format: F2 morph chain, same skeleton as #03 (night panel with three
  short lines, morph at 12.0s, morning panel with three lines).
  30s = 720 frames.
- Size: 1080x1920, 24fps, 120 BPM, 30s
- Style: `peka-komik` (style, read-only) + variant `src/options.js`:
  `COMIC_MOTIF = 'default'`; palette night navy `#141c40` + cream day
  `#f5f1e8`, accent `#ffd60a` (Piko yellow, locked), accent2 `#c1272d`
  (red: price tags, shock burst), ink `#141210`, paper `#f5f1e8`.
  Different from #01 (navy + gold, trophy), #02 (terminal green),
  #03 (cream + red, tier): this one is navy night + cream day, red
  price tags as the visual hook, default motif.
- Hero: Piko as a vector (logo mark, from the kit). Moods: happy in
  beat 1, confused in beat 2, wow + sweat in beat 3, happy in beats
  4-6.
- The story advances through the dialogue: the small price tag
  "$2 / $10" pops in with l1, the calendar flips to "1 DES" with l3
  and the big price tag "$4 / $20" pops in, the burst "LOH, KOK NAIK?"
  fires at the wake, the morning bubble swaps at every morning line,
  and the caption strip carries one fact per line (`stripAt` in
  src/scenes.js). Panel layouts are the #03 layouts verbatim (same
  coordinates, same clearances, already verified). On-screen text
  (mandatory, all present): the two price tags "$2 / $10" and
  "$4 / $20", "1 DES", one concrete try-step ("Cek pemakaian dulu"
  on the caption strip + "Gemini 3.8 Flash gratis di AI Studio" in
  beat 5), the forced-choice closer. No URL/link on screen. No theme
  name printed on the final design (internal label only: "carbon /
  navy + cream + red price tags").

## Beats

| # | t (s) | what happens | bridge into the next | sound |
|---|---|---|---|---|
| 1 | 0.0-3.5 | Night panel (navy), Piko happy, small price tag "$2 / $10" pops in, bubble "Gemini 4 Carbon lagi murah!", strip "Dua dolar per sejuta token" | l2 | soft pad, rising fifth at the wake (1.0s) |
| 2 | 3.5-7.0 | Bubble "Harga perkenalan habis 30 Nov!", strip "Habis tiga puluh November" | l3 | pluck |
| 3 | 7.0-12.0 | Calendar flips to "1 DES", big price tag "$4 / $20" pops in, Piko wow + sweat, burst "LOH, KOK NAIK?", strip "Naik dua kali lipat", ~2s of quiet before the morph | morph at 12.0s | pluck, paper swish into the morph |
| 4 | 12.0-16.0 | Morning panel, sun rays, Piko happy, bubble "Cek pemakaian dulu!", strip "Cek dulu sebelum tagihan kagetin" | l5 | warm chord, plucks, payoff hit on the morph |
| 5 | 16.0-20.5 | Bubble "Coba-coba? Pindah ke 3.8 Flash!", strip "Gemini 3.8 Flash gratis di AI Studio" | l6 | pluck |
| 6 | 20.5-25.0 | Bubble "Carbon atau pindah?", strip "Kamu tetap pakai Carbon, atau pindah?" | tail | pluck |
| 7 | 25.0-30.0 | Tail, Piko happy, strip holds the closer | loops | warm close, pluck |

## Sound plan

Same score as #03, stretched to the 12.0s morph: night pad 0-12.1,
morning pad 12.0-30.05, hero motif at the wake, one pluck per dialogue
pop, paper swish into the morph at 11.7-12.05. Loudest hit the morph
at 12.0s, in the payoff act; the gap before it (l3 ends ~10.5, l4
starts ~12.3) is the silence before the payoff. The score is kept
for the review's story-arc measurement, but the delivered mix is
voice-over only: the score sits at -60 dB under the voice
(piece.json "voice.music"), inaudible. No background music track.

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Takes in voice/: l1-l6.mp3, all +0% rate. voice.mjs joins them into
  voice.wav. Generated with the `edge_tts` module from the piko-app venv
  (`~/workspace/piko-app/venv/bin/python -m edge_tts --voice
  id-ID-ArdiNeural --file <line>.txt --write-media <id>.mp3 --rate +0%`).
  No ElevenLabs.
- Lines (script.json): l1 "Gemini 4 Carbon itu lagi murah, dua dolar
  per sejuta token.", l2 "Tapi ingat, harga perkenalannya habis tiga
  puluh November.", l3 "Mulai satu Desember, harganya naik dua kali
  lipat.", l4 "Harga perkenalan habis, cek dulu pemakaian kamu sebelum
  tagihan kagetin.", l5 "Kalau cuma coba-coba, pindah ke Gemini 3.8
  Flash, gratis di AI Studio.", l6 "Kamu tetap pakai Carbon, atau
  pindah?". "Loh, kok naik?" is NOT spoken: it is the on-screen burst
  in beat 3. Timing (voice.json): l1 1.20-4.55, l2 5.00-8.13, l3
  8.58-11.34, l4 12.84-16.72, l5 17.17-22.22, l6 22.67-24.79; total
  voice 26.59s inside the 30.0s piece. The morph sits at 12.0s inside
  the 1.5s gap between l3 end (11.34) and l4 start (12.84). Word times
  are estimated (faster-whisper is not installed); no scene cues on
  individual words.
- The speech bubbles pop in sync with the lines: night l1/l2/l3 starts
  + 0.05s, morning l4/l5/l6 starts + 0.05s (hardcoded in src/scenes.js,
  coupled to voice/voice.json — if the script timing changes, update
  both). Strips switch at the line starts.
- Mix: voice over the score at -60 dB, loudness corrected to -14.5 LUFS

## Claims + sources (checked 1 Des 2026)

- Gemini 4 Carbon GA 10 Nov 2026, harga perkenalan $2 input / $10
  output per 1 juta token, naik jadi $4 / $20 mulai 1 Des 2026.
  Sources: 7+ independent roundups citing Google's Gemini API pricing
  page (inferencehub.org checked 17 Nov 2026; TokenMeter read the
  official pricing page 26 Nov 2026; aifreeapi, aobaworks). Prep file
  `~/workspace/peka-content/animate/komik-ep04-prep.md` (28-29 Nov).
- Gemini 3.8 Flash: free tier ("Free of charge"), Google names it for
  new projects (aifreeapi 11 Nov 2026; inferencehub 17 Nov 2026).
  2.5 Flash/Pro are deprecated and auto-route from 1 Dec, so they are
  NOT named as the alternative.
- Cached input $0.10 lalu $0.20 (convergent across sources) — not used
  on screen, too fine for a 30s comic.
