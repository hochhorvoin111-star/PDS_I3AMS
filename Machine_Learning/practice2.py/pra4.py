"""Decision tree and random forest"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

data = load_wine()
X, y = data.data, data.target
tree = DecisionTreeClassifier(random_state=42)
forest = RandomForestClassifier(random_state=42)

print("Tree:", cross_val_score(tree, X, y, cv=5).mean())
print("Forest:", cross_val_score(forest, X, y, cv=5).mean())

forest.fit(X, y)
order = np.argsort(forest.feature_importances_)
plt.barh(np.array(data.feature_names)[order], forest.feature_importances_[order])
plt.tight_layout(); plt.show()