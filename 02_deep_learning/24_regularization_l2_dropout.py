# Lesson 24: Regularization: L2 & dropout
# Section: 02 · Deep learning
# Run it:  python 24_regularization_l2_dropout.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)

# Dropout demo (inverted dropout, p = 0.5)
# Pretend these are 10 neuron activations
h = np.ones(10)
# Randomly zero half the neurons; scale survivors by 1/0.5 to keep the average
mask = (rng.random(10) > 0.5) / 0.5
print("activations :", h)
print("after dropout:", h * mask)

# L2 penalty on weights
w = np.array([3.0, -2.0, 0.5])
# Lambda controls how strongly big weights are punished
lam = 0.01
print("L2 penalty:", lam * np.sum(w ** 2))
