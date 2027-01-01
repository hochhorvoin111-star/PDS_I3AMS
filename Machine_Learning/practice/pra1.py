"""Explore the Iris data"""

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load the data
X, y = load_iris(return_X_y=True, as_frame=True)

# Shape, summary statistics and class counts
print(X.shape)
print(X.describe())
print(y.value_counts())

# Petal length vs petal width, colored by species
plt.scatter(X["petal length (cm)"], X["petal width (cm)"], c=y)
plt.xlabel("petal length (cm)")
plt.ylabel("petal width (cm)")
plt.title("Iris species")
plt.show()