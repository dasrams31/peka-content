# Brief: Komik Peka #05 — Molmo 3 ngukur jarak dari foto (30 detik)

## The idea in one sentence

Piko kagum sama Molmo 3 yang bisa ngelihat ruang 3D dari foto doang
("Foto doang, dia tahu jaraknya?"), tag jarak "0,8 m" dan burst "TAHU
JARAKNYA?!" membuktikan, lalu Peka menjawab: cobanya gampang tanpa
install, upload foto mejamu ke demo Ai2 Playground dan tanya jarak
bendanya, ditutup pertanyaan pilihan paksa.

## Format and spec

- Format: F2 morph chain, same skeleton as #03/#04 (night panel with
  three short lines, morph at 12.0s, morning panel with three lines).
  30s = 720 frames.
- Size: 1080x1920, 24fps, 120 BPM, 30s
- Style: `peka-komik` (style, read-only) + variant `src/options.js`:
  `COMIC_MOTIF = 'default'`; palette night deep teal `#0f2b3d` + cream
  day `#f5f1e8`, accent `#ffd60a` (Piko yellow, locked), accent2
  `#bcd6e8` (pale-blue moon), ink `#141210`, paper `#f5f1e8`.
  Different from #01 (navy + gold, trophy), #02 (terminal green),
  #03 (cream + red, tier), #04 (navy night + cream day, red price
  tags): this one is deep-teal night, pale-blue moon, and the visual
  hook is a desk photo with blue depth lines + distance tags, not
  price tags.
- Hero: Piko as a vector (logo mark, from the kit). Moods: happy in
  beat 1, confused in beats 2-3 (sweat), happy in beats 4-6.
