# Lesson 14: K-means clustering
# Section: 01 · Machine learning
# Run it:  python 14_k_means_clustering.py
# Or open the notebook in Google Colab (see the README).

from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
import numpy as np

# 150 points in 3 natural groups (labels ignored: unsupervised learning)
X, _ = make_blobs(n_samples=150, centers=3, random_state=7)
# Ask K-means to find 3 clusters
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)
# How many points landed in each cluster, and where the centers are
print("cluster sizes:", np.bincount(km.labels_).tolist())
print("centers:\n", km.cluster_centers_.round(2))
# Elbow method: inertia drops fast until the true k, then slowly
for k in [1, 2, 3, 4, 5]:
    print(k, round(KMeans(k, n_init=10, random_state=0).fit(X).inertia_, 1))
