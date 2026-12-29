"""Lists of pairs"""

import matplotlib.pyplot as plt

data = [("Jan", 12), ("Feb", 18), ("Mar", 9), ("Apr", 22)]
months, values = [], []

for month, value in data:
    months.append(month)
    values.append(value)

plt.bar(months, values)
plt.title("Monthly Values")

plt.savefig("Image/Lists_of_pairs")
plt.show()