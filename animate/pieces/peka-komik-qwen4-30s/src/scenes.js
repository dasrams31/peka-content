// =====================================================================
//  SCENES — Komik Peka #05 (30 detik): Molmo 3 ngukur jarak dari foto.
//  F2 morph chain, same moon -> sun morph as #03/#04, morph at 12.0s.
//  Variant 'default', deep-teal night + cream day, blue depth lines as
//  the visual hook. Scene 1: Piko happy with the "4B / 8B" tag, then
//  the "3 DES" date card and the big "0,8 m" distance tag pop in with
//  the burst "TAHU JARAKNYA?!". Scene 2: a desk photo card (mug, books,
//  plant) where blue depth lines + distance tags appear at l5, then the
//  demo card "Ai2 Playground — Demo gratis di browser", Piko happy
//  beside it. The bubble tail runs down the clear channel right of the
//  cards to Piko's antenna (see morningTail, same construction as
//  #03/#04). The story advances through the dialogue: the night bubble
//  swaps at every night line, the morning bubble swaps at every morning
//  line, and the caption strip carries one fact per line (stripAt).
//  Panel layouts are the #04 layouts verbatim (same coordinates, same
//  clearances, already verified), except the morning cards: the photo
//  card (y 683-1083) replaces the crossed-out price tag and the demo
//  card moves to LY 0.62 (y 1116-1264) so it clears the photo.
//  Voice coupling (see voice/voice.json): night lines l1 ~1.20,
//  l2 ~5.37, l3 ~9.26; morph 12.0; morning lines l4 ~12.85,
//  l5 ~16.71, l6 ~20.32. Bubbles pop at line start + 0.05s; strips
//  switch at the line start. If the script timing changes, update both.
//  Layout notes: every right-hand element ends at x <= 940 (phone UI
//  strip); the burst clears the caption strip (>= 30px) and the right
//  frame edge (>= 60px); the cards clear the bubble by 100px+ and the
//  caption strip by 150px+; Piko's column (x 770-958) never touches
//  the cards (end x 740) or the sun rays.
// =====================================================================
const MOON = () => [LX(0.80), LY(WIDE ? 0.20 : 0.17), 40 * UNIT];
const SUN = () => [LX(0.80), LY(WIDE ? 0.20 : 0.17), 80 * UNIT];
const BLUE = '#7c3aed';    // episode accent: laptop screen, RAM meter
const GREEN = '#c2410c';   // try card sub-line
// (INK / PEKA_Y / PEKA_CREAM come from the style kit — do not redeclare.)

