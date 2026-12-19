# LOG: Komik Peka #08 — Glimmer 1.5 jalan lokal

## 2026-12-19 — build (cron peka-komik-peka, series.txt 8, batch habis)
- Topic: Muse Glimmer 1.5 (Meta, released 18 Dec 2026). 30B dense
  multimodal open-weight, Apache 2.0, weights on Hugging Face +
  dev.meta.ai, INT4/NVFP4 4-bit checkpoints, 1M-token context in 32GB
  RAM (24GB GPU about 512K), runs locally on one consumer GPU/Mac.
  Sources checked 19 Dec: allthingsmuse.com, llmsranked.com,
  toolworthy.ai, informopedia.com (citing Meta release post + HF model
  card). Not used before in this series; posted.log grep clean for
  episode #08 / Glimmer.
- Honest caveats in captions: full precision about 59GB, realistic
  path is 4-bit weights; 16GB RAM not enough; Meta does not serve it
  on its own API at launch. Try-step: cek RAM laptop, unduh bobot
  4-bit di Hugging Face (no install command, no link anywhere).
- Design different from #07: navy night + mint moon, laptop card with
  code bars + RAM meter instead of studio waveform, morph 10.0s.
- Playwright global wiped twice (VM restart mid-export truncated
  share.mp4; re-encoded share from intact final.mp4 with the export
  tool's own ffmpeg line, no re-render). edge-tts via
  ~/workspace/piko-app/venv/bin/edge-tts.
- Voice: 6 takes ArdiNeural; l6 re-generated -25% (3.61 -> 3.19 w/s).
  Morph 10.0s inside l3 end 9.14 / l4 start 11.34 gap.
- Look check 6 stills eyeballed: burst "JALAN LOKAL?!" fits, Apache
  tag clears bubble and card, laptop readable, Piko logo correct.
- Export share.mp4 done; ffprobe PASS 1080x1920 yuv420p h264 30.016s.
  review.mjs PASS: narration density PASS, story arc PASS, TEXT PASS
  (0 cut-off/overlap), dead beats PASS, loudness -13.7 LUFS. SOUND
  diagnostic only (wake motif loudest in score stem, inaudible at
  -60 dB under voice), same as #03-#07.
- Cover (renders/cover.jpg, frame 2s) + 6 Threads stills extracted at
  2/5.5/8.5/12.5/16/19s (beat-aligned shifts from 1/6/11/16/21/26 to
  avoid pop/morph captures), contact sheet eyeballed clean.
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook angka,
  caption mandiri, langkah coba konkret, pertanyaan pilihan paksa,
  follow + gabung, tanpa link, tanpa perintah install, tanpa em-dash,
  Threads tepat 1 #AI. posted.log: episode #08 not present.
- POSTING PENDING (body rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 8; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 since 17 Nov, intermittent; verify live before
  any retry.

## Checks to pass before posting
- [x] review.mjs PASS (text, narration, story arc)
- [x] ffprobe: 1080x1920, yuv420p, 30.016s
- [x] stills eyeballed: burst fits, Apache tag clear, Piko logo correct
- [x] posted.log anti-dobel check (episode #08 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel
      6 still + FB reel, approval cards. Worker must NOT post.
- [ ] series.txt 8 -> 9 ONLY after posting succeeds
