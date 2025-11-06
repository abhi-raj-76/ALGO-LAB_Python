# plot y = tanx for x between -pi/2 and pi/2
# add grid lines to help visualize the asymptotes
# customize grid color and style to make it clear
import matplotlib.pyplot as plt
import numpy as np  
x = np.linspace(-np.pi/2 + 0.1, np.pi/2 - 0.1, 100)
y = np.tan(x)
plt.plot(x, y, 'r-')
plt.ylim(-10, 10)
plt.xlabel('x')
plt.ylabel('tan(x)')
plt.title('Plot of y = tan(x)')     
plt.grid(color='blue', linestyle='--', linewidth=0.7)
plt.axhline(0, color='black',linewidth=0.5, ls='--')
plt.axvline(0, color='black',linewidth=0.5, ls='--')
plt.show()
# save the plot as a PNG file
plt.savefig('tanx_plot.png')