# Lesson 3: Features & labels with pandas
# Section: 01 · Machine learning
# Run it:  python 03_features_labels_with_pandas.py
# Or open the notebook in Google Colab (see the README).

import pandas as pd

# A tiny table: study habits and whether the student passed
df = pd.DataFrame({
    "hours_studied": [1, 2, 3, 4, 5, 6],
    "hours_slept":   [8, 7, 7, 6, 6, 5],
    "passed":        [0, 0, 0, 1, 1, 1],
})
# Split the table: inputs (features) vs the answer to predict (label)
X = df[["hours_studied", "hours_slept"]]   # features
y = df["passed"]                           # label

# Always look at your data before modeling it
print(df.describe().round(2))
print("X shape:", X.shape)
print("class counts:", y.value_counts().to_dict())
