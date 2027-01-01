"""Cleaning messy data"""

import numpy as np
from sklearn.datasets import load_iris
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

X, y = load_iris(return_X_y=True, as_frame=True)
rng = np.random.default_rng(42)
X_messy = X.mask(rng.random(X.shape) < 0.10)   # about 10% missing
print(X_messy.isna().sum())

for name, data in [("Original", X), ("Messy", X_messy)]:
    X_train, X_test, y_train, y_test = train_test_split(
        data, y, test_size=0.2, random_state=42, stratify=y)
    model = make_pipeline(SimpleImputer(strategy="mean"),
                          LogisticRegression(max_iter=1000))
    model.fit(X_train, y_train)
    print(f"{name} accuracy: {model.score(X_test, y_test):.3f}")