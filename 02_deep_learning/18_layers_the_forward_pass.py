# Lesson 18: Layers & the forward pass
# Section: 02 · Deep learning
# Run it:  python 18_layers_the_forward_pass.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
# Seeded random generator so everyone gets the same numbers
rng = np.random.default_rng(0)

X  = rng.normal(size=(4, 3))        # batch of 4 samples, 3 features
W1 = rng.normal(size=(3, 5)) * 0.5  # layer 1: 3 -> 5
b1 = np.zeros(5)
W2 = rng.normal(size=(5, 2)) * 0.5  # layer 2: 5 -> 2
b2 = np.zeros(2)

# Forward pass: linear layer -> ReLU -> linear layer ('@' is matrix multiplication)
h = np.maximum(0, X @ W1 + b1)      # hidden layer (ReLU)
out = h @ W2 + b2                   # output layer (raw scores)
# Shapes are (batch, units): check them first when debugging
print("hidden shape:", h.shape)
print("output shape:", out.shape)
print(out.round(3))
