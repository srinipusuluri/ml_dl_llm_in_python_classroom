# Lesson 21: Backpropagation: train a network on XOR
# Section: 02 · Deep learning
# Run it:  python 21_backpropagation_train_a_network_on_xor.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
# Seeded random start weights
rng = np.random.default_rng(1)
# XOR: the output is 1 only when exactly one input is 1 (not linearly separable)
X = np.array([[0,0],[0,1],[1,0],[1,1]], float)
y = np.array([[0],[1],[1],[0]], float)

# Network: 2 inputs -> 4 hidden (tanh) -> 1 output (sigmoid)
W1 = rng.normal(size=(2, 4)); b1 = np.zeros((1, 4))
W2 = rng.normal(size=(4, 1)); b2 = np.zeros((1, 1))
# Sigmoid activation, plus a large learning rate for this tiny problem
sig = lambda z: 1 / (1 + np.exp(-z))
lr = 1.0

# Training loop: forward pass, loss, backward pass, update
for epoch in range(5001):
    h = np.tanh(X @ W1 + b1)            # forward
    p = sig(h @ W2 + b2)
    # Mean squared error between predictions and targets
    loss = np.mean((p - y) ** 2)
    # BACKWARD PASS: chain rule from the loss back to every weight
    dp  = 2 * (p - y) / len(X) * p * (1 - p)   # backward
    dW2 = h.T @ dp;  db2 = dp.sum(0, keepdims=True)
    dh  = dp @ W2.T * (1 - h ** 2)
    dW1 = X.T @ dh;  db1 = dh.sum(0, keepdims=True)
    # Gradient descent update of all weights and biases
    W1 -= lr * dW1; b1 -= lr * db1; W2 -= lr * dW2; b2 -= lr * db2
    # The loss should shrink toward 0 as the network learns
    if epoch % 1000 == 0:
        print(f"epoch {epoch:4}  loss={loss:.4f}")

# Should be close to [0, 1, 1, 0]
print("predictions:", p.round(2).ravel())
