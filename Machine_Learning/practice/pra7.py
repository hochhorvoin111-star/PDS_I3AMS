"""Exercise 7: Clustering"""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True)

ks = range(1, 9)
inertia = [KMeans(k, n_init=10, random_state=42).fit(X).inertia_ for k in ks]
plt.plot(ks, inertia, marker="o")
plt.xlabel("k")
plt.ylabel("inertia")
plt.title("Elbow method")
plt.show()

labels = KMeans(3, n_init=10, random_state=42).fit_predict(X)
print(pd.crosstab(y, labels, rownames=["species"], colnames=["cluster"]))