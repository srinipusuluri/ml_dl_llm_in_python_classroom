# Lesson 13: Hyperparameter search
# Section: 01 · Machine learning
# Run it:  python 13_hyperparameter_search.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier

# Iris data: predict the flower species
X, y = load_iris(return_X_y=True)
# Try each n_neighbors value with 5-fold cross-validation
grid = GridSearchCV(KNeighborsClassifier(), {"n_neighbors": [1, 3, 5, 7, 9]}, cv=5)
# 5 settings x 5 folds = 25 trainings
grid.fit(X, y)
# Best setting found, and its average CV score
print("best params:", grid.best_params_)
print("best CV score:", round(grid.best_score_, 3))
