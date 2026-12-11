import wave
import numpy as np
from faster_whisper import WhisperModel
OUT = "/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-11-audiotools-pisah-vokal-lagu/trial"
with wave.open(f"{OUT}/hasil-vocals-16k.wav", "rb") as w:
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
model = WhisperModel("base", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, task="transcribe", language="id")
text = " ".join(s.text.strip() for s in segments)
open(f"{OUT}/vocals-transcript.txt", "w", encoding="utf-8").write(text)
print("chars:", len(text))
print("words:", len(text.split()))
