# Lesson 35: The transformer block
# Section: 03 · Large language models
# Run it:  python 35_the_transformer_block.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)
n, d = 5, 8

# LayerNorm normalizes each token's vector; GELU is a smooth activation
def layernorm(x): return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
def softmax(x):
    e = np.exp(x - x.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)
gelu = lambda x: 0.5 * x * (1 + np.tanh(0.79788 * (x + 0.044715 * x**3)))

# Attention weights, then feed-forward (FFN) weights below
Wq, Wk, Wv, Wo = (rng.normal(size=(d, d)) * 0.3 for _ in range(4))
W1 = rng.normal(size=(d, 4 * d)) * 0.3; W2 = rng.normal(size=(4 * d, d)) * 0.3
# Causal mask: block attention to future tokens
mask = np.triu(np.full((n, n), -1e9), 1)

# One transformer block = attention + FFN, each wrapped in a residual connection
def block(x):
    h = layernorm(x)
    a = softmax((h @ Wq) @ (h @ Wk).T / np.sqrt(d) + mask) @ (h @ Wv) @ Wo
    x = x + a                                   # residual 1
    x = x + gelu(layernorm(x) @ W1) @ W2        # residual 2 (FFN)
    return x

# 5 random token vectors
x = rng.normal(size=(n, d))
# Real models stack dozens of blocks
for layer in range(3):
    x = block(x)
print("after 3 blocks:", x.shape)
