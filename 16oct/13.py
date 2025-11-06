# create a grid plot where only the x-axis grid lines are shown
# use a dottted linestyle and green color fo the grid.
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y, 'r-')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.title('Sine Wave with X-axis Grid Lines')
plt.grid(axis='x', color='green', linestyle=':', linewidth=0.7)
plt.show()
# save the plot as a PNG file
plt.savefig('sine_wave_x_grid.png')