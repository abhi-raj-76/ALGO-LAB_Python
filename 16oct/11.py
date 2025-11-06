# write a python program to plot multiple subplots and enable grid lines only on the first subplot
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)
fig, (ax1, ax2, ax3) = plt.subplots(3, 1)
ax1.plot(x, y1, 'r-')
ax1.set_title('Sine Wave')
ax1.grid(True)
ax2.plot(x, y2, 'g-')
ax2.set_title('Cosine Wave')    
ax2.grid(False)
ax3.plot(x, y3, 'b-')
ax3.set_title('Tangent Wave')
ax3.grid(False)
plt.tight_layout()
plt.show()
# save the plot as a PNG file
plt.savefig('multiple_subplots.png')
