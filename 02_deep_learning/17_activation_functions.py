# Lesson 17: Activation functions
# Section: 02 · Deep learning
# Run it:  python 17_activation_functions.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# Sample inputs from negative to positive
x = np.array([-2.0, -0.5, 0.0, 0.5, 2.0])
# Four common activations: ReLU zeroes negatives, sigmoid -> (0,1), tanh -> (-1,1), GELU is a smooth ReLU used in transformers
relu    = np.maximum(0, x)
sigmoid = 1 / (1 + np.exp(-x))
tanh    = np.tanh(x)
gelu    = 0.5 * x * (1 + np.tanh(np.sqrt(2/np.pi) * (x + 0.044715 * x**3)))

# Compare the outputs side by side
print("x       :", x)
print("relu    :", relu.round(3))
print("sigmoid :", sigmoid.round(3))
print("tanh    :", tanh.round(3))
print("gelu    :", gelu.round(3))
