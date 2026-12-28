# Bar charts => Compare categories of data by representing each layer with a bar

import matplotlib.pyplot as plt
import numpy as np

categories = np.array(["Grains", "Fruit", "Vegetables", "Protein", "Dairy", "Sweets"])
values = np.array([4, 2, 4, 2, 2, 1])

plt.bar(categories, values, color='skyblue')
# plt.barh(categories, values, color='skyblue')

plt.title('Daily Consumption', fontsize=20)
plt.xlabel('Foods', fontsize=15)
plt.ylabel('Quantity', fontsize=15)

plt.show()