// A small tag card (white, ink outline), pops in at t0. text is drawn
// in `color`, sub in ink below it. `big` doubles the text size.
function tagCard(cx, cy, text, sub, t0, color, big) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, pSize = (big ? 64 : 48) * u, sSize = (big ? 30 : 26) * u;
  const w = Math.max(handW(text, pSize, 800), handW(sub, sSize, 700)) + 64 * u;
  const h = (big ? 150 : 120) * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 16), '#ffffff', { key: 'tag' + text, shadow: true, tear: 0, line: INK, lw: 6 * u });
  handText(text, cx - handW(text, pSize, 800) / 2, cy + (big ? 8 : 2) * u, pSize, color, { weight: 800, key: 'tagp' + text });
  handText(sub, cx - handW(sub, sSize, 700) / 2, cy + (big ? 52 : 42) * u, sSize, INK, { weight: 700, key: 'tags' + text });
  ctx.restore();
}
// A date card: "3 DES" in ink. Pops in at t0 (5.42, with l2).
function dateCard(cx, cy, t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, w = 300 * u, h = 120 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 16), '#ffffff', { key: 'date', shadow: true, tear: 0, line: INK, lw: 6 * u });
  handText('4 DES', cx - handW('4 DES', 48 * u, 800) / 2, cy + 17 * u, 48 * u, INK, { weight: 800, key: 'datet' });
  ctx.restore();
}
// The demo card (white, ink outline, green sub-line), popping in at t0.
function demoCard(cy, title, sub, t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, cx = 396 * u, x0 = 52 * u, x1 = 740 * u, h = 148 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(x0, cy - h / 2, x1 - x0, h, 12), '#ffffff', { key: 'demo', shadow: true, tear: 0, line: INK, lw: 5 * u });
  handText(title, 176 * u, cy - 6 * u, 46 * u, INK, { weight: 700, key: 'demot' });
  handText(sub, 176 * u, cy + 52 * u, 32 * u, GREEN, { weight: 700, key: 'demos' });
  ctx.restore();
}
// The desk photo card (morning): a white-framed photo of a messy desk
// (mug, books, plant on a wooden table). Pops in at t0 (12.90, with
// l4). At tDepth (16.76, with l5) blue dashed depth lines grow from a
// viewpoint dot at the photo's bottom centre to the mug and the books,
// with small distance tags above each object. Photo interior:
// x 92-700, y 699-1067; table top at y 950.
function photoCard(t0, tDepth) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, cx = 396 * u, cy = LY(0.46), w = 640 * u, h = 400 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 12), '#ffffff', { key: 'photo', shadow: true, tear: 0, line: INK, lw: 5 * u });
  // laptop on a desk: screen with chat lines, base below
  ctx.fillStyle = '#e9e2f5'; ctx.fillRect(92 * u, 699 * u, 608 * u, 251 * u);
  ctx.fillStyle = '#b98a5e'; ctx.fillRect(92 * u, 950 * u, 608 * u, 117 * u);
  cut(rect(196 * u, 730 * u, 400 * u, 250 * u, 10), '#241433', { key: 'lapscreen', shadow: false, tear: 0, line: INK, lw: 5 * u });
  ctx.fillStyle = '#ffffff'; ctx.fillRect(220 * u, 758 * u, 240 * u, 26 * u);
  ctx.fillStyle = BLUE; ctx.fillRect(332 * u, 800 * u, 240 * u, 26 * u);
  ctx.fillStyle = '#ffffff'; ctx.fillRect(220 * u, 842 * u, 180 * u, 26 * u);
  handText('Qwen4', 220 * u, 940 * u, 40 * u, '#ffd60a', { weight: 800, key: 'lapname' });
  cut(rect(160 * u, 980 * u, 472 * u, 34 * u, 8), '#3a3a3a', { key: 'lapbase', shadow: false, tear: 0, line: INK, lw: 4 * u });
  ctx.restore();
  // the depth reveal (l5): dashed lines + distance tags
  const kd = popS(tDepth); if (kd <= 0.01) return;
  ctx.save();
  // RAM meter under the laptop base
  ctx.fillStyle = '#ffffff'; ctx.fillRect(196 * u, 1030 * u, 400 * u, 30 * u);
  ctx.strokeStyle = INK; ctx.lineWidth = 4 * u; ctx.strokeRect(196 * u, 1030 * u, 400 * u, 30 * u);
  ctx.fillStyle = BLUE; ctx.fillRect(200 * u, 1034 * u, 300 * u, 22 * u);
  depthTag(396 * u, 640 * u, 'RAM 24 GB', tDepth);
  ctx.restore();
}
// A small distance tag (white, blue text), pops in at t0.
function depthTag(cx, cy, text, t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, size = 30 * u;
  const w = handW(text, size, 800) + 32 * u, h = 44 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 8), '#ffffff', { key: 'dtag' + text, shadow: true, tear: 0, line: BLUE, lw: 4 * u });
  handText(text, cx - handW(text, size, 800) / 2, cy + 11 * u, size, BLUE, { weight: 800, key: 'dtagt' + text });
  ctx.restore();
}
// Morning bubble tail, drawn BEFORE the bubble so the bubble rect covers
// the tail's base inside the body (same construction as comicBubble's own
// tail). Base (750,570)-(805,570) sits inside the bubble (x 94-814,
// y 453-583); the tail emerges from the bottom edge at y 583 and runs
// straight down the clear channel right of the cards (cards end x 740;
// the tail's left edge is x 760 at the top, x 799 at the bottom) to a
// tip at (853,960), on Piko's antenna axis (ball centre x 853), 15-31px
// above the antenna ball top (975-991 with the idle bob), so it points
// at Piko without touching the ball. Same popS(t0) transform about the
// bubble centre as comicBubble, so tail and bubble pop in together.
function morningTail(t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, cx = LX(0.42), cy = LY(0.27);
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut([[750 * u, 570 * u], [853 * u, 960 * u], [805 * u, 570 * u]], '#ffffff', { key: 'btailfix-morning', shadow: false, tear: 0, line: INK, lw: 7 * u });
  ctx.restore();
}
// The caption strip follows the voice: one fact per line. pairs are
// [line-start-time, text]; the latest one at or before TT wins.
function stripAt(pairs) {
  let cur = pairs[0][1];
  for (const [t0, str] of pairs) if (TT >= t0) cur = str;
  capStrip(cur);
}
function sceneNight() {
  const u = UNIT, [mx, my, mr] = MOON();
  comicGround('night');
  comicHalftone(LX(0.62), LY(0.02), W, LY(0.3), 46 * u, 7 * u, 'rgba(255,255,255,0.35)');
  cut(ellipsePts(mx, my, mr, mr, 0, 30), COMIC.accent2, { key: 'moon', line: INK, lw: 6 * u });
  // the sizes tag (far left, clear of the bubble tail) and the release
  // date (right), one per night line
  tagCard(LX(0.18), LY(0.38), '1 JUTA', 'token konteks', 1.25, INK, false);
  dateCard(LX(0.76), LY(0.36), 5.04);
  // the distance tag (left, big, blue) + the shock burst (lower right)
  tagCard(LX(0.24), LY(0.60), '35B', '3B yang aktif', 8.92, BLUE, true);
  comicBurst(LX(0.68), LY(0.66), 190 * u, 'DI LAPTOP?!', 34 * u, 9.6);
  // action lines around the hero: grow in one by one from the wake
  const hx = LX(0.46), hy = LY(0.52);
  comicActionLines(hx, hy, TIMELINE.cues.wake);
  // Piko: happy while the news is fresh, confused once the distance
  // claim lands, still confused (sweat) when the tag proves it
  const mood = TT < 5.04 ? 'happy' : 'confused';
  comicPiko(hx, hy, 1.0, mood);
  // the dialogue, one bubble per line: only the current line's bubble is
  // drawn (a later bubble pops over the earlier one, so drawing all of
  // them would stack hidden strings under the visible one and the review
  // would flag them as overlapping text). The swap is a hard cut + pop.
  // short tail to the top of Piko's antenna (hx-20, hy-290): a long tail
  // to the body reads as a black spike and clips the distance tag.
  if (TT < 5.04) comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Qwen4 ingat 1 juta token!', 44 * u, hx - 20 * u, hy - 290 * u, 1.25);
  else if (TT < 8.92) comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Teks, gambar, video dibaca!', 44 * u, hx - 20 * u, hy - 290 * u, 5.04);
  else comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Rilis 4 Des, gratis diunduh!', 44 * u, hx - 20 * u, hy - 290 * u, 8.92);
  comicPanelFrame();
  comicFlash(M1);
  yearTag('1 juta token?');
  stripAt([[1.20, 'Ingatannya satu juta token'], [4.99, 'Teks, gambar, video sekaligus'], [8.87, 'Gratis diunduh']]);
}
function sceneMorning() {
  const u = UNIT, [sx, sy, sr] = SUN();
  comicGround('day');
  comicHalftone(0, LY(0.68), LX(0.4), H, 46 * u, 7 * u, 'rgba(20,18,16,0.25)');
  cut(ellipsePts(sx, sy, sr, sr, 0, 36), COMIC.accent, { key: 'sun', line: INK, lw: 6 * u });
  comicRays(sx, sy, sr, 10);
  // the episode motif (default: small accent star), top centre-right,
  // clear of the year tag (ends x 542) and the sun (starts x 784)
  comicMotif(LX(0.62), LY(0.10), 0.8, M1 + 0.3);
  // the speech bubble FIRST, with its built-in tail hidden inside the
  // bubble body: the tip sits at the bubble centre, 10px above its
  // bottom edge, so the bubble rect (drawn after the tail by
  // comicBubble) covers it completely. The visible tail is morningTail(),
  // drawn just before the bubble down the clear channel right of the
  // cards. Bubble body (y 453-583) never touches the cards (from 694).
  morningTail(12.49);
  // the dialogue, one bubble per line (same gating as the night scene)
  if (TT < 16.02) comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, 'Cek RAM laptopmu dulu!', 48 * u, LX(0.42), LY(0.27) + 55 * u, 12.49);
  else if (TT < 20.71) comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, '24 GB ke atas, gas coba!', 48 * u, LX(0.42), LY(0.27) + 55 * u, 16.02);
  else comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, 'Laptop atau PC gaming?', 48 * u, LX(0.42), LY(0.27) + 55 * u, 20.71);
  // the desk photo (with l4), its depth reveal (with l5), then the demo card (with l5)
  photoCard(12.49, 16.02);
  demoCard(LY(0.62), 'LM Studio', 'Cari Qwen4, cek RAM dulu', 16.02);
  comicPiko(LX(0.80), LY(0.60), 0.55, 'happy', M1);
  comicPanelFrame();
  comicFlash(M1);
  yearTag('peka.ai.id');
  stripAt([[12.44, 'Butuh RAM 24 GB ke atas'], [15.97, 'Buka LM Studio, cari Qwen4'], [20.66, 'Kamu tim yang mana?']]);
}
