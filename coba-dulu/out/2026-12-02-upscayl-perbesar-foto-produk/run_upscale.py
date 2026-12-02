"""Real trial: Real-ESRGAN x4plus (ONNX int8 build by moonbox-dev, BSD-3-Clause)
run locally with onnxruntime CPU. Input: 400x500 product photo (downscaled
from the real bahan/product-before.jpg). Output should be 1600x2000.
"""
import time

import numpy as np
import onnxruntime as ort
from PIL import Image

OUT = "/home/hatch/workspace/peka-content/coba-dulu/out/2026-12-02-streamelements-voiceover-gratis"
t0 = time.time()

sess = ort.InferenceSession(OUT + "/realesrgan-x4plus-int8.onnx", providers=["CPUExecutionProvider"])
inp = sess.get_inputs()[0]
outp = sess.get_outputs()[0]
print("model in:", inp.name, inp.shape, inp.type, "| out:", outp.name, outp.shape, outp.type)

img = Image.open(OUT + "/input-small.jpg").convert("RGB")
print("input:", img.size)
x = (np.asarray(img, np.float32) / 255.0)[None].transpose(0, 3, 1, 2)
print("tensor:", x.shape, "dtype:", x.dtype)

t1 = time.time()
y = sess.run(None, {inp.name: x})[0]
print("inference: %.1fs" % (time.time() - t1))
print("output tensor:", y.shape, y.dtype)
arr = (np.clip(y[0].transpose(1, 2, 0), 0, 1) * 255).round().astype(np.uint8)
Image.fromarray(arr).save(OUT + "/output-4x.png")
print("saved output-4x.png:", Image.open(OUT + "/output-4x.png").size)
print("total elapsed: %.1fs" % (time.time() - t0))