- The story advances through the dialogue: the "4B / 8B" tag pops in
  with l1, the "3 DES" date card with l2, the big "0,8 m" distance tag
  + burst "TAHU JARAKNYA?!" with l3, the desk photo card pops in with
  l4, its blue depth lines + "0,8 m"/"1,2 m" tags and the "Ai2
  Playground" demo card pop in with l5, and the caption strip carries
  one fact per line (`stripAt` in src/scenes.js). Panel layouts are
  the #04 layouts verbatim (same coordinates, same clearances, already
  verified), except the morning cards: the photo card (y 683-1083)
  replaces the crossed-out price tag and the demo card moves to
  LY 0.62 (y 1116-1264) so it clears the photo. On-screen text
  (mandatory, all present): the two sizes "4B / 8B", "3 DES", the
  distance tags "0,8 m" and "1,2 m", one concrete try-step ("Upload
  foto, tanya jaraknya!" in beat 5 + "Ai2 Playground — Demo gratis di
  browser" on the demo card), the forced-choice closer. No URL/link
  on screen. No theme name printed on the final design (internal
  label only: "molmo3 / deep teal + cream + blue depth lines").

## Beats

| # | t (s) | what happens | bridge into the next | sound |
|---|---|---|---|---|
| 1 | 0.0-3.5 | Night panel (deep teal), Piko happy, small tag "4B / 8B" pops in, bubble "Molmo 3 bisa ngelihat ruang 3D!", strip "AI yang ngelihat ruang tiga dimensi" | l2 | soft pad, rising fifth at the wake (1.0s) |
| 2 | 3.5-7.0 | Bubble "Foto doang, dia tahu jaraknya?", date card "3 DES" pops in, strip "Mana dekat, mana jauh, dia tahu" | l3 | pluck |
| 3 | 7.0-12.0 | Big distance tag "0,8 m" pops in, Piko confused + sweat, burst "TAHU JARAKNYA?!", strip "Gratis diunduh", ~0.65s of quiet before the morph | morph at 12.0s | pluck, paper swish into the morph |
| 4 | 12.0-16.0 | Morning panel, sun rays, Piko happy, desk photo card pops in, bubble "Cobain, tanpa install!", strip "Tanpa install, langsung dari browser" | l5 | warm chord, plucks, payoff hit on the morph |
| 5 | 16.0-20.5 | Depth lines + "0,8 m"/"1,2 m" tags appear on the photo, demo card "Ai2 Playground — Demo gratis di browser" pops in, bubble "Upload foto, tanya jaraknya!", strip "Demo gratis di browser" | l6 | pluck |
| 6 | 20.5-25.0 | Bubble "Meja atau kamarmu?", strip "Kamu coba foto apa duluan?" | tail | pluck |
| 7 | 25.0-30.0 | Tail, Piko happy, strip holds the closer | loops | warm close, pluck |

## Sound plan

Same score as #03/#04, stretched to the 12.0s morph: night pad 0-12.1,
morning pad 12.0-30.05, hero motif at the wake, one pluck per dialogue
pop, paper swish into the morph at 11.7-12.05. Loudest hit the morph
at 12.0s, in the payoff act; the gap before it (l3 ends 11.35, l4
starts 12.85) is the silence before the payoff. The score is kept
for the review's story-arc measurement, but the delivered mix is
voice-over only: the score sits at -60 dB under the voice
(piece.json "voice.music"), inaudible. No background music track.

## Voice-over (Edge TTS id-ID-ArdiNeural, no music bed)

- Takes in voice/: l1-l6.mp3, all +0% rate. voice.mjs joins them into
  voice.wav. Generated with the `edge_tts` module from the piko-app venv
  (`~/workspace/piko-app/venv/bin/python -m edge_tts --voice
  id-ID-ArdiNeural --file <line>.txt --write-media <id>.mp3 --rate +0%`).
  No ElevenLabs.
- Lines (script.json): l1 "Ada AI baru namanya Molmo 3, dia bisa
  ngelihat ruang tiga dimensi.", l2 "Kasih dia foto meja berantakan,
  dia tahu mana yang dekat dan jauh.", l3 "Rilis tiga Desember dan
  gratis diunduh.", l4 "Cobanya gampang, tanpa install, langsung dari
  browser.", l5 "Upload foto mejamu ke demonya, terus tanya jarak
  bendanya.", l6 "Kamu coba foto apa duluan, meja atau kamarmu?".
  "TAHU JARAKNYA?!" is NOT spoken: it is the on-screen burst in
  beat 3. Timing (voice.json): l1 1.20-4.92, l2 5.37-8.81,
  l3 9.26-11.35, l4 12.85-16.26, l5 16.71-19.87, l6 20.32-22.88;
  total voice 24.68s inside the 30.0s piece. The morph sits at 12.0s
  inside the 0.65s gap between l3 end (11.35) and l4 start (12.85).
  Word times are estimated (faster-whisper is not installed); no scene
  cues on individual words. First voice pass had l3 ending 12.22,
  crossing the morph: l2 shortened ("mana yang dekat dan jauh") and
  l3 reworded without the comma ("Rilis tiga Desember dan gratis
  diunduh."), re-generated, morph now clean in the gap.
- The speech bubbles pop in sync with the lines: night l1/l2/l3 starts
  + 0.05s, morning l4/l5/l6 starts + 0.05s (hardcoded in src/scenes.js,
  coupled to voice/voice.json — if the script timing changes, update
  both). Strips switch at the line starts.
- Mix: voice over the score at -60 dB, loudness corrected to -14.5 LUFS

## Claims + sources (checked 7 Des 2026)

- Ai2 released Molmo 3 on 3 Dec 2026, open vision-language models in
  4B and 8B sizes, with weights, training data, code, technical
  report and a browser demo in the Ai2 Playground. Sources: Ai2
  announcement 3 Dec 2026 (via trustthebench.com, i10x.ai, and the
  af.net December-2026 tracker, all read 7 Dec 2026); model cards
  allenai/Molmo3-4B and allenai/Molmo3-8B on Hugging Face, Apache 2.0.
- 3D skills: estimates depth and distance, surface orientation, the
  same point across camera views, points at and segments objects from
  plain-language descriptions; keeps Molmo 2 image/video skills.
  Sources: same Ai2 announcement coverage.
- Ai2's own tests put Molmo 3 8B at 83.0 on Depth-Eval vs 62.0 for
  Gemini 4 Argon (Ai2's own benchmarks, not independently verified) —
  NOT used on screen or in captions; too vendor-flavoured for a 30s
  comic.
- Try-step: Ai2 Playground demo runs in the browser, no install, no
  GPU — upload a photo, ask about distances (whatisagenticai.net,
  everyday-ai guide, both read 7 Dec 2026). No URL printed on screen
  or in captions (locked no-link rule); the demo name "Ai2 Playground"
  is spoken as "demonya" in voice and printed on the demo card.
- License nuance (model card: part of the training data is limited to
  academic / non-commercial research) — not used on screen, too fine
  for a 30s comic; recorded here only.
