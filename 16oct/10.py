# plot sales and profit on the same graph using two y-axes(left = sales, right = profit) and with x axes as months
import matplotlib.pyplot as plt
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [2000, 3000, 4000, 5000, 6000, 7000]
profit = [500, 700, 800, 900, 1000, 1200]   
fig, ax1 = plt.subplots()
ax1.plot(months, sales, 'g-')
ax1.set_xlabel('Months')
ax1.set_ylabel('Sales', color='g')
ax2 = ax1.twinx()
ax2.plot(months, profit, 'b-')
ax2.set_ylabel('Profit', color='b')
plt.title('Monthly Sales and Profit')
plt.show()
# save the plot as a PNG file
plt.savefig('sales_profit.png')