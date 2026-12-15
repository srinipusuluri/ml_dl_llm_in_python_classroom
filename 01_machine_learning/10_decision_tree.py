# Lesson 10: Decision tree
# Section: 01 · Machine learning
# Run it:  python 10_decision_tree.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_text

# Load the data; feature names make the printed rules readable
iris = load_iris()
# A shallow tree (depth 2) stays easy to read and avoids overfitting
tree = DecisionTreeClassifier(max_depth=2, random_state=0).fit(iris.data, iris.target)
# Print the learned if/else rules
print(export_text(tree, feature_names=list(iris.feature_names)))
print("accuracy:", round(tree.score(iris.data, iris.target), 3))
