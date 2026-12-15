# Lesson 42: Quantization
# Section: 03 · Large language models
# Run it:  python 42_quantization.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)
w = rng.normal(size=1000).astype(np.float32)

# Map the largest weight to 127 (the int8 range is -128..127)
scale = np.abs(w).max() / 127
q = np.round(w / scale).astype(np.int8)     # quantize to int8
w_hat = q.astype(np.float32) * scale        # dequantize

# 4x smaller storage for a small accuracy loss
print("float32 size:", w.nbytes, "bytes")
print("int8 size   :", q.nbytes, "bytes")
print("mean abs error:", round(float(np.abs(w - w_hat).mean()), 5))
# Memory estimate for a 7-billion-parameter model
print("7B model fp16 ~", 7e9 * 2 / 1e9, "GB;  int4 ~", 7e9 * 0.5 / 1e9, "GB")
