import matplotlib.pyplot as plt
import numpy as np

x = np.array([2022, 2023, 2024, 2025, 2026])
y = np.array([30, 25, 28, 32, 30])

plt.plot(x, y)
plt.show()

plt.plot(y)
plt.show()