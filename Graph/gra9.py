"""Horizontal bar chart"""

import matplotlib.pyplot as plt

languages = ["PHP", "C++", "Java", "JavaScript", "Python"]
popularity = [30, 50, 60, 80, 90]

plt.barh(languages, popularity)
plt.title("Language Popularity")
plt.xlabel("Popularity")
plt.tight_layout()

plt.savefig("Image/Horizontal_bar_chart.png")
plt.show()