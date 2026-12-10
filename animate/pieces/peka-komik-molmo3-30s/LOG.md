# LOG: Komik Peka #05 — Molmo 3 ngukur jarak dari foto

## 2026-12-07 — build (cron peka-komik-peka, series.txt 5, batch habis)
- Topic: Molmo 3 (Ai2, rilis 3 Des 2026, open-weight 4B/8B, 3D vision:
  depth/distance/surface orientation, demo browser Ai2 Playground).
  Verified from Ai2 announcement coverage (trustthebench, i10x, af.net
  tracker) + try-step guides, 7 Dec 2026. NOT used before in this series
  (#01 Fable 5.2, #02 DeepSeek, #03 tier-list skripsi, #04 Gemini 4
  Carbon); not used by any other Peka pillar (posted.log grep clean).
  Nano Banana Pro deliberately avoided (AI Pekan Ini #05 next).
- Playwright was missing after VM resets (global npm wiped, browser
  cache survived): fixed with `npm i -g playwright` (24s); tools fall
  back to `npm root -g` so the global install works.
- Voice: 6 takes edge-tts ArdiNeural +0%, voice.mjs joined 24.68s
  (l1 1.20-4.92, l2 5.37-8.81, l3 9.26-11.35, l4 12.85-16.26,
  l5 16.71-19.87, l6 20.32-22.88). Morph at 12.0s inside the 0.65s gap
  l3 end 11.35 / l4 start 12.85. First pass had l3 ending 12.22,
  crossing the morph: l2 shortened ("mana yang dekat dan jauh") and l3
  reworded without the comma ("Rilis tiga Desember dan gratis
  diunduh."), re-generated, morph now clean.
- src/options.js (default motif, deep-teal night + cream day, pale-blue
  moon) + src/scenes.js (4B/8B tag, 3 DES date card, big "0,8 m" tag,
  burst, desk photo card with depth lines + distance tags, Ai2
  Playground demo card) written; build.mjs syntax ok (1681 lines,
  voice.json injected).
- Look check: 5 stills 2.0/10.0/14.0/19.0/24.0 eyeballed. Two defects
  found and fixed: (1) burst text "TAHU JARAKNYA?!" overflowed the
  starburst at 36u (15 chars; #04's 13-char burst fit) — size 36u ->
  30u; (2) burst bottom spike touched the caption strip because the l3
  strip "Gratis diunduh, 4B dan 8B" ran under the spike — strip
  shortened to "Gratis diunduh" (the 4B/8B fact stays on the small tag).
  Re-still at 10.8 verified both fixed. Piko logo correct (capsule
  stem + detached D-bowl, solid eye, no outline on yellow); sweat drop
  sits slightly detached right of the head — kit standard, same as #04.
- Export renders/share.mp4 RUNNING (started ~12:05).
- Export DONE ~12:18 (12 min): 720/720 frames in 117.2s, audio.wav +
  stems, voice over score at -60 dB, loudness -14 LUFS; wrote
  final.mp4 (30.0s), final-captions.mp4, share.mp4.
- ffprobe PASS: share.mp4 1080x1920, yuv420p, h264, 24fps, 30.016s,
  AAC 48kHz stereo; final.mp4 30.000s.
- review.mjs PASS: cuts on grid, morphs on grid, narration density
  PASS (54 words, <= 3.5 w/s, no overlaps), story arc PASS (gift act
  p90 -13.9 vs build -17.1), TEXT PASS (0 cut-off/overlap, 0 in safe
  zone), dead beats PASS, loudness -14.1 LUFS, true peak -2.5 dBFS.
  SOUND diagnostic only: loudest 100ms window of the score-only stem
  is the wake motif at 1.0s (-11.7 dBFS), not the morph — same score
  recipe as #03/#04 (wake plucks 0.2 vs morph arpeggio 0.08), score
  inaudible at -60 dB under the voice; act-level arc still passes.
  Phone sheet eyeballed: all 30 frames read clean, no cut text.
- Cover (renders/cover.jpg, frame 1s) + 6 Threads stills
  (threads-carousel/komik-still-01..06.png, detik 1/6/11/16/21/26,
  all 1080x1920) extracted from share.mp4 and eyeballed via contact
  sheet: no blur, no mid-morph capture, burst fits the star and clears
  the strip, depth lines + tags readable on stills 05-06. No retake
  needed. NOTE: cover at 1s shows the caption strip mid-write-on
  ("...tiga dime") and no bubble yet — same as #04's aired cover
  ("Dua dolar per sejuta tok", no bubble); series standard per body
  (frame detik ke-1), kept as prescribed.
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook topik +
  angka, caption mandiri, langkah coba konkret (demo Ai2 Playground),
  pertanyaan pilihan paksa, follow + gabung komunitas, tanpa link,
  tanpa perintah install, tanpa em-dash, Threads tepat 1 #AI (41 kata),
  FB 509 karakter. posted.log: episode #05 not present (anti-dobel OK).
- POSTING PENDING (worker rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 5; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 day 21 (6 Des) — #01-#03 FB FAILED, #04 FB
  PENDING approval expired; expect the FB attempt to hit the gate,
  verify live before any retry.

## Checks to pass before posting
- [ ] review.mjs PASS (text, sound, story arc)
- [ ] ffprobe: 1080x1920, yuv420p, 30.0s
- [ ] stills eyeballed: depth lines + distance tags readable, no text cut, Piko logo
      correct, burst clears caption strip
- [ ] posted.log anti-dobel check (episode #05 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel 6 still
      + FB reel, approval cards. Worker must NOT post (body rule).
- [ ] series.txt 5 -> 6 ONLY after posting succeeds

## 2026-12-10 — re-verifikasi slot posting (cron peka-komik-peka, series.txt 5)
- posted.log: episode #05 BELUM ada (anti-dobel OK). series.txt masih 5.
- ffprobe re-check: share.mp4 1080x1920, yuv420p, 24fps, 30.016s — PASS.
  cover.jpg + 6 stills threads-carousel ada; contact sheet dibaca ulang:
  tidak blur, tidak ketangkap tengah morph, burst "TAHU JARAKNYA?!" muat,
  depth lines + tag 0,8 m / 1,2 m terbaca di still 05-06, logo Piko benar.
- Caption Threads ditambal 1 frasa (aturan body: ajakan follow + gabung):
  "Follow @peka.ai.id dan gabung komunitasnya, kalau kontennya kepakai."
  Caption lain tidak berubah.
- POSTING MASIH PENDING (aturan body: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel + FB reel belum tayang.
  FB warning: gate 403 — #01-#03 FB FAILED, #04 FB PENDING approval
  kedaluwarsa; perkirakan FB kena gate lagi, verifikasi live sebelum retry.
  series.txt tetap 5; posted.log BELUM ditulis.
