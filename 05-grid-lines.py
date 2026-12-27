# grid() => Helps make plot easier to read by adding reference lines.

import matplotlib.pyplot as plt
import numpy as np

x = [2021, 2022, 2023, 2024, 2025]
y = [25, 28, 24, 30, 31]

plt.grid(axis='y',
         linewidth = 2,
         color = 'lightgrey',
         linestyle = 'dashed')

plt.plot(x, y)
plt.show()