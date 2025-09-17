import pandas as pd

# Sample data
data = {
    'Height': [150, 160, 170, 180, 190],
    'Weight': [50, 55, 60, 65, 70],
    'Age': [10, 15, 20, 25, 30]
}

df = pd.DataFrame(data)
print("Data:")
print(df)

# Calculate correlation
print("\nCorrelation Matrix:")
print(df.corr())
