import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
coding = [2, 3, 1, 4, 3]
gaming = [1, 2, 3, 1, 4]

plt.plot(days, coding, color="blue", linestyle="-", label="Coding")
plt.plot(days, gaming, color="red", linestyle="--", label="Gaming")
plt.title("Coding vs Gaming")
plt.xlabel("Day")
plt.ylabel("Hours")
plt.legend()

plt.savefig("Image/two_lines.png")
plt.show()