# create a pie chart showing the market share of different car brands. highlight the largest share and display percentage.
import matplotlib.pyplot as plt

labels = ['Brand A', 'Brand B', 'Brand C', 'Brand D', 'Brand E']
sizes = [40, 30, 20, 10, 45]
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen', 'lightpink']
explode = (0.1, 0, 0, 0, 0)  # explode 1st slice

plt.pie(sizes, explode=explode, labels=labels, colors=colors,
autopct='%1.1f%%', shadow=True, startangle=140)

plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.title('Market Share of Car Brands')
plt.show()
# save the plot as a PNG file
plt.savefig('car_brand_market_share.png')