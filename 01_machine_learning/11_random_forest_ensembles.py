# Lesson 11: Random forest (ensembles)
# Section: 01 · Machine learning
# Run it:  python 11_random_forest_ensembles.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Wine data: 13 chemical measurements -> 3 grape varieties
wine = load_wine()
# 70/30 train-test split
Xtr, Xte, ytr, yte = train_test_split(wine.data, wine.target, test_size=0.3, random_state=0)
# Random forest = 100 decision trees voting; each sees random rows and features
rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xtr, ytr)
print("test accuracy:", round(rf.score(Xte, yte), 3))

# Which features did the forest rely on most? (top 3)
top = sorted(zip(rf.feature_importances_, wine.feature_names), reverse=True)[:3]
for imp, name in top:
    print(f"{name:22} {imp:.3f}")
