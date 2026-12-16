# LOG: Komik Peka #07 — Lyria 4 humming jadi lagu

## 2026-12-16 — build (cron peka-komik-peka, series.txt 7, batch habis)
- Topic: Lyria 4 (Google DeepMind, announced 15 Dec 2026, official
  blog.google read 16 Dec). Song up to 5 minutes from your own
  humming/recording, single stem/section edit, rolling out in Flow
  Music + Gemini API + AI Studio + Gemini app (AI Ultra preview).
  Not used before in this series (#01 Fable, #02 DeepSeek, #03
  tier-list, #04 Gemini Carbon, #05 Molmo 3, #06 Qwen4); posted.log
  grep clean for episode #07 / Lyria.
- Honest caveats in captions: access rolls out in stages, varies by
  product/region; Gemini app preview AI Ultra only; NO "gratis" claim.
  Try-step: buka Flow Music, upload humming pendek (no install
  command in captions, no link anywhere).
- Design different from #06: burgundy night + pink moon, studio
  waveform card + stem meter instead of laptop + RAM meter, morph
  moved to 10.0s to fit voice timing.
- Playwright global wiped again (VM restart): npm i -g playwright;
  tools need NODE_PATH=$(npm root -g). edge-tts via
  ~/workspace/piko-app/venv/bin/edge-tts (~/.local/bin one is broken).
- Voice: 6 takes ArdiNeural; l1 re-generated -12% (3.64 -> 3.21 w/s),
  l6 -20% (4.24 -> 3.39 w/s). Morph 10.0s inside l3 end 8.94 / l4
  start 11.14 gap.
- Look check 6 stills eyeballed: burst "JADI LAGU?!" fits, stem tag
  clears bubble and card, waveform readable, Piko logo correct.
- Export share.mp4 done; ffprobe PASS 1080x1920 yuv420p h264 24fps
  30.016s. review.mjs PASS: narration density PASS, story arc PASS,
  TEXT PASS (0 cut-off/overlap), dead beats PASS, loudness -14.0
  LUFS. SOUND diagnostic only (wake motif loudest in score stem,
  inaudible at -60 dB under voice), same as #03-#06.
- Cover (renders/cover.jpg, frame 2s so bubble + tag are in) + 6
  Threads stills extracted at 2/5/8/12/16/21s (beat-aligned shifts
  from 1/6/11/16/21/26 to avoid pop/morph captures), contact sheet
  eyeballed clean.
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook angka,
  caption mandiri, langkah coba konkret, pertanyaan pilihan paksa,
  follow + gabung, tanpa link, tanpa perintah install, tanpa em-dash,
  Threads tepat 1 #AI. posted.log: episode #07 not present.
- POSTING PENDING (body rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 7; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 since 17 Nov, still failing 12-14 Dec across
  pillars; expect FB to hit the gate, verify live before any retry.

## Checks to pass before posting
- [x] review.mjs PASS (text, narration, story arc)
- [x] ffprobe: 1080x1920, yuv420p, 30.016s
- [x] stills eyeballed: burst fits, stem tag clear, Piko logo correct
- [x] posted.log anti-dobel check (episode #07 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel
      6 still + FB reel, approval cards. Worker must NOT post.
- [ ] series.txt 7 -> 8 ONLY after posting succeeds
