# Lesson 2: Train / test split
# Section: 01 · Machine learning
# Run it:  python 02_train_test_split.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# X = measurements (features), y = flower species (labels)
X, y = load_iris(return_X_y=True)
# Hold back 20% of the data for testing; stratify keeps class ratios equal
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# Rows = samples, columns = features
print("all data :", X.shape)
print("train    :", X_train.shape)
print("test     :", X_test.shape)
