"""Scaling and logistic regression"""

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)   # 0 = malignant, 1 = benign
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

for model in [LogisticRegression(max_iter=10000),
              make_pipeline(StandardScaler(), LogisticRegression())]:
    pred = model.fit(X_train, y_train).predict(X_test)
    print(confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, digits=3))