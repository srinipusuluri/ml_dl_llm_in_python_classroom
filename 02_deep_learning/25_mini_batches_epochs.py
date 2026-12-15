# Lesson 25: Mini-batches & epochs
# Section: 02 · Deep learning
# Run it:  python 25_mini_batches_epochs.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)

# Train linear regression y = 3x + 2 with mini-batch SGD
# 200 noisy points from the line y = 3x + 2
X = rng.uniform(-1, 1, 200); y = 3 * X + 2 + rng.normal(0, 0.1, 200)
# Start with a bad guess; bs = mini-batch size
w, b, lr, bs = 0.0, 0.0, 0.1, 32

# One epoch = one full pass over the data
for epoch in range(1, 21):
    # Shuffle every epoch so the batches differ
    idx = rng.permutation(len(X))
    for i in range(0, len(X), bs):
        j = idx[i:i + bs]
        # Gradient of the squared error on this mini-batch, then update w and b
        err = (w * X[j] + b) - y[j]
        w -= lr * np.mean(2 * err * X[j]); b -= lr * np.mean(2 * err)
    # w and b should approach 3 and 2
    if epoch % 5 == 0:
        print(f"epoch {epoch:2}: w={w:.3f} b={b:.3f}")
