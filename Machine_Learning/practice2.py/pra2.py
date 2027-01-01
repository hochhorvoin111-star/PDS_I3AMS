"""KNN"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

ks = range(1, 21)
scores = [cross_val_score(KNeighborsClassifier(k), X_train, y_train, cv=5).mean() for k in ks]
best_k = ks[int(np.argmax(scores))]
model = KNeighborsClassifier(best_k).fit(X_train, y_train)
print("Best k:", best_k, "Test accuracy:", model.score(X_test, y_test))

plt.plot(ks, scores, "o-")
plt.xlabel("k"); plt.ylabel("Cross-validation accuracy"); plt.show()