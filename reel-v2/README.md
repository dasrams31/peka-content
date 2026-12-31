# reel-v2 - Voiceover-led reels for Peka AI

A second reel system next to the v1 template reels (15-16s, music-led).
Reel-v2 is built for the longer voiceover-led explainer format: 45-60s,
one Indonesian voiceover driving the reel, word-by-word karaoke captions
synced to real TTS word boundaries, anime poster visuals (bright Peka
yellow, black type, orange accents; user order 31 Dec 2026), plus a low
background music bed (one track per edition, picked from the brand
music lanes in `~/workspace/peka-content/brand/music/`; see "Music"
below). The bed sits under the voiceover and never competes with it.

ADOPTED 13 Nov 2026 (user order, after demo v3): the voiceover reel
is now part of the template for NEW AI MODEL NEWS editions
(`peka-model-watch` builds one per verified flagship release, theme
`peka-yellow`, v3 spec) AND the weekly series `AI Pekan Ini`
(`peka-weekly-ai`, Sundays 16:00, latest-AI news alternating with
AI tutorials). The 15s music-led reel is retired for model editions;
the voiceover reel is the IG/FB/TikTok reel there. SPILL and the
other running pillars keep the v1 format.

## What is in here

- `themes.json` - the themes. Each theme is a full color config.
  `anime-yellow` is the default for new editions (31 Dec 2026 redesign):
  bright Peka yellow poster, black type, orange biggest number, white
  rounded cards, halftone dots, sparkles, real Peka logo lockup
  (`assets/peka-logo.png`, copied from `brand/peka-avatar-1080.png`).
  Its hook (opening/cover) and close scenes use the 2027 reference-card
  layout (`panel: "1"` in the theme): the tall adult full-body
  anime character in the long cream skirt hugging the P mascot
  (`assets/peka-anime-character-fullbody-adult-tall.png`, cropped
  from the transparent
  `brand/peka-anime-character-fullbody-adult-tall.png`) fills the
  right third over a cream curved shape, head to shoes with the
  shoes anchored at the canvas bottom edge, headline/sub/follow/
  shortlink narrow to the left column, and the karaoke band narrows
  to the left column so captions never clash with the character.
  The panel springs in
  from the right, breathes on a sine, and exits faster than it
  entered; the Piko mascot steps aside on those two scenes and keeps
  presenting the middle scenes. Sample stills:
  `stills/anime-panel-opening.png`, `stills/anime-panel-closing.png`
  (spec `stills/anime-panel-sample-spec.json`).
  Old themes stay renderable: `dark-grid`, `peka-yellow` (yellow on
  black), `navy-tech`, `rute-green`. `build_reel.py` defaults to
  `anime-yellow`, or the spec `theme_name` when set; `--theme` wins.
- `scene.html` - the single 1080x1920 stage template. Theme comes in as
  CSS variables. `buildScene(spec)` builds the scenes, `renderAt(t)`
  draws one deterministic frame: scene stagger, bar growth, mascot bob,
  karaoke line + active-word highlight, progress bar.
- `tts.py` - Edge TTS anime female voice `id-ID-GadisNeural` pitch +25Hz rate +15% (user order 31 December 2026, replacing the old male ArdiNeural; Indonesian voice, not Japanese),
  `boundary='WordBoundary'` so every word gets a real measured
  start/end. One synthesis per scene, joined with 0.3s silence gaps.
  Writes `narration.mp3`, `words.json`, `narration.txt`.
  Run with the Piko venv python (edge-tts lives there).
- `render.py` - Playwright frame renderer (megumi venv python,
  chromium_headless_shell-1243). Same deterministic pattern as the
  HM reel builder: `renderAt(t)` per frame, scale 2.0 = 2160x3840.
  Also has a `--still <t> <out.jpg>` mode for theme comparison.
- `encode.py` - ffmpeg: frames + narration to h264 2160x3840 yuv420p
  + aac, faststart; cover jpg from t=1s.
- `build_reel.py` - orchestrator: spec -> TTS -> pick music track ->
  render -> encode -> ffprobe verify (h264, 2160x3840, yuv420p, aac,
  45-60s) -> delete frames. Writes `track.txt` in the out dir (full
  music path + display title) for the caption music credit.
- `demo-hydrogen/` - the demo edition (Gemini 4 Hydrogen, dark-grid).
  v1: flat Piko mascot, fixed bottom-right, voiceover aku/kamu +15%.
