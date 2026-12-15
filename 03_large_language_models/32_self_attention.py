# Lesson 32: Self-attention
# Section: 03 · Large language models
# Run it:  python 32_self_attention.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)

# 3 tokens, each represented by a 4-number vector
tokens = ["The", "cat", "sat"]
d = 4
X = rng.normal(size=(3, d))                 # token embeddings
# Learned projections: Query (what I look for), Key (what I offer), Value (what I pass on)
Wq, Wk, Wv = (rng.normal(size=(d, d)) for _ in range(3))

# Project the embeddings
Q, K, V = X @ Wq, X @ Wk, X @ Wv
# How well each query matches each key, scaled by sqrt(d) for stability
scores = Q @ K.T / np.sqrt(d)
# Softmax per row -> attention weights
weights = np.exp(scores - scores.max(1, keepdims=True))
weights /= weights.sum(1, keepdims=True)    # softmax per row
# Each token's output = weighted mix of all value vectors
out = weights @ V

print("attention weights (rows sum to 1):")
print(weights.round(2))
print("output shape:", out.shape)
