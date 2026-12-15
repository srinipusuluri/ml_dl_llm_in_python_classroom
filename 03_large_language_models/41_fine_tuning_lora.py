# Lesson 41: Fine-tuning & LoRA
# Section: 03 · Large language models
# Run it:  python 41_fine_tuning_lora.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)

# d x d weight matrix; r is the small adapter rank
d, r = 512, 4
W = rng.normal(size=(d, d))              # frozen pretrained weights
A = rng.normal(size=(r, d)) * 0.01       # trainable
B = np.zeros((d, r))                     # trainable (starts at 0)

# Effective weights = frozen W + low-rank update B @ A
W_eff = W + B @ A
# We train only a tiny fraction of the parameters
print("full fine-tune params :", W.size)
print("LoRA trainable params :", A.size + B.size)
print(f"fraction trained      : {(A.size + B.size) / W.size:.2%}")
print("output unchanged at start:", np.allclose(W, W_eff))
