# Lesson 22: Softmax & cross-entropy
# Section: 02 · Deep learning
# Run it:  python 22_softmax_cross_entropy.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# Softmax turns raw scores (logits) into probabilities that sum to 1
def softmax(z):
    z = z - z.max()                 # numerical stability
    e = np.exp(z)
    return e / e.sum()

# Raw model scores for 3 classes
logits = np.array([2.0, 1.0, 0.1])
probs = softmax(logits)
print("probabilities:", probs.round(3), "sum =", probs.sum().round(3))

# Cross-entropy = -log(probability given to the correct class)
true_class = 0
print("cross-entropy loss:", round(-np.log(probs[true_class]), 4))
