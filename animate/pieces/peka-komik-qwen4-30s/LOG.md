# LOG: Komik Peka #06 — Qwen4 ingat 1 juta token

## 2026-12-13 — build (cron peka-komik-peka, series.txt 6, batch habis)
- Topic: Qwen4-35B-A3B (Alibaba, weights 3 Des, announced 4 Des 2026,
  Apache 2.0, multimodal, native 1,048,576-token context, 35B total /
  ~3B active). Verified from freshsynapse, datafloq, techorcoffee,
  webreon coverage read 13 Dec 2026. Not used before in this series
  (#01 Fable, #02 DeepSeek, #03 tier-list, #04 Gemini Carbon, #05
  Molmo 3); posted.log grep clean for Qwen4.
- Honest caveat on screen + captions: 4-bit build needs roughly
  21-25 GB memory, stated as "RAM 24 GB ke atas", not any laptop.
  Try-step: cek RAM, buka LM Studio, cari Qwen4 (no install command
  in captions, no link anywhere).
- Playwright global + browser cache wiped again (VM restart):
  npm i -g playwright, first chromium download failed, retry of
  chromium-headless-shell succeeded; meta-chromium cannot substitute
  (Hatch WebGL policy error).
- Voice: 6 takes edge-tts ArdiNeural; l6 re-generated at -15% after
  review flagged narration density 3.70 w/s, now 3.15 w/s PASS.
  Morph 12.0s inside l3 end 10.94 / l4 start 12.44 gap.
- Look check 6 stills eyeballed: burst "DI LAPTOP?!" fits, RAM tag
  clears bubble and card, laptop + meter readable, Piko logo correct.
- Export share.mp4 done; ffprobe PASS 1080x1920 yuv420p h264 24fps
  30.016s. review.mjs PASS: cuts/morphs on grid, narration density
  PASS, story arc PASS, TEXT PASS (0 cut-off/overlap), dead beats
  PASS, loudness -14.1 LUFS. SOUND diagnostic only (wake motif
  loudest in score stem, inaudible at -60 dB under voice), same as
  #03/#04/#05.
- Cover (renders/cover.jpg, frame 1s) + 6 Threads stills extracted;
  still 04 shifted 16s -> 17s and still 05 21s -> 20s (beat-boundary
  captures), contact sheet eyeballed clean.
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook angka,
  caption mandiri, langkah coba konkret, pertanyaan pilihan paksa,
  follow + gabung, tanpa link, tanpa perintah install, tanpa em-dash,
  Threads tepat 1 #AI (45 kata). posted.log: episode #06 not present.
- POSTING PENDING (worker rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 6; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 since 17 Nov, still failing 12-13 Dec across
  pillars; expect FB to hit the gate, verify live before any retry.

## Checks to pass before posting
- [x] review.mjs PASS (text, narration, story arc)
- [x] ffprobe: 1080x1920, yuv420p, 30.016s
- [x] stills eyeballed: burst fits, RAM tag clear, Piko logo correct
- [x] posted.log anti-dobel check (episode #06 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel
      6 still + FB reel, approval cards. Worker must NOT post.
- [ ] series.txt 6 -> 7 ONLY after posting succeeds
