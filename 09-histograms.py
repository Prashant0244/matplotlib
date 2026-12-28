# Histogram => A visual representation of the distribution of quantitative data.
#              They groups values into bins (intervals)
#              and count how many fall in each range.

import numpy as np
import matplotlib.pyplot as plt

scores = np.random.normal(loc=80, scale=10, size=100)
scores = np.clip(scores, 0, 100) # scores won't go below 0 and more than 100

plt.hist(scores, bins=10,
                 color='lightgreen',
                 edgecolor='black')

plt.title('Exam Scores')
plt.xlabel('Scores')
plt.ylabel('# of students')

plt.show()
