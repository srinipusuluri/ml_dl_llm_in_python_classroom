# Lesson 7: Confusion matrix, precision & recall
# Section: 01 · Machine learning
# Run it:  python 07_confusion_matrix_precision_recall.py
# Or open the notebook in Google Colab (see the README).

from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

# 1 = the positive class (e.g. fraud). Compare real answers with predictions
y_true = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
y_pred = [1, 1, 0, 0, 0, 0, 0, 0, 1, 0]

# Rows = actual, columns = predicted
print(confusion_matrix(y_true, y_pred))   # [[TN FP],[FN TP]]
# precision = TP/(TP+FP); recall = TP/(TP+FN); f1 balances both
print("precision:", round(precision_score(y_true, y_pred), 3))
print("recall   :", round(recall_score(y_true, y_pred), 3))
print("f1       :", round(f1_score(y_true, y_pred), 3))
