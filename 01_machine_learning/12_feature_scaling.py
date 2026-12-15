# Lesson 12: Feature scaling
# Section: 01 · Machine learning
# Run it:  python 12_feature_scaling.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
from sklearn.preprocessing import StandardScaler

# Two features on very different scales: single digits vs thousands
X = np.array([[1, 1000], [2, 1500], [3, 3000], [4, 2000]], dtype=float)
# StandardScaler learns each column's mean and standard deviation
scaler = StandardScaler().fit(X)
# Subtract the mean and divide by the std -> mean 0, std 1 per column
Xs = scaler.transform(X)
# Verify: means ~0 and stds ~1
print("means after:", Xs.mean(axis=0).round(2))
print("stds after :", Xs.std(axis=0).round(2))
print(Xs.round(2))
