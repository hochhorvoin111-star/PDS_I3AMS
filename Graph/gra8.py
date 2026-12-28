from pathlib import Path
import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2, figsize=(10, 8))

ax[0, 0].plot(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            [2, 3, 1, 4, 3, 5, 2], marker="o")
ax[0, 0].set_title("Study Hours")

bars = ax[0, 1].bar(["Math", "Physics", "English", "Programming"],
                    [80, 65, 75, 90], color=["blue", "orange", "green", "red"])
ax[0, 1].bar_label(bars)
ax[0, 1].set_ylim(0, 100)
ax[0, 1].set_title("Scores")

ax[1, 0].pie([8, 6, 4, 6], labels=["Sleep", "Study", "Coding", "Free time"],
            autopct="%1.1f%%", explode=[0, 0, 0.1, 0])
ax[1, 0].set_title("My Day")

ax[1, 1].scatter([1, 2, 3, 4, 5, 6], [45, 55, 60, 70, 80, 88])
ax[1, 1].set_title("Study vs Score")
ax[1, 1].grid(True)

plt.tight_layout()

folder = Path(__file__).resolve().parent.parent / "Image"
folder.mkdir(exist_ok=True)
plt.savefig(folder / "dashboard.png")
plt.show()