# LOG: Komik Peka #04 — Gemini 4 Carbon naik 2x

## 2026-12-01 — build + look check (manual run, scheduler down)
- Voice: 6 takes edge-tts ArdiNeural +0%, voice.mjs joined 26.59s
  (l1 1.20-4.55, l2 5.00-8.13, l3 8.58-11.34, l4 12.84-16.72,
  l5 17.17-22.22, l6 22.67-24.79). Morph at 12.0s inside the 1.5s gap
  l3 end 11.34 / l4 start 12.84. l3 trimmed, "Loh, kok naik?" moved
  to the on-screen burst only.
- src/options.js (default motif, navy + cream) + src/scenes.js
  (price tags, calendar flip 30 NOV -> 1 DES, burst, crossed-out tag,
  free card) written; build.mjs syntax ok (1653 lines, voice.json
  injected).
- Look check: 5 stills 2.0/10.0/14.0/19.0/24.0 eyeballed. Two defects
  found and fixed: (1) bubble tail stabbed the small "$2/$10" tag
  (tag moved to LX 0.18 / LY 0.38), (2) burst text overflowed the
  starburst (r 170 -> 190, size 48u -> 36u). Re-still verified both
  fixed. Note: playwright npm package was missing after VM resets
  (browser cache survived in ~/.cache/ms-playwright); fixed with
  `npm i -g playwright` — global npm installs do NOT survive resets,
  expect to reinstall after the next one.
- Export renders/share.mp4 RUNNING (started ~17:21).
- Tanya Jawab #02 CANCELLED by user 17:17 ("ini gausah"): its reel
  render killed, blog JSON removed (was briefly live, now 404, no
  links ever published). No further Tanya Jawab action this slot.

## Checks to pass before posting
- [ ] review.mjs PASS (text, sound, story arc)
- [ ] ffprobe: 1080x1920, yuv420p, 30.0s
- [ ] stills eyeballed: price tags readable, no text cut, Piko logo
      correct (capsule stem + detached D-bowl, solid eye, no outline
      on yellow), burst clears caption strip
- [ ] posted.log anti-dobel check (episode #04 not already there)
