# Lesson 6: Logistic regression (classification)
# Section: 01 · Machine learning
# Run it:  python 06_logistic_regression_classification.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# Tumour measurements -> benign or malignant
X, y = load_breast_cancer(return_X_y=True)
# Keep 25% of the data aside to test on unseen examples
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=0)

# Pipeline = scale the features, then fit logistic regression, as one object
clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
# Learn the weights from the training data only
clf.fit(Xtr, ytr)
# Score on unseen data, then show class probabilities for 3 samples
print("test accuracy:", round(clf.score(Xte, yte), 3))
print("first 3 probabilities:", clf.predict_proba(Xte[:3]).round(3).tolist())