- `demo-hydrogen-v2/` - the same topic, second demo: anime Piko
  character that talks (two mouth states synced to the voiceover),
  per-scene mascot positions, voiceover register "lo" at +25%.
- `demo-hydrogen-v3/` - the same topic, third demo (user feedback on
  v2): karaoke shows punctuation and never merges two sentences in
  one line, theme `peka-yellow`, the character changes pose per scene
  (wave / present / base) plus CSS body motion (lean, squash-stretch,
  pose-change pop) so the hands and body move too.
- `assets/character/` - the talking character (see below).
- `stills/` - hook-scene stills for the other two themes (v1), plus
  the anime-panel opening/beat/closing samples above.

## Talking character (v2)

`assets/character/` holds the anime version of the Piko mascot
(yellow letter-P body, one big eye, antenna, Piko yellow #FFD60A):

- `piko-anime-closed.png` - mouth closed (small smile), 804x1365,
  transparent background.
- `piko-anime-open.png` - mouth open (talking), same size, same
  crop box as the closed state, so swapping frames never jitters.
- `process_character.py` - how the two PNGs were made from the
  generated art: flood-fill the connected near-black background to
  transparent, crop both states with one union bounding box.
  (Raw generations are the `media-generation-*.png` files in the
  same folder.)

How it works in `scene.html`: the mascot is a container with the two
images stacked; `renderAt(t)` shows the open state while a word is
being spoken (word boundaries from `words.json`, with a 0.02s lead
and 0.06s tail so the mouth does not flicker on tiny gaps) and the
closed state in pauses, plus a gentle bob and a 1.035x swell while
speaking. Both images are preloaded in `buildScene`, so the toggle
never waits on a load mid-render.

Per-scene position: each scene in `spec.json` can carry
`mascot: {side: "right"|"left", bottom: <px>, width: <px>,
left|right: <px>, flip: <bool>}`. `flip` mirrors the character so
it faces the content when it sits on the left. Without a `mascot`
field the scene falls back to the v1 spot (right, bottom 470,
width 210). Demo v2 positions: hook right-bottom large (260),
stat/bars/xhigh left-bottom small (160-170, flipped), compare
right-bottom small (170), close right-center (bottom 620, 180).
Check a still per scene before a full render; the mascot must never
cover text, bars, or the shortlink chip.

### Swapping the character

To use a different presenter later (e.g. an anime girl/boy), drop
two same-size, same-crop PNGs (mouth closed + mouth open,
transparent background) into `assets/character/` and point the spec
at them:

```json
"character": {
  "closed": "assets/character/my-girl-closed.png",
  "open": "assets/character/my-girl-open.png",
  "aspect_ratio": 1.5
}
```

`aspect_ratio` is height / width of the art (the anime Piko is
1.6978 in v2, 1.6729 in v3). If both states use the SAME file
(closed == open), the mouth never changes but the bob + pulse still
animate, which is the fallback when two consistent states cannot be
produced.

## Poses + body motion (v3)

The v2 character only moved its mouth. v3 adds poses and body
motion so the hands and body move too:

- `assets/character/piko-anime-{base,wave,present}-{closed,open}.png` -
  three poses x two mouth states, all sharing ONE union crop box
  (957x1601, aspect 1.6729), built by `process_character_v3.py`
  from the v2 art plus two generated pose edits (wave = one arm
  raised, present = both arms open). The script normalizes size and
  position first: the v2 square raw frames the character smaller
  (~1333 px bbox height) and right-shifted versus the portrait pose
  edits (~1564 px), so every state is scaled to the tallest bbox
  height and translated so all bbox centres land on one point
  before the union crop. Without this step a pose swap visibly jumps
  in size and position. After normalization the six bboxes agree to
  within ~13 px. The raw generations are the `media-generation-*.png`
  files in the same folder.
- `spec.json` carries `character.poses` and each scene carries
  `pose: "base"|"wave"|"present"` (v3 demo: hook wave, stat present,
  bars base, compare base, xhigh present, close wave). `scene.html`
  builds all six images in `buildScene` (preloaded) and toggles
  `(pose, talking)` only when it changes, same cached-write rule as
  the mouth state.
- CSS body motion, also in `scene.html` `renderAt`: a gentle lean
  while talking (rotate +-2deg, 1.4 rad/s), a squash-stretch pulse
  on the speech rhythm (scaleY 1 +- 0.012 at 7 rad/s), and a
  pose-change pop (scale 0.94 -> 1.0 over the first 0.35s of a
  scene) so the pose swap reads as movement. `transform-origin` is
  the feet (50% 100%), so the character stays planted. All of it is
  transform-only, so it costs nothing extra per frame.
- Fallback, if pose edits ever come back inconsistent: keep the
  single-pose v2 character and rely on the CSS body motion above
  (lean + squash + pop + mouth). The v3 demo did NOT need the
  fallback: the pose edits stayed consistent with the v2 art
  (same body, eye, antenna, colors, glossy style).

## Subtitles (v3): punctuation + one sentence per line

User feedback on v2: the karaoke merged sentences and dropped
punctuation. v3 fixes both in `tts.py`:

- `attach_punctuation(words, narration)`: Edge TTS WordBoundary
  tokens strip punctuation (`sekarang` has no period, `kemarin,`
  has no comma), so the karaoke never showed it. The function
  re-attaches the narration's punctuation to the tokens it belongs
  to by aligning TTS tokens back onto the narration words
  (whitespace split, punctuation kept, normalized comparison).
  It handles the known merge (`12 November` arrives as one token
  covering two narration words, by concatenating display words).
  It also handles the known split: a narration word that TTS
  splits into two tokens (`SKILL.md` arrives as `SKILL` + `md`).
  The dot stays on the second token (`.md`), so no false sentence
  end is created. Without the split handling, the alignment stalls
  on the split word and every later token in that scene loses its
  punctuation, which also breaks the sentence-first line grouping
  (found live 15 Nov 2026 in AI Pekan Ini #01, scenes 2-3).
  A token that matches nothing keeps its own text, so the pipeline
  never crashes and that word falls back to v2 behaviour.
- `words_per_line(words)`: sentence-first grouping. Words are
  grouped into sentences first (a sentence ends at a token ending
  `.` `?` `!`), then each sentence is split into lines: break after
  a comma once the line has >= 4 words (and >= 3 words remain in
  the sentence), break at 7 words max, and never leave a tail
  shorter than 3 words (extend the line instead). Result on the
  demo script: 25 lines, 0 straddles, 0 one-word tails, commas
  break lines at "Harganya flat, 1,5 dolar masuk," /
  "Di OSWorld 2.1 sama," / "Makin tinggi makin pintar," /
  "Dia udah masuk Search,".
- Verify in `words.json`: tokens must carry punctuation
  (`kemarin,`, `sekarang.`, `nih.`, `5.5?`, `kepakai.`) and no
  line may contain a sentence-ending token that is not its last
  token. Then verify on encoded frames: commas and periods must
  be visible in the karaoke, and a sentence change must start a
  new line.

## How to render the next edition

1. Copy `demo-hydrogen/spec.json` to a new folder and edit it:
   - `theme_name`: `anime-yellow` (default), or an old theme name.
   - `kicker`: top-left label (usually the topic, e.g. `GEMINI 4 HYDROGEN`).
   - `rate`: TTS speed. `+15%` matches the fast reference style and
     keeps ~130 words inside 60s. `+0%` is calmer but slower; then
     keep the narration under ~110 words. **v2 uses `+25%` with the
     informal "lo" register (like the aishift.id reference) and
     ~132 words for ~58s.** At +25% the voice still speaks
     ~0.42s/word, so do not assume a higher rate buys much time:
     the first v2 draft (146 words) ran 61.9s and had to be trimmed
     to 132 words. Keep the narration at or under ~135 words at
     +25%.
   - `scenes`: 5-6 scenes. Kinds:
     - `hook`: `badge` (chip), `headline` (2 lines), `sub`.
     - `beat`: `stat` (huge number), `stat_label`, `lines` (2-3 lines,
       `<b>` for accent, `<span class="mono">` for mono accent),
       optional `bars` (max 3, `{label, value, accent, tag}`) or
       `compare` (max 2 rows, `{label, a_label, a_value, b_label,
       b_value}`; the accent side is the HIGHER score, whoever it is).
     - `close`: `headline` (3 lines, the question), `follow`,
       `shortlink` (printed in the visual, e.g. `s.peka.ai.id/XXXXXX`).
   - `narration`: one Indonesian paragraph per scene, casual Peka
     voice (aku/kamu, udah, sampe, kalo, nggak). Never "lo".
     Target ~130 words total for 45-60s at `+15%`.
     **v2 register is "lo" instead of aku/kamu** (informal, like the
     reference reels); keep the visual text consistent with the
     spoken words (e.g. the closing headline says "Lo tim Hydrogen"
     because the voiceover says "lo").
2. Run: `python3 build_reel.py <spec.json> <out_dir> [--theme <name>] [--music-lane <cyberpunk|light>]`
   (about 40 minutes: ~30s TTS, ~37 min frame render, ~1 min encode).
   The music lane defaults to `cyberpunk`; pass `--music-lane light`
   (or set `"music_lane": "light"` in spec.json) for the lighter
   series (Coba Dulu, Tanya Jawab). `--no-music` builds without a bed.
3. Check `build.log` + ffprobe output, then eyeball frames: extract
   with `ffmpeg -ss <t> -i <out>/reel.mp4 -frames:v 1 check.jpg`
   at the hook, mid-beat, and closing scene. **For a talking-
   character edition, render stills FIRST** (`render.py
   <render-spec.json> --still <t> <out.jpg>`) at one time per
   scene, including one mid-word time (mouth must be open) and one
   sentence-gap time (mouth must be closed), and check the mascot
   never covers text, bars, or the shortlink chip. Only then run
   the full render.
4. Write `caption-tiktok.txt` in the out dir (FYP pattern: hook fact
   first, ~35 words, 3 hashtags, exactly one forced-choice question,
   no link in the text; the link lives in the closing scene only).

## Music (since 2026-11-22, user order: add music so each content differs)

Reel-v2 used to have no music. Now every build mixes one background
track under the voiceover: `encode.py` trims the track to the
narration length (looped if shorter), volume 0.12, 1s fade in and
1s fade out, mixed with the voiceover at full volume
(`amix duration=first`, so the voiceover still defines the length).

- Lanes live in `~/workspace/peka-content/brand/music/`:
  `CYBERPUNK_TRACKS.txt` (16 tracks, tech/AI mood, default) and
  `LIGHT_TRACKS.txt` (16 tracks, cheerful/playful mood). Each lane
  has its own persistent counter, so consecutive builds always get a
  different track within the lane. See `brand/music/README.md`.
- Series mapping: cyberpunk for Bandingin Model, AI Pekan Ini,
  Tutorial Agent, model specials; light for Coba Dulu, Tanya Jawab.
- The picked track is printed by `build_reel.py` and recorded in
  `<out_dir>/track.txt` — use its title for the caption credit
  (`Music: <Title> by Kevin MacLeod`), same rule as the v1 reels.
- To add a new track: `brand/music/fetch_track.sh "<Track Name>"
  <cyberpunk|light>` (downloads from incompetech, verifies with
  ffprobe, appends to the lane; no counter reset).

## Rules that still apply (do not break)

- No em-dash in any text (narration, captions, files).
- No link in any caption text. Links only inside the visual as an
  admin-owned s.peka.ai.id shortlink.
- NO "komen X supaya link dikirim lewat DM" CTA (not approved by the
  user). Close with a question + follow, as usual.
- Reels are real motion graphics, 2160x3840 yuv420p, never a slideshow.
- Facts only from verified sources. Never invent numbers or features.
- Community footer `s.peka.ai.id/gabung` is on every frame.

## Known limitations (found while building the demo)

- Word boundaries are real, not estimated: Edge TTS is asked for
  `boundary='WordBoundary'`. The default is `SentenceBoundary`, which
  gives no per-word timings at all, so the parameter must be set.
- TTS tokenization is not identical to the script words. Examples from
  the demo: `12 November` arrives as one token, `GPT-6.1` splits into
  `GPT-6` + `1`, `@peka.ai.id` is spoken as just `peka`. The karaoke
  displays the TTS tokens, so: write `GPT 6.1` (not `GPT-6.1`) in
  narration, and write `Follow Peka AI` (not `Follow @peka.ai.id`) in
  the spoken line. The visual still shows `@peka.ai.id` as text.
- The ffmpeg concat demuxer with `-c copy` produces non-monotonic DTS
  warnings at the joins. `tts.py` re-encodes the join (libmp3lame)
  instead; do not switch it back to stream copy.
- At `+0%` rate, the voice speaks ~0.48s/word: ~130 words run past
  60s. At `+15%` the same script lands at ~57s. If a script runs long,
  speed up the rate before cutting facts.
- Render time is the bottleneck: 24fps x ~58s = ~1,400 Playwright
  screenshots at 2160x3840, roughly 37 minutes on this VM after
  the v2 optimizations (no drop-shadow on the mascot, position/mouth
  styles written only on change). Do not lower the fps to save time;
  the stagger/bar animations need it.
  If a render run is killed mid-way (happened once, SIGTERM at frame
  906/1384), just re-run it: `render.py` skips frames that already
  exist, so it resumes instead of starting over.
- x264 at 4K OOM-killed this VM (6 GB cgroup) with default threading.
  `encode.py` is capped to `-threads 2` + preset veryfast for that
  reason. Do not remove the caps without re-testing.
- In the demo, the compare-row name labels under the two values sit
  close together (`Sonnet 5.5 Hydrogen` at a glance). Fixed in
  `scene.html` after the demo render (a `lawan` separator is now
  inserted between the names); the demo mp4 still has the old
  spacing, the values themselves were always correctly attributed
  by position.
- The hook scene has a lot of empty middle space by design (headline +
  mascot + karaoke). That matches the reference look; do not fill it
  with extra text.
- The karaoke line wraps to two lines when a line has 7 long words.
  That is normal; the active word still highlights correctly.
- Talking-character notes (v2/v3): the two mouth states must share
  one crop box or the character visibly jumps when the mouth toggles;
  `process_character.py` enforces this with a union bbox (the two
  v2 states differ by only 1-4 px before the union crop). The same
  rule extends to poses in v3: all six states share one union crop
  box, and `process_character_v3.py` additionally normalizes size
  and bbox-centre position across poses, because the v2 square raw
  and the v3 portrait pose edits frame the character at different
  sizes. The generated art carries two tiny dark specks (one on the
  head, one on the P bowl) that are barely visible at reel scale;
  they come from the generation, not the pipeline. A v3 close
  inspection (strict + loose threshold component analysis and
  full-res crop zooms of both v2 states) found NO isolable dark
  speck: only sub-threshold faint shading variation and legitimate
  glossy shading, so no retouch was applied; an aggressive
  blur-smoothing attempt flagged ~25k px of legitimate shading and
  was discarded. The mouth is binary (open/closed per word), not
  syllable-shaped: at 24fps it reads as talking, but it is not
  lip-sync. The karaoke line grouping can split a sentence across
  lines in v2 (e.g. a 3-word line when the previous line hit the
  7-word cap); v3 fixes this with sentence-first grouping (see
  "Subtitles (v3)" above), so a line never straddles two sentences.

## Motion craft upgrade (14 Dec 2026, user order)

Skills `video-motion-craft` (vibegameengine/video-motion-craft) and
`motion-design` (LottieFiles/motion-design-skill) are installed in
`~/workspace/custom-skills/` and are mandatory reading before any Peka
video build or render. `scene.html` now applies their core rules:

- Entrances are springs (`easeSpring`, overshoot then settle), never
  linear, never a lone fade: opacity + translate + scale together.
- Stagger is tight (0.14-0.2s, about 3-5 frames at 24fps); nothing
  enters at the same time as anything else.
- Exits exist and are faster than entrances: the last 0.35s of each
  scene accelerates out (except the final scene, which holds).
- Five layers per scene: grid background, drifting glow, content,
  vignette, deterministic film grain (seeded by frame, no random).
- Background and mascot breathe on slow sines; the karaoke active
  word pops to 1.07x; bars grow with the same spring.
- Render, extract frames, look at them, fix, re-render. An
  unverified render is not delivered.

Locked Peka rules above still win on conflict (no link in captions,
2160x3840 yuv420p, community footer, music lanes and credit).

Music lock 31 Dec 2026: anime/cartoon instrumental only via `brand/music/pick_reel_track.sh` (pool `brand/music/ANIME_CARTOON_TRACKS.txt`, CC-BY Kevin MacLeod, credit in caption, volume 0.12 under voiceover, one pick per edition, never repeat previous track). Anti-monoton variant via `brand/peka_variants.py` `pick_variant` pinned in spec; see ANIME-DESIGN-SYSTEM.md.
