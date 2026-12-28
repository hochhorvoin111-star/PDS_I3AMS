import matplotlib.pyplot as plt

activities = ["Sleep", "Study", "Coding", "Free time"]
hours = [8, 6, 4, 6]

plt.pie(hours, labels=activities, autopct="%1.1f%%", explode=[0, 0, 0.1, 0])
plt.title("My Day")

plt.savefig("Image/Pie chart.png")
plt.show()