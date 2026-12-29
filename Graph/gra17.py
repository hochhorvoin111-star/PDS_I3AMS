"""Above and below average"""

import matplotlib.pyplot as plt

scores = [45, 80, 62, 90, 55, 73]
average = sum(scores) / len(scores)
colors = ["green" if s > average else "red" for s in scores]

plt.bar(range(1, len(scores) + 1), scores, color=colors)
plt.axhline(average, color="black", linestyle="--",
            label=f"Average: {average:.1f}")
plt.title("Scores")
plt.legend()

plt.savefig("Image/Above_and_below_average")
plt.show()