import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = [1, 2, 3, 2, 4, 3, 5]

plt.plot(days, hours, marker="o", color="red",
        label="Hours")
plt.title("My Coding Hours")
plt.xlabel("Day")
plt.ylabel("Hours")
plt.grid(True)
plt.legend()

plt.savefig("Image/charts.png")
plt.show()