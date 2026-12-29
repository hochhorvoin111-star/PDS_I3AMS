"""Grouped bar chart"""

import matplotlib.pyplot as plt
import numpy as np

subjects = ["Math", "Physics", "Programming"]
sem1 = [70, 65, 85]
sem2 = [82, 75, 92]
x = np.arrange(len(subjects))
width = 0.4

plt.bar(x - width/2, sem1, width, label="Semester 1")
plt.bar(x + width/2, sem1, width, label="Semester 1")
plt.xticks(x, subjects)
plt.title("Semester Comparison")
plt.legend()

plt.savefig("Image/Grouped_bar_chart.png")