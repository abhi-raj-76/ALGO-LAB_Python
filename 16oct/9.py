# visualize sales of two products (A and B) across 4 regions using a stacked bar chart
import matplotlib.pyplot as plt
import numpy as np  
regions = ['North', 'South', 'East', 'West']
sales_A = [150, 200, 250, 300]
sales_B = [100, 150, 200, 250]  
bar_width = 0.5
r1 = np.arange(len(regions))
r2 = [x + bar_width for x in r1]
plt.bar(r1, sales_A, color='b', width=bar_width, label='Product A')
plt.bar(r1, sales_B, bottom=sales_A, color='r', width=bar_width, label='Product B')
plt.xticks(r1, regions)
plt.title('Sales of Products A and B by Region')
plt.xlabel('Regions')
plt.ylabel('Sales')
plt.legend()
plt.show()  
# save the plot as a PNG file
plt.savefig('stacked_sales.png')
  