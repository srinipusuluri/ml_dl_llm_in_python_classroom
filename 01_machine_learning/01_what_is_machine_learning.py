# Lesson 1: What is machine learning?
# Section: 01 · Machine learning
# Run it:  python 01_what_is_machine_learning.py
# Or open the notebook in Google Colab (see the README).

# Learn the rule y = 2x + 1 from examples
import numpy as np
# Inputs (features) and the known answers (labels)
x = np.array([1, 2, 3, 4, 5])
y = np.array([3, 5, 7, 9, 11])      # the "answers"

# 'Training': find the line y = w*x + b that fits the examples best (least squares)
w, b = np.polyfit(x, y, 1)          # training: find best-fit line
print(f"learned w={w:.2f}, b={b:.2f}")
# Use the learned rule on a brand-new input
print("prediction for x=10:", round(w * 10 + b, 2))
