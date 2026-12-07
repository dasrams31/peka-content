import time, json, re, difflib, wave
import numpy as np
from faster_whisper import WhisperModel
OUT = '/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-07-whisper-transkrip-rekaman-jadi-teks/trial'
# decode wav with stdlib (bypasses PyAV, which is broken in this venv)
with wave.open(f"{OUT}/rapat.wav", "rb") as w:
    assert w.getframerate() == 16000 and w.getnchannels() == 1, (w.getframerate(), w.getnchannels())
    raw = w.readframes(w.getnframes())
audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
print(f"audio samples: {len(audio)} ({len(audio)/16000:.1f}s)")
t0 = time.time()
model = WhisperModel("large-v3", device="cpu", compute_type="int8")
print(f"model loaded in {time.time()-t0:.1f}s")
t1 = time.time()
segments, info = model.transcribe(audio, task="transcribe")
text = " ".join(s.text.strip() for s in segments)
elapsed = time.time() - t1
print(f"transcribe took {elapsed:.1f}s; detected language: {info.language} (prob {info.language_probability:.2f})")
print("RESULT:", text)
open(f'{OUT}/transcript.txt', 'w', encoding='utf-8').write(text)
json.dump({"elapsed_s": round(elapsed, 1), "language": info.language, "language_probability": round(info.language_probability, 3), "result": text}, open(f'{OUT}/trial_result.json', 'w'), ensure_ascii=False)
orig = open(f'{OUT}/script.txt', encoding='utf-8').read()
def norm(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9\s]', ' ', s)
    return s.split()
ow, rw = norm(orig), norm(text)
print(f"original words: {len(ow)}, transcript words: {len(rw)}")
sm = difflib.SequenceMatcher(a=ow, b=rw)
matches = sum(b.size for b in sm.get_matching_blocks())
print(f"matching words: {matches}/{len(ow)} ({100*matches/len(ow):.1f}%)")
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print(tag, 'ORIG:', ow[i1:i2], '-> GOT:', rw[j1:j2])
