"""Fill between"""

import matplotlib.pyplot as plt
import numpy as np

months = np.arange(1, 7)
income = np.array([500, 600, 550, 700, 650, 800])
expenses = np.array([400, 450, 600, 500, 550, 600])

plt.plot(months, income, label="Income")
plt.plot(months, expenses, label="Expenses")
plt.fill_between(months, income, expenses, where=income >= expenses,
                color="green", alpha=0.3, interpolate=True, label="Profit")
plt.fill_between(months, income, expenses, where=income < expenses,
                color="red", alpha=0.3, interpolate=True, label="Loss")
plt.title("Income vs Expenses")
plt.xlabel("Month")
plt.legend()

plt.savefig("Image/Fill_between")
plt.show()