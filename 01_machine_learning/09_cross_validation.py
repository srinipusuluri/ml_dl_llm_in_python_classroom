# Lesson 9: Cross-validation
# Section: 01 · Machine learning
# Run it:  python 09_cross_validation.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
# 5-fold CV: train on 4/5 of the data, test on the other 1/5, five times
scores = cross_val_score(LogisticRegression(max_iter=500), X, y, cv=5)
# mean = typical score; std = how much it changes between folds
print("fold scores:", scores.round(3))
print(f"mean={scores.mean():.3f}  std={scores.std():.3f}")
