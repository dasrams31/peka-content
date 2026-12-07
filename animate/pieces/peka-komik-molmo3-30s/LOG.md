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

## Checks to pass before posting
- [ ] review.mjs PASS (text, sound, story arc)
- [ ] ffprobe: 1080x1920, yuv420p, 30.0s
- [ ] stills eyeballed: depth lines + distance tags readable, no text cut, Piko logo
      correct, burst clears caption strip
- [ ] posted.log anti-dobel check (episode #05 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel 6 still
      + FB reel, approval cards. Worker must NOT post (body rule).
- [ ] series.txt 5 -> 6 ONLY after posting succeeds
