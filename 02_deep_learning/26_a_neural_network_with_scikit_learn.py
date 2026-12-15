# Lesson 26: A neural network with scikit-learn
# Section: 02 · Deep learning
# Run it:  python 26_a_neural_network_with_scikit_learn.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 8x8 handwritten digit images flattened to 64 numbers
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0)
# Neural nets train better on scaled inputs (fit on training data only)
sc = StandardScaler().fit(Xtr)

# One hidden layer of 64 neurons
mlp = MLPClassifier(hidden_layer_sizes=(64,), max_iter=300, random_state=0)
# Train by backpropagation
mlp.fit(sc.transform(Xtr), ytr)
# Accuracy on unseen test digits
print("test accuracy:", round(mlp.score(sc.transform(Xte), yte), 3))
