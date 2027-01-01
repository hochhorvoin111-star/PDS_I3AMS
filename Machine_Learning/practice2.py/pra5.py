"""Clustering"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=500, centers=4, random_state=42)
ks = range(2, 11)
inertia, sil = [], []
for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    inertia.append(km.inertia_)
    sil.append(silhouette_score(X, km.labels_))

best_k = ks[int(np.argmax(sil))]
print("Best k:", best_k)

plt.plot(ks, inertia, "o-"); plt.title("Elbow"); plt.show()
plt.plot(ks, sil, "o-"); plt.title("Silhouette"); plt.show()

labels = KMeans(n_clusters=best_k, n_init=10, random_state=42).fit_predict(X)
plt.scatter(X[:, 0], X[:, 1], c=labels); plt.show()