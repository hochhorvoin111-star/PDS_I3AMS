"""Ridge and Lasso"""

import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Lasso, Ridge
from sklearn.model_selection import train_test_split

data = load_diabetes()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42)
names = np.array(data.feature_names)

for alpha in [0.01, 0.1, 1, 10]:
    ridge = Ridge(alpha=alpha).fit(X_train, y_train)
    lasso = Lasso(alpha=alpha).fit(X_train, y_train)
    print(f"alpha={alpha}")
    print(f"  Ridge R2: {ridge.score(X_test, y_test):.3f}")
    print(f"  Lasso R2: {lasso.score(X_test, y_test):.3f}")
    print("  Lasso zeroed:", names[lasso.coef_ == 0].tolist())