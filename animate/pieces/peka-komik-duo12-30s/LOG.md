# LOG: Komik Peka #11 — Duo 1.2

## 2026-12-28 — build (cron peka-komik-peka, series.txt 11, batch habis)
- Topic: Duo 1.2 (inclusionAI / Ant Group, weights released 28 Dec
  2026). Full-duplex audio-visual avatar: perceives camera + mic while
  responding, natural turn-taking, can be interrupted, answers about
  what it sees; team shows frames from one 3-hour session with face
  and background consistent. Sources checked 28 Dec: github.com/
  inclusionAI/Duo (official), neurohive.io, ailerondaily.com.
  Not used before in this series; posted.log grep clean for #11 / Duo.
- Honest caveats in captions: 3-hour evidence is the team's own
  frames, no independent run; needs a server with 8 NVIDIA GPUs and
  ~154 GB of weights, not a laptop toy; weights under MiniMax H3
  Community License excluding US/EU/UK/South Korea. Try-step: cari
  Duo 1.2 di Hugging Face, cek kebutuhan GPU dulu (no install
  command, no link anywhere).
- Design different from #10: deep indigo night #241040 + pink moon,
  3 JAM tag + burst "NGGAK PUTUS?!" instead of teal + size tag,
  morph 12.0s.
- Playwright global wiped again; npm i -g playwright@latest fixed
  still/export. edge-tts flaky (NoAudioReceived on several lines,
  retried; l3 wording changed to "Keluar dua delapan Desember.").
  l1/l6 re-generated at -20%, l4/l5 at -10% for narration density.
- ffprobe PASS: h264 1080x1920 yuv420p 30.000s, aac. review.mjs
  PASS: narration density PASS (max 3.12 w/s), story arc PASS,
  TEXT PASS (0 cut-off/overlap), dead beats PASS, loudness
  -13.8 LUFS.
- Look check 6 stills eyeballed clean: burst fits, 3 JAM tag clear,
  Piko logo correct, no clipped text.
- Cover (renders/cover.jpg, frame 2s) + 6 Threads stills extracted
  at 2.5/6.5/10.3/14.5/18/21.5s (beat-aligned shifts from
  1/6/11/16/21/26 to avoid pop/morph captures).
- Captions written (caption-{threads,ig,fb,tiktok}.txt): hook angka
  3 jam, caption mandiri, langkah coba konkret, pertanyaan pilihan
  paksa, follow + gabung, tanpa link, tanpa perintah install, tanpa
  em-dash, Threads 40 kata tepat 1 #AI. posted.log: episode #11 not
  present.
- POSTING PENDING (body rule: posting HANYA dari chat interaktif,
  kartu approval): IG reel + Threads carousel 6 still + FB reel belum
  tayang. series.txt stays 11; posted.log NOT written. Package handed
  to main agent with exact commands + TikTok package.
  FB warning: gate 403 since 17 Nov, intermittent; verify live before
  any retry. Threads warning: media from cron worker can be rejected
  ("authenticated Hatch workspace"); if that error appears, media is
  already in threads-carousel/ subfolder, post from main chat.

## Checks to pass before posting
- [x] review.mjs PASS (text, narration, story arc)
- [x] ffprobe: 1080x1920, yuv420p, 30.000s
- [x] stills eyeballed: burst fits, 3 JAM tag clear, Piko logo correct
- [x] posted.log anti-dobel check (episode #11 not already there)
- [ ] posting from MAIN CHAT (interactive): IG reel + Threads carousel
      6 still + FB reel, approval cards. Worker must NOT post.
- [ ] story IG + FB via share_story.py after feed posting verified
- [ ] series.txt 11 -> 12 ONLY after posting succeeds
