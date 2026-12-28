import matplotlib.pyplot as plt

subjects = ["Math", "Pysics", "English", "Programming"]
scores = [80, 65, 75, 90]

bars = plt.bar(subjects, scores, color=["blue", "orange", "green", "red"])
plt.bar_label(bars)
plt.title("My Scores")
plt.ylabel("Score")
plt.ylim(0, 100)

plt.savefig("Image/Bar chart.png")
plt.show()