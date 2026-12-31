"""KNN classifier"""
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scores = {k: cross_val_score(KNeighborsClassifier(k), X_train, y_train, cv=5).mean()
        for k in range(1, 16)}
best_k = max(scores, key=scores.get)

knn = KNeighborsClassifier(best_k).fit(X_train, y_train)
print("Best k:", best_k)
print("Test accuracy:", knn.score(X_test, y_test))