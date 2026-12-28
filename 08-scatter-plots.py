# Scatter Graphs => Show relationship between two variables
#                   Helps to identify a corelation (+, -, None)
#                   Example:- Study Hours vs Test Scores

import numpy as np
import matplotlib.pyplot as plt

x1 = np.array([0, 1, 1, 2, 3, 4, 5, 5, 6, 7, 8]) # Hours Studied
y1 = np.array([55, 58, 60, 64, 68, 70, 72, 73, 76, 79, 82]) # Grade

x2 = np.array([0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 8]) # Hours Studied
y2 = np.array([50, 55, 60, 62, 70, 75, 78, 80, 86, 89, 92]) # Grade

plt.scatter(x1, y1, color='blue',
                  alpha=.5,
                  s=50,
                  label='Class A')

plt.scatter(x2, y2, color='red',
                  alpha=.5,
                  s=50,
                  label='Class B')

plt.title('Test Scores', fontsize=20)
plt.xlabel('Hours Studied')
plt.ylabel('Grade')

plt.legend()

plt.show()