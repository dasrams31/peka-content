// =====================================================================
//  SCENES — Komik Peka #04 (30 detik): Gemini 4 Carbon naik 2x.
//  F2 morph chain, same moon -> sun morph as #03, morph at 12.0s.
//  Variant 'default', navy night + cream day, red price tags as the
//  visual hook. Scene 1: Piko happy with the small "$2 / $10" tag,
//  then the calendar flips 30 NOV -> 1 DES and the big "$4 / $20" tag
//  pops in with the burst "LOH, KOK NAIK?". Scene 2: the big tag
//  crossed out, then the free card "Gemini 3.8 Flash — GRATIS di AI
//  Studio", Piko happy beside it. The bubble tail runs down the clear
//  channel right of the cards to Piko's antenna (see morningTail,
//  same construction as #03). The story advances through the dialogue:
//  the night bubble swaps at every night line, the morning bubble
//  swaps at every morning line, and the caption strip carries one fact
//  per line (stripAt). Panel layouts are the #03 layouts verbatim
//  (same coordinates, same clearances, already verified).
//  Voice coupling (see voice/voice.json): night lines l1 1.20, l2
//  5.00, l3 8.58; morph 12.0; morning lines l4 12.84, l5 17.17,
//  l6 22.67. Bubbles pop at line start + 0.05s; strips switch at the
//  line start. If the script timing changes, update both.
//  Layout notes: every right-hand element ends at x <= 940 (phone UI
//  strip); the burst clears the caption strip (>= 30px) and the right
//  frame edge (>= 60px); the cards clear the bubble by 100px+ and the
//  caption strip by 350px+; Piko's column (x 770-958) never touches
//  the cards (end x 740) or the sun rays.
// =====================================================================
const MOON = () => [LX(0.80), LY(WIDE ? 0.20 : 0.17), 40 * UNIT];
const SUN = () => [LX(0.80), LY(WIDE ? 0.20 : 0.17), 80 * UNIT];
const RED = '#c1272d';     // episode accent: price tags, shock burst
const GREEN = '#3d7c46';   // free alternative
// (INK / PEKA_Y / PEKA_CREAM come from the style kit — do not redeclare.)

// A price tag card (white, ink outline), pops in at t0. price is drawn
// in `color`, sub in ink below it. `big` doubles the price size.
function priceTag(cx, cy, price, sub, t0, color, big) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, pSize = (big ? 64 : 48) * u, sSize = (big ? 30 : 26) * u;
  const w = Math.max(handW(price, pSize, 800), handW(sub, sSize, 700)) + 64 * u;
  const h = (big ? 150 : 120) * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 16), '#ffffff', { key: 'tag' + price, shadow: true, tear: 0, line: INK, lw: 6 * u });
  handText(price, cx - handW(price, pSize, 800) / 2, cy + (big ? 8 : 2) * u, pSize, color, { weight: 800, key: 'tagp' + price });
  handText(sub, cx - handW(sub, sSize, 700) / 2, cy + (big ? 52 : 42) * u, sSize, INK, { weight: 700, key: 'tags' + price });
  ctx.restore();
}
// Same card with a red strike line across it (the old price, crossed out).
function priceTagStrike(cx, cy, price, sub, t0) {
  priceTag(cx, cy, price, sub, t0, RED, true);
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, pSize = 64 * u, sSize = 30 * u;
  const w = Math.max(handW(price, pSize, 800), handW(sub, sSize, 700)) + 64 * u;
  const h = 150 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  ctx.strokeStyle = RED; ctx.lineWidth = 10 * u; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(cx - w / 2 + 12 * u, cy - h / 2 + 18 * u);
  ctx.lineTo(cx + w / 2 - 12 * u, cy + h / 2 - 18 * u); ctx.stroke();
  ctx.restore();
}
// A calendar card: "30 NOV" in ink until the flip, "1 DES" in red after.
// Pops in at t0 (5.05), flips at 8.63 (l3 start).
function calCard(cx, cy, t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, w = 300 * u, h = 120 * u;
  const flipped = TT >= 8.63;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(cx - w / 2, cy - h / 2, w, h, 16), '#ffffff', { key: 'cal', shadow: true, tear: 0, line: INK, lw: 6 * u });
  const str = flipped ? '1 DES' : '30 NOV';
  const col = flipped ? RED : INK;
  handText(str, cx - handW(str, 48 * u, 800) / 2, cy + 17 * u, 48 * u, col, { weight: 800, key: 'calt' });
  ctx.restore();
}
// The free-alternative card (white, ink outline, green sub-line),
// popping in at t0.
function freeCard(cy, title, sub, t0) {
  const k = popS(t0); if (k <= 0.01) return;
  const u = UNIT, cx = 396 * u, x0 = 52 * u, x1 = 740 * u, h = 148 * u;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  cut(rect(x0, cy - h / 2, x1 - x0, h, 12), '#ffffff', { key: 'free', shadow: true, tear: 0, line: INK, lw: 5 * u });
  handText(title, 176 * u, cy - 6 * u, 46 * u, INK, { weight: 700, key: 'freet' });
  handText(sub, 176 * u, cy + 52 * u, 32 * u, GREEN, { weight: 700, key: 'frees' });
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
  // the cheap price tag (far left, clear of the bubble tail) and the
  // calendar (right), one per night line
  priceTag(LX(0.18), LY(0.38), '$2 / $10', 'per 1 jt token', 1.25, INK, false);
  calCard(LX(0.76), LY(0.36), 5.05);
  // the doubled price tag (left, big, red) + the shock burst (lower right)
  priceTag(LX(0.24), LY(0.60), '$4 / $20', 'mulai 1 Des', 8.63, RED, true);
  comicBurst(LX(0.68), LY(0.66), 190 * u, 'LOH, KOK NAIK?', 36 * u, 9.3);
  // action lines around the hero: grow in one by one from the wake
  const hx = LX(0.46), hy = LY(0.52);
  comicActionLines(hx, hy, TIMELINE.cues.wake);
  // Piko: happy while the price is cheap, confused once the intro ends,
  // shocked (sweat) when the doubled tag lands
  const mood = TT < 5.05 ? 'happy' : 'confused';
  comicPiko(hx, hy, 1.0, mood);
  // the dialogue, one bubble per line: only the current line's bubble is
  // drawn (a later bubble pops over the earlier one, so drawing all of
  // them would stack hidden strings under the visible one and the review
  // would flag them as overlapping text). The swap is a hard cut + pop.
  // short tail to the top of Piko's antenna (hx-20, hy-290): a long tail
  // to the body reads as a black spike and clips the price tag.
  if (TT < 5.05) comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Gemini 4 Carbon lagi murah!', 44 * u, hx - 20 * u, hy - 290 * u, 1.25);
  else if (TT < 8.63) comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Harga perkenalan habis 30 Nov!', 44 * u, hx - 20 * u, hy - 290 * u, 5.05);
  else comicBubble(LX(0.46), LY(0.28), 840 * u, 130 * u, 'Naik dua kali lipat!', 44 * u, hx - 20 * u, hy - 290 * u, 8.63);
  comicPanelFrame();
  comicFlash(M1);
  yearTag('Naik 2x?');
  stripAt([[1.20, 'Dua dolar per sejuta token'], [5.00, 'Habis tiga puluh November'], [8.58, 'Naik dua kali lipat']]);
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
  morningTail(12.89);
  // the dialogue, one bubble per line (same gating as the night scene)
  if (TT < 17.22) comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, 'Cek pemakaian dulu!', 48 * u, LX(0.42), LY(0.27) + 55 * u, 12.89);
  else if (TT < 22.72) comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, 'Coba-coba? Pindah ke 3.8 Flash!', 48 * u, LX(0.42), LY(0.27) + 55 * u, 17.22);
  else comicBubble(LX(0.42), LY(0.27), 720 * u, 130 * u, 'Carbon atau pindah?', 48 * u, LX(0.42), LY(0.27) + 55 * u, 22.72);
  // the old price, crossed out (with l4), then the free alternative (with l5)
  priceTagStrike(LX(0.36), LY(0.40), '$4 / $20', 'mulai 1 Des', 12.89);
  freeCard(LY(0.56), 'Gemini 3.8 Flash', 'GRATIS di AI Studio', 17.22);
  comicPiko(LX(0.80), LY(0.60), 0.55, 'happy', M1);
  comicPanelFrame();
  comicFlash(M1);
  yearTag('peka.ai.id');
  stripAt([[12.84, 'Cek dulu sebelum tagihan kagetin'], [17.17, 'Gemini 3.8 Flash gratis di AI Studio'], [22.67, 'Kamu tetap pakai Carbon, atau pindah?']]);
}
