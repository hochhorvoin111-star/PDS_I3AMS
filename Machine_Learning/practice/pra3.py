"""Exercise 3: Regression"""
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

for model in (LinearRegression(), Ridge(alpha=0.1)):
    pred = model.fit(X_train, y_train).predict(X_test)
    print(type(model).__name__)
    print("  MAE:", mean_absolute_error(y_test, pred))
    print("  R2:", r2_score(y_test, pred))