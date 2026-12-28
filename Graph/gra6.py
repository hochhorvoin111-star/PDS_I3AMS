import matplotlib.pyplot as plt

study = [1, 2, 3, 4, 5, 6]
scores = [45, 55, 60, 70, 80, 88]

plt.scatter(study, scores)
plt.title("Study Hours vs Exam Score")
plt.xlabel("Study hours")
plt.ylabel("Score")
plt.grid(True)

plt.savefig("Image/Scatter plot.png")
plt.show()