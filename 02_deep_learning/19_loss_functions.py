# Lesson 19: Loss functions
# Section: 02 · Deep learning
# Run it:  python 19_loss_functions.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# Regression: mean squared error
# Targets and predictions for 3 examples
y_true = np.array([3.0, 5.0, 2.0]); y_pred = np.array([2.5, 5.5, 4.0])
print("MSE:", np.mean((y_true - y_pred) ** 2))

# Binary cross-entropy
y = np.array([1, 0, 1]); p = np.array([0.9, 0.2, 0.6])
# BCE punishes confident wrong answers heavily (log of a tiny probability)
bce = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
print("BCE:", round(bce, 4))

# Confident and wrong is costly
print("loss if p=0.99 but y=0:", round(-np.log(1 - 0.99), 3))
