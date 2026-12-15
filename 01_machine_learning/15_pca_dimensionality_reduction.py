# Lesson 15: PCA (dimensionality reduction)
# Section: 01 · Machine learning
# Run it:  python 15_pca_dimensionality_reduction.py
# Or open the notebook in Google Colab (see the README).

from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

X, y = load_digits(return_X_y=True)        # 64 features per image
# Compress 64 pixel features into 10 new axes that keep the most variance
pca = PCA(n_components=10).fit(X)
# How much information survives the compression?
print("original features:", X.shape[1])
print("kept components  :", pca.n_components_)
print("variance kept    :", round(pca.explained_variance_ratio_.sum(), 3))
print("reduced shape    :", pca.transform(X).shape)
