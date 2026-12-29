"""Random data"""

import matplotlib.pyplot as plt
import numpy as np

data = np.random.normal(loc=50, scale=10, size=1000)

plt.hist(data, bins=30, edgecolor="black")
plt.axvline(data.mean(), color="red", label=f"Mean: {data.mean():.1f}")
plt.title("Normal Distribution")
plt.legend()

plt.savefig("Image/Random_data")
plt.show()