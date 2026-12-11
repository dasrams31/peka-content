import time, wave
import numpy as np
from faster_whisper import WhisperModel
OUT = "/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-11-audiotools-pisah-vokal-lagu/trial"
def load(p):
    with wave.open(p, "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
model = WhisperModel("base", device="cpu", compute_type="int8")
for name in ("hasil-vocals-16k.wav", "hasil-instrumental-16k.wav"):
    t0 = time.time()
    segments, info = model.transcribe(load(f"{OUT}/{name}"), task="transcribe", language="id")
    text = " ".join(s.text.strip() for s in segments)
    print(f"{name}: {time.time()-t0:.1f}s lang={info.language} ({info.language_probability:.2f})")
    print("  TEXT:", text)
