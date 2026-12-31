#!/usr/bin/env python3
"""Voiceover synthesis for reel-v2 (voiceover-led reels, no music).

Uses Edge TTS voice id-ID-GadisNeural (female Indonesian voice,
user order 31 Dec 2026: anime-girl feel that still pronounces
Indonesian cleanly) with pitch +25Hz and rate +15% by default, with
boundary='WordBoundary' so every spoken word gets a real measured
start/end timestamp. Each scene's narration is synthesized separately,
then joined with short silence gaps so scene boundaries stay exact.

Run with the Piko venv python (edge-tts lives there):
  ~/workspace/piko-app/venv/bin/python tts.py <spec.json> <out_dir>

Reads spec.json scenes[].narration. Writes:
  narration.mp3  - joined voiceover audio
  words.json     - {"words": [{text, start, end, scene, line}],
                    "scenes": [{start, end}], "duration": <seconds>,
                    "voice": ..., "gap": ...}
  narration.txt  - full narration text, one scene per block
"""
import asyncio
import json
import os
import re
import subprocess
import sys

import edge_tts

VOICE = "id-ID-GadisNeural"
PITCH = "+25Hz"  # natural female voice, user pick 31 Dec 2026, no rubberband
GAP = 0.30  # seconds of silence between scenes
TAIL = 0.80  # seconds of silence after the last word
RATE = "+15%"  # default; a spec "rate" field still overrides it


def _norm(s):
    return re.sub(r"[^0-9a-zA-Z]", "", s).lower()


def _split_raw(raw, n_alnum):
    """Split a raw display word after its n-th alphanumeric char.

    E.g. _split_raw("SKILL.md:", 5) -> ("SKILL", ".md:"). Used when
    TTS split one narration word across two tokens.
    """
    seen = 0
    for i, ch in enumerate(raw):
        if ch.isalnum():
            seen += 1
            if seen == n_alnum:
                return raw[: i + 1], raw[i + 1 :]
    return raw, ""


def attach_punctuation(words, narration):
    """Edge TTS WordBoundary tokens strip punctuation ("sekarang" has no
    period, "kemarin," has no comma), so the karaoke never showed it
    (v2 user feedback). Re-attach the narration's punctuation to the
    tokens it belongs to by aligning TTS tokens back onto the narration
    words (whitespace split, punctuation kept). Handles the known
    merges: "12 November" arrives as one token covering two narration
    words. Also handles the known splits: "SKILL.md" arrives as two
    tokens ("SKILL" + "md"); the dot stays on the second token so no
    false sentence end is created. A token that matches nothing keeps
    its own text, so the pipeline never crashes and the display falls
    back to v2 behaviour for that word."""
    display = narration.split()
    di = 0
    pending = None  # remainder text for the next token (split-word case)
    for idx, w in enumerate(words):
        if pending is not None:
            w["text"] = pending
            pending = None
            continue
        target = _norm(w["text"])
        if not target:
            continue
        acc = ""
        used = []
        while di < len(display) and len(acc) < len(target) + 2:
            used.append(display[di])
            acc += _norm(display[di])
            di += 1
            if acc == target:
                break
        if acc == target and used:
            w["text"] = " ".join(used)
            continue
        # No match: rewind so the display words stay available.
        if used:
            di -= len(used)
        # Split case: TTS split one narration word into this token plus
        # the next (e.g. "SKILL.md" -> "SKILL" + "md"). Without this,
        # the alignment stalls on the split word and every later token
        # in the scene loses its punctuation (and the sentence-first
        # line grouping then straddles the sentence boundary).
        if di < len(display):
            disp = display[di]
            dn = _norm(disp)
            if dn.startswith(target) and len(dn) > len(target):
                rest = dn[len(target):]
                nxt = words[idx + 1] if idx + 1 < len(words) else None
                if nxt is not None and _norm(nxt["text"]) == rest:
                    head, tail = _split_raw(disp, len(target))
                    w["text"] = head
                    pending = tail
                    di += 1
                    continue
    return words


def words_per_line(words, max_words=7):
    """Greedy line grouping for the karaoke bar (v3).

    Rules (user feedback): punctuation is visible (see
    attach_punctuation), a line NEVER straddles two sentences, and a
    long sentence breaks preferably after a comma. Group into
    sentences first, then split each sentence: break after a comma
    once the line has >= 4 words (and >= 3 words remain in the
    sentence), break at max_words, and never leave a tail shorter
    than 3 words (extend the line instead)."""
    # 1. Split into sentences (a sentence ends at a token ending . ? !).
    sentences = []
    cur = []
    for w in words:
        cur.append(w)
        if w["text"].rstrip().endswith((".", "?", "!")):
            sentences.append(cur)
            cur = []
    if cur:
        sentences.append(cur)
    # 2. Split each sentence into lines.
    lines = []
    for sent in sentences:
        i = 0
        n = len(sent)
        while i < n:
            if n - i <= max_words:
                lines.append(sent[i:])
                break
            # Take up to max_words, preferring a comma break at >= 4
            # words when >= 3 words would remain after it.
            take = max_words
            for j in range(i + 3, min(i + max_words, n)):
                if sent[j]["text"].rstrip().endswith(",") and n - (j + 1) >= 3:
                    take = j + 1 - i
                    break
            # Never leave a tail shorter than 3 words.
            if n - (i + take) < 3:
                take = n - i
            lines.append(sent[i:i + take])
            i += take
    for li, line in enumerate(lines):
        for w in line:
            w["line"] = li
    return lines


async def synth_segment(text, rate):
    """Synthesize one segment. Returns (mp3_bytes, words) where words
    carry start/end in seconds relative to the segment start.

    Edge TTS intermittently returns NoAudioReceived for valid text
    (observed 2026-12-22, roughly half of calls), so retry the same
    segment with backoff instead of failing the whole build."""
    last_exc = None
    for attempt in range(8):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=rate, pitch=PITCH,
                                        boundary="WordBoundary")
            audio = bytearray()
            words = []
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    audio.extend(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words.append({
                        "text": chunk["text"],
                        "start": chunk["offset"] / 1e7,
                        "end": (chunk["offset"] + chunk["duration"]) / 1e7,
                    })
            if audio and words:
                return bytes(audio), words
            last_exc = RuntimeError("empty audio or word boundaries")
        except Exception as exc:  # NoAudioReceived and transient network
            last_exc = exc
        await asyncio.sleep(6 + attempt * 6)
    raise RuntimeError(f"TTS failed after retries: {last_exc}")


def probe_duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", path,
    ]).decode().strip()
    return float(out)


async def main():
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(spec_path, encoding="utf-8") as fh:
        spec = json.load(fh)
    scenes = spec["scenes"]
    rate = spec.get("rate", RATE)
    assert all(s.get("narration") for s in scenes), "every scene needs narration"

    tmp = os.path.join(out_dir, "_tts_tmp")
    os.makedirs(tmp, exist_ok=True)
    concat_list = []
    all_words = []
    scene_spans = []
    cursor = 0.0
    # Silence gap file (same params as Edge TTS mp3: 24 kHz mono).
    silence = os.path.join(tmp, "silence.mp3")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "lavfi",
        "-i", "anullsrc=r=24000:cl=mono", "-t", str(GAP),
        "-c:a", "libmp3lame", "-q:a", "4", silence,
    ], check=True)

    for si, scene in enumerate(scenes):
        seg_mp3 = os.path.join(tmp, f"seg{si}.mp3")
        audio, words = await synth_segment(scene["narration"], rate)
        # TTS tokens carry no punctuation; re-attach it from the script
        # so the karaoke shows commas and periods (v3).
        words = attach_punctuation(words, scene["narration"])
        with open(seg_mp3, "wb") as fh:
            fh.write(audio)
        seg_dur = probe_duration(seg_mp3)
        # Word offsets are relative to the mp3 start; shift to the
        # absolute timeline. The mp3 may carry a small encoder delay;
        # word boundaries are measured from the same stream, so the
        # shift is exact relative to the segment start.
        for w in words:
            w["scene"] = si
            w["start"] += cursor
            w["end"] += cursor
        all_words.extend(words)
        scene_spans.append({
            "start": cursor + (words[0]["start"] - cursor if words else 0.0),
            "end": cursor + seg_dur,
            "first_word": words[0]["start"] if words else cursor,
            "last_word_end": words[-1]["end"] if words else cursor,
        })
        concat_list.append(seg_mp3)
        cursor += seg_dur
        if si < len(scenes) - 1:
            concat_list.append(silence)
            cursor += GAP
    total = cursor + TAIL

    # Join with the concat demuxer and re-encode (plain -c copy leaves
    # non-monotonic DTS warnings at the joins; re-encoding is clean).
    list_path = os.path.join(tmp, "concat.txt")
    with open(list_path, "w", encoding="utf-8") as fh:
        for p in concat_list:
            # Absolute paths: ffmpeg resolves concat entries relative to
            # the list file, so relative paths would break.
            fh.write(f"file '{os.path.abspath(p)}'\n")
    narration_mp3 = os.path.join(out_dir, "narration.mp3")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
        "-i", list_path, "-c:a", "libmp3lame", "-q:a", "4", narration_mp3,
    ], check=True)

    words_per_line(all_words)
    words_json = {
        "voice": VOICE,
        "pitch": PITCH,
        "rate": rate,
        "gap": GAP,
        "tail": TAIL,
        "duration": round(total, 3),
        "audio_duration": round(probe_duration(narration_mp3), 3),
        "words": all_words,
        "scenes": scene_spans,
        "word_count": len(all_words),
    }
    with open(os.path.join(out_dir, "words.json"), "w", encoding="utf-8") as fh:
        json.dump(words_json, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "narration.txt"), "w", encoding="utf-8") as fh:
        for si, scene in enumerate(scenes):
            fh.write(f"[scene {si} - {scene.get('kind', '')}]\n")
            fh.write(scene["narration"] + "\n\n")
    print(f"words={len(all_words)} audio={words_json['audio_duration']}s "
          f"total={total:.2f}s -> {out_dir}")


asyncio.run(main())
