# Lesson 23: Optimizers: SGD, momentum, Adam
# Section: 02 · Deep learning
# Run it:  python 23_optimizers_sgd_momentum_adam.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# A bumpy bowl: steep in y, shallow in x (hard for plain SGD)
grad = lambda p: np.array([0.2 * p[0], 2.0 * p[1]])   # f = 0.1x^2 + y^2
loss = lambda p: 0.1 * p[0]**2 + p[1]**2
# Same starting point for every optimizer
start = np.array([5.0, 5.0])

# Run one optimizer for 60 steps and return its final loss
def run(name, steps=60):
    p = start.copy(); v = np.zeros(2); m = np.zeros(2); s = np.zeros(2)
    for t in range(1, steps + 1):
        g = grad(p)
        # SGD: step straight along the gradient
        if name == "sgd":
            p -= 0.1 * g
        # Momentum: keep a running velocity so we roll through flat parts faster
        elif name == "momentum":
            v = 0.9 * v + g; p -= 0.05 * v
        # Adam: adaptive step per parameter from running mean and variance of gradients
        else:  # adam
            m = 0.9 * m + 0.1 * g; s = 0.999 * s + 0.001 * g**2
            p -= 0.3 * (m / (1 - 0.9**t)) / (np.sqrt(s / (1 - 0.999**t)) + 1e-8)
    return loss(p)

# Lower final loss = better optimizer on this problem
for n in ["sgd", "momentum", "adam"]:
    print(f"{n:9} final loss after 60 steps: {run(n):.5f}")
