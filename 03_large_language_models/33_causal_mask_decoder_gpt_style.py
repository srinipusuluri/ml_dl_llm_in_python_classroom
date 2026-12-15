# Lesson 33: Causal mask (decoder / GPT-style)
# Section: 03 · Large language models
# Run it:  python 33_causal_mask_decoder_gpt_style.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(1)
n, d = 4, 4
Q = rng.normal(size=(n, d)); K = rng.normal(size=(n, d))

# Raw attention scores between the 4 tokens
scores = Q @ K.T / np.sqrt(d)
# Upper triangle = future tokens, which a GPT-style model must not see
mask = np.triu(np.ones((n, n)), k=1).astype(bool)   # future positions
# -inf becomes weight 0 after softmax
scores[mask] = -np.inf

# Softmax per row
w = np.exp(scores - scores.max(1, keepdims=True))
w /= w.sum(1, keepdims=True)
# Lower-triangular: token i only attends to tokens 0..i
print(w.round(2))
