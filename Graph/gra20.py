"""Population (approximate, in millions)"""

import matplotlib.pyplot as plt

countries = ["Laos", "Cambodia", "Malaysia", "Thailand", "Vietnam"]
population = [8, 17, 35, 72, 101]

bars = plt.barh(countries, population)
plt.bar_label(bars, padding=3)
plt.xlim(0, 115)
plt.title("Population (millions)")
plt.tight_layout()
plt.show()