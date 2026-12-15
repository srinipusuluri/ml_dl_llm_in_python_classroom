# Lesson 16: A single neuron
# Section: 02 · Deep learning
# Run it:  python 16_a_single_neuron.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# One artificial neuron: weighted sum of the inputs + bias, then an activation
x = np.array([0.5, -1.2, 3.0])      # inputs
w = np.array([0.8, 0.1, -0.4])      # weights
b = 0.2                             # bias

z = np.dot(w, x) + b                # weighted sum
a = 1 / (1 + np.exp(-z))            # sigmoid activation
# z is the raw score; sigmoid squeezes it into the range (0, 1)
print("z =", round(z, 3))
print("output =", round(a, 3))
