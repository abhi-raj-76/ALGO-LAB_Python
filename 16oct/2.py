# plot a line showing daily sales of a shop for 7 days  label the axes, add a title, and change the line style to dashed
import matplotlib.pyplot as plt
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
sales = [1500, 200, 250, 300, 350, 400, 450]
plt.plot(days, sales, linestyle='--')
plt.title('Daily Sales')
plt.xlabel('Days')
plt.ylabel('Sales')
plt.show()  
# save the plot as a PNG file
plt.savefig('daily_sales.png')