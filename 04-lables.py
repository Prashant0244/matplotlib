import matplotlib.pyplot as plt
import numpy as np

x = np.array([2021, 2022, 2023, 2024])
y1 = np.array([20, 25, 30, 25])
y2 = np.array([18, 21, 32, 27])

line_style = dict(
                marker = ".",
                markersize = 20, # markersize = ms
                markerfacecolor = '#2761e8', # markerfacecolor = mfc
                markeredgecolor = 'red', # markeredgecolor = mec
                linestyle = 'solid', # linestyle = 'solid' (default) | dashed | dotted | dashdot | none
                linewidth = 2,
                )

plt.title('Class Size', fontsize = 25,
                        fontfamily = 'Arial',
                        fontweight = 'bold',
                        color = '#273ca3')

plt.xlabel('Year', fontsize = 20,
                   fontfamily = 'Arial',
                   fontweight = 'bold',
                   color = '#2dbefc')

plt.ylabel('Students', fontsize = 20,
                   fontfamily = 'Arial',
                   fontweight = 'bold',
                   color = '#2dbefc')

plt.tick_params(axis='both', colors = '#2dbefc')

plt.plot(x, y1, color = 'gray', **line_style)
plt.plot(x, y2, color = 'blue', **line_style)

plt.xticks(x)

plt.show()
