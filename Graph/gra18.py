"""Two y-axes"""

import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
fig, ax1 = plt.subplots()
ax2 = ax1.twinx()

ax1.plot(days, [2, 4, 3, 5, 6], color="blue", marker="o")
ax2.plot(days, [1, 2, 2, 3, 4], color="brown", marker="s")
ax1.set_ylabel("Study hours", color="blue")
ax2.set_ylabel("Coffee cups", color="brown")
plt.title("Study vs Coffee")

plt.savefig("Image/Two_y-axes")
plt.show()