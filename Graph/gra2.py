import matplotlib.pyplot as plt

Days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
Hours = [2, 3, 1, 4, 3, 5, 2]

plt.plot(Days, Hours, marker="o", color="yellow",
        label="Hours")
plt.title("My Study Hours")
plt.xlabel("Days")
plt.ylabel("Hours")
plt.grid(True)
plt.legend()

plt.savefig("Image/line_charts.png")
plt.show()