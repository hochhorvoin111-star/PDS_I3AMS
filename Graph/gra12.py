"""Math functions"""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2 * np.pi, 200)

plt.plot(x, np.sin(x), label="sin(x)")
plt.plot(x, np.cos(x), label="cos(x)")
plt.title("Sine and Cosine")
plt.grid(True)
plt.legend()

plt.savefig("Image/Math_functions")
plt.show()