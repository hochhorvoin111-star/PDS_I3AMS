"""Donut chart"""

import matplotlib.pyplot as plt

labels = ["Food", "Transport", "Internet", "Study", "Other"]
money = [40, 15, 10, 25, 10]

plt.pie(money, labels=labels, autopct="%1.0f%%",
        pctdistance=0.8, wedgeprops={"width": 0.4})
plt.text(0, 0, f"Total: {sum(money)}", ha="center", va="center")
plt.title("Monthly Spending")

plt.savefig("Image/Donut_chart")
plt.show()