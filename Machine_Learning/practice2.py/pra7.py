"""Polynomial regression and overfitting"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures

np.random.seed(42)
x = np.linspace(-3, 3, 100)
y = x**2 + np.random.randn(100)
X = x.reshape(-1, 1)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

plt.scatter(x, y, s=10, color="gray")
for degree in [1, 2, 15]:
    model = make_pipeline(PolynomialFeatures(degree), LinearRegression())
    model.fit(X_train, y_train)
    train_mse = mean_squared_error(y_train, model.predict(X_train))
    test_mse = mean_squared_error(y_test, model.predict(X_test))
    print(f"Degree {degree}: train MSE {train_mse:.2f}, test MSE {test_mse:.2f}")
    plt.plot(x, model.predict(X), label=f"degree {degree}")
plt.legend()
plt.show()