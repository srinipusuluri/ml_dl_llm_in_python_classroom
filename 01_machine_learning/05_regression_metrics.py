# Lesson 5: Regression metrics
# Section: 01 · Machine learning
# Run it:  python 05_regression_metrics.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Actual values vs the model's predictions
y_true = np.array([3.0, 5.0, 2.0, 7.0])
y_pred = np.array([2.5, 5.0, 3.0, 8.0])

# MAE = average error size; RMSE punishes big misses; R2 = share of variation explained
print("MAE :", mean_absolute_error(y_true, y_pred))
print("RMSE:", round(mean_squared_error(y_true, y_pred) ** 0.5, 3))
print("R2  :", round(r2_score(y_true, y_pred), 3))
