# LOG: Komik Peka #10 — Loyal Puli 1.5

## 2026-12-25 — build (cron peka-komik-peka, series.txt 10, batch habis)
- Topic: Loyal Puli 1.5 (Loyal AI, released 24 Dec 2026). 30B-class
  (27.85B) ternary build of Muse Glimmer 1.5 30B: 6.9 GB download vs
  55.71 GB at 16-bit (8x smaller), 131K-token context, thinking + tool
  calls, text only. Sources checked 25 Dec: loyal.ai release page,
  Hugging Face model card, xerj.org, technewslist.com. Not used before
  in this series; posted.log grep clean for episode #10 / Puli.
- Honest caveats in captions: ~90% of full-model scores is Loyal's own
  testing, no independent test yet; text only; needs Mac Apple silicon
  or CUDA GPU (or GGUF with special adjustments), short Mac chat peaked
  at 9.6 GB memory; special licence, not unrestricted. Try-step: cari
  Loyal Puli 1.5 di Hugging Face, cek ruang disk dan RAM, unduh 6,9 GB
  (no install command, no link anywhere).
- Design different from #09: deep teal night #0b2e2a + mint moon, size
  tag 6,9 GB + burst "MENYUSUT 8x?!" instead of violet + price tag,
  morph 12.0s.
- Playwright global wiped twice (start + VM restart mid-export);
  npm i -g playwright@latest (1.66.1) fixed still/review both times.
  edge-tts via ~/workspace/piko-app/venv/bin/python, no retries needed.
- First export review: narration density FAIL (l4 3.76, l5 3.62 w/s).
  Shortened l4/l5, l4 re-generated at -10% (3.23 w/s), rebuilt and
  re-exported. VM restart killed the share encode (moov missing);
  share.mp4 re-encoded once from the new final.mp4 with the same
  ffmpeg params (libx264 crf 24 preset slow, yuv420p, aac 192k).
- ffprobe PASS: h264 1080x1920 yuv420p 30.000s. review.mjs PASS:
  narration density PASS, story arc PASS, TEXT PASS (0 cut-off/overlap),
  dead beats PASS, loudness -14.2 LUFS.
- Look check 6 stills + contact sheet eyeballed clean: burst fits,
  size tag clear, Piko logo correct, no clipped text.
- Cover (renders/cover.jpg, frame 2s) + 6 Threads stills extracted at
  2.5/6.5/10.3/14.5/18/21.5s (beat-aligned shifts from 1/6/11/16/21/26
  to avoid pop/morph captures), contact sheet eyeballed clean.
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook angka,
  caption mandiri, langkah coba konkret, pertanyaan pilihan paksa,
  follow + gabung, tanpa link, tanpa perintah install, tanpa em-dash,
  Threads 35 kata tepat 1 #AI. posted.log: episode #10 not present.
- POSTING PENDING (body rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 10; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 since 17 Nov, intermittent; verify live before
  any retry.

## Checks to pass before posting
- [x] review.mjs PASS (text, narration, story arc)
- [x] ffprobe: 1080x1920, yuv420p, 30.000s
- [x] stills eyeballed: burst fits, size tag clear, Piko logo correct
- [x] posted.log anti-dobel check (episode #10 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel
      6 still + FB reel, approval cards. Worker must NOT post.
- [ ] story IG + FB via share_story.py after feed posting verified
- [ ] series.txt 10 -> 11 ONLY after posting succeeds
