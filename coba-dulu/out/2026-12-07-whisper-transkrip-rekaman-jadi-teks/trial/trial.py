import time, json, re, difflib
from gradio_client import Client
OUT = '/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-07-whisper-transkrip-rekaman-jadi-teks/trial'
t0 = time.time()
client = Client("openai/whisper")
print(f"connected in {time.time()-t0:.1f}s")
t1 = time.time()
result = client.predict(f"{OUT}/rapat.wav", "transcribe", api_name="/predict")
elapsed = time.time() - t1
print(f"transcribe took {elapsed:.1f}s")
print("RESULT:", result)
open(f'{OUT}/transcript.txt', 'w', encoding='utf-8').write(result if isinstance(result, str) else str(result))
json.dump({"elapsed_s": round(elapsed, 1), "result": result}, open(f'{OUT}/trial_result.json', 'w'), ensure_ascii=False)
orig = open(f'{OUT}/script.txt', encoding='utf-8').read()
def norm(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9\s]', ' ', s)
    return s.split()
ow, rw = norm(orig), norm(result if isinstance(result, str) else str(result))
print(f"original words: {len(ow)}, transcript words: {len(rw)}")
sm = difflib.SequenceMatcher(a=ow, b=rw)
matches = sum(b.size for b in sm.get_matching_blocks())
print(f"matching words: {matches}/{len(ow)} ({100*matches/len(ow):.1f}%)")
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print(tag, 'ORIG:', ow[i1:i2], '-> GOT:', rw[j1:j2])
