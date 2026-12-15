# Lesson 4: Linear regression
# Section: 01 · Machine learning
# Run it:  python 04_linear_regression.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
from sklearn.linear_model import LinearRegression

# Fake data: 60 houses with area between 500 and 2000 sq ft
rng = np.random.default_rng(0)
area = rng.uniform(500, 2000, (60, 1))
# True rule: price = 150 * area + 20000, plus random noise
price = 150 * area[:, 0] + 20000 + rng.normal(0, 5000, 60)

# Fit the best straight line through (area, price)
model = LinearRegression().fit(area, price)
# coef_ = slope (price per extra sq ft); intercept_ = base price
print("price per sq ft:", round(model.coef_[0], 1))
print("base price     :", round(model.intercept_))
print("1200 sq ft ->  :", model.predict([[1200]]).round())
