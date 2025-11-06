# create a line graph with different line styles like solid, dashed, and dotted 
import matplotlib.pyplot as plt
import numpy as np    

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, linestyle='-', label='Solid Line')
plt.plot(x, y2, linestyle='--', label='Dashed Line')
plt.plot(x, y1 + 0.5, linestyle=':', label='Dotted Line')

plt.title('Line Styles')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.legend()
plt.show()
# save the plot as a PNG file
plt.savefig('line_styles.png')  
  