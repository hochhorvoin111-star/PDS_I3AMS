"""Highlight the maximum"""

import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6, 7]
temps = [31, 33, 32, 35, 34, 30, 29]
hottest = max(temps)
day = days[temps.index(hottest)]

plt.plot(days, temps, marker="o")
plt.scatter(day, hottest, color="red", zorder=3)
plt.annotate(f"Hottest: {hottest}°C", xy=(day, hottest),
            xytext=(day + 0.7, hottest), arrowprops={"arrowstyle": "->"})
plt.title("Weekly Temperature")
plt.xlabel("Day")
plt.ylabel("°C")

plt.savefig("Image/Highlight_the_maximum")
plt.show()
