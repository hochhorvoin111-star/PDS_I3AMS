"""Stacked bar chart"""

import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
study = [3, 2, 4, 3, 5]
coding = [1, 3, 2, 4, 2]

plt.bar(days, study, label="Study")
plt.bar(days, coding, bottom=study, label="Coding")
plt.title("Daily Hours")
plt.ylabel("Hours")
plt.legend()

plt.savefig("Image/Stacked_bar_chart")
plt.show()