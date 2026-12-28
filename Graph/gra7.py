import matplotlib.pyplot as plt

ages = [18, 19, 19, 20, 20, 20, 21, 22, 22, 23, 25, 27, 30]

plt.hist(ages, bins=5, edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")

plt.savefig("Image/Histogram.png")
plt.show()