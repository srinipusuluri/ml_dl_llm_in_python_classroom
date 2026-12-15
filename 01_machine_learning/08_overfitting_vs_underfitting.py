# Lesson 8: Overfitting vs underfitting
# Section: 01 · Machine learning
# Run it:  python 08_overfitting_vs_underfitting.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Noisy two-moons data: not separable by a straight line
X, y = make_moons(n_samples=300, noise=0.35, random_state=1)
# 70% train / 30% test
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1)

# Deeper trees can memorize the training set: watch train rise while test stalls
for depth in [1, 3, 6, None]:
    # max_depth=None lets the tree grow until it fits every training point
    t = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(Xtr, ytr)
    print(f"depth={str(depth):4} train={t.score(Xtr,ytr):.2f} test={t.score(Xte,yte):.2f}")
