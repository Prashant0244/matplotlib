# Pie Charts => Circular charts divided into slices to show percentages of total.
#               Good for visualizing distribution among categories.

import numpy as np
import matplotlib.pyplot as plt

categories = ['Freshman', 'Sophomores', 'Juniors', 'Seniors']
values = np.array([300, 250, 275, 225])
colors = ['red', 'green', 'blue', 'orange']

plt.pie(values, labels=categories,
                autopct='%1.1f%%',
                colors=colors,
                explode=[0, 0, 0, 0.1],
                shadow=True,
                startangle=90)

plt.title('College', fontsize=20, fontfamily='Arial')

plt.show()