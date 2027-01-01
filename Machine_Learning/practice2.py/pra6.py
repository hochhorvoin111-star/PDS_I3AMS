"""Digit recognition"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_digits(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

pipe = Pipeline([("scale", StandardScaler()), ("pca", PCA()), ("svc", SVC())])
grid = GridSearchCV(pipe, {"pca__n_components": [30, 40, 50],
                           "svc__C": [1, 10, 100],
                           "svc__gamma": ["scale", 0.01, 0.001]}, cv=5)
grid.fit(X_train, y_train)
pred = grid.predict(X_test)
print(grid.best_params_)
print("Test accuracy:", grid.score(X_test, y_test))

for i in np.where(pred != y_test)[0][:5]:
    plt.imshow(X_test[i].reshape(8, 8), cmap="gray_r")
    plt.title(f"true {y_test[i]}, predicted {pred[i]}"); plt.show()