"""Mini project"""

from pathlib import Path
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = []

for day in days:
    hours.append(float(input(f"Study hours on {day}: ")))

average = sum(hours) / len(hours)

plt.plot(days, hours, marker="o", label="Hours")
plt.axhline(average, color="red", linestyle="--",
            label=f"Average: {average:.1f}")
plt.title("My Study Week")
plt.ylabel("Hours")
plt.legend()

folder = Path(__file__).resolve().parent.parent / "Image"
folder.mkdir(exist_ok=True)
plt.savefig(folder / "study_week.png")
plt.show()