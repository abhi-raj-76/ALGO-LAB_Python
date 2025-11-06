# write a python program to plot y = x^2 and y = x^3 on the same graph. add grid lines with color  = gray linestyle = -- and linewidth = 0.7
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-10, 10, 100)
y1 = x**2
y2 = x**3
plt.plot(x, y1, 'r-', label='y = x^2')
plt.plot(x, y2, 'b-', label='y = x^3')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Plot of y = x^2 and y = x^3')
plt.grid(color='gray', linestyle='--', linewidth=0.7)
plt.legend()
plt.show()
# save the plot as a PNG file
plt.savefig('y_squared_y_cubed.png')