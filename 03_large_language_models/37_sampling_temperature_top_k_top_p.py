# Lesson 37: Sampling: temperature, top-k, top-p
# Section: 03 · Large language models
# Run it:  python 37_sampling_temperature_top_k_top_p.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
# Pretend the model scored 5 candidate next words
vocab = ["cat", "dog", "pizza", "car", "moon"]
logits = np.array([3.0, 2.5, 1.0, 0.5, 0.0])

def softmax(z):
    e = np.exp(z - z.max()); return e / e.sum()

# Temperature: low = confident and predictable, high = random and creative
for T in [0.2, 1.0, 2.0]:
    print(f"T={T}:", dict(zip(vocab, softmax(logits / T).round(3))))

# top-k (k=2): keep 2 likeliest, renormalize
p = softmax(logits); keep = np.argsort(p)[-2:]
pk = np.zeros_like(p); pk[keep] = p[keep]; pk /= pk.sum()
print("top-k=2:", dict(zip(vocab, pk.round(3))))

# top-p (p=0.9)
order = np.argsort(p)[::-1]; cum = np.cumsum(p[order])
cut = order[:np.searchsorted(cum, 0.9) + 1]
pp = np.zeros_like(p); pp[cut] = p[cut]; pp /= pp.sum()
print("top-p=0.9:", dict(zip(vocab, pp.round(3))))
