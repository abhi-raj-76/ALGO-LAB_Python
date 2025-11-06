# plot a scatter plot showing the relationship between house area and price
import matplotlib.pyplot as plt
import numpy as np  
import pandas as pd

# create a DataFrame with random data
data = {
    'Area': np.random.randint(1000, 5000, 100),
    'Price': np.random.randint(100000, 500000, 100)
}
df = pd.DataFrame(data)

# plot a scatter plot
plt.scatter(df['Area'], df['Price'])
plt.title('House Area vs Price')
plt.xlabel('Area (sq ft)')
plt.ylabel('Price ($)')
plt.show()  
# save the plot as a PNG file    
plt.savefig('house_area_price.png')