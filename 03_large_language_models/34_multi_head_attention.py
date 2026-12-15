# Lesson 34: Multi-head attention
# Section: 03 · Large language models
# Run it:  python 34_multi_head_attention.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)

# Numerically stable softmax over the last axis
def softmax(x):
    e = np.exp(x - x.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)

# 5 tokens, 8 dimensions split across 2 heads of 4 dimensions each
n, d_model, heads = 5, 8, 2
dh = d_model // heads
X = rng.normal(size=(n, d_model))
Wq, Wk, Wv, Wo = (rng.normal(size=(d_model, d_model)) * 0.3 for _ in range(4))

# Each head gets its own slice, so it can learn a different relationship
def split(M):                      # (n, d_model) -> (heads, n, dh)
    return M.reshape(n, heads, dh).transpose(1, 0, 2)

Q, K, V = split(X @ Wq), split(X @ Wk), split(X @ Wv)
# Attention inside every head
att = softmax(Q @ K.transpose(0, 2, 1) / np.sqrt(dh))   # (heads, n, n)
# Concatenate the heads back together
ctx = (att @ V).transpose(1, 0, 2).reshape(n, d_model)  # concat heads
# The final output projection mixes the heads
out = ctx @ Wo
print("attention per head:", att.shape)
print("output:", out.shape)
