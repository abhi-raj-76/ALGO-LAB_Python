# create a 2*2 subplot layout showing-
# line plot
# bar chart
# scatter plot
# histogram
import matplotlib.pyplot as plt
import numpy as np  
import pandas as pd

# create a DataFrame with random data
data = {
    'Area': np.random.randint(100, 500, 100),
    'Price': np.random.randint(100, 500, 100)
}
df = pd.DataFrame(data)

# create a 2*2 subplot layout
fig, axs = plt.subplots(2, 2, figsize=(12, 10))

# line plot
axs[0, 0].plot(df['Area'], df['Price'])
axs[0, 0].set_title('Line Plot')
axs[0, 0].set_xlabel('Area (sq ft)')
axs[0, 0].set_ylabel('Price ($)')

# bar chart
axs[0, 1].bar(df['Area'], df['Price'])
axs[0, 1].set_title('Bar Chart')
axs[0, 1].set_xlabel('Area (sq ft)')
axs[0, 1].set_ylabel('Price ($)')

# scatter plot
axs[1, 0].scatter(df['Area'], df['Price'])
axs[1, 0].set_title('Scatter Plot')
axs[1, 0].set_xlabel('Area (sq ft)')
axs[1, 0].set_ylabel('Price ($)')

# histogram
axs[1, 1].hist(df['Price'], bins=20)
axs[1, 1].set_title('Histogram')
axs[1, 1].set_xlabel('Price ($)')
axs[1, 1].set_ylabel('Frequency')

plt.tight_layout()
plt.show()  
# save the plot as a PNG file
plt.savefig('subplot_layout.png')