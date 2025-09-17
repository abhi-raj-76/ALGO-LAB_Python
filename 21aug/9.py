# read csv file and fill the empty values using mean median mode or any other value   
import pandas as pd

# 1. Read CSV file
df = pd.read_csv("business.csv")

print("Original DataFrame with Missing Values:")
print(df)

# 2. Fill missing values with MEAN (for numeric columns)
df_mean = df.fillna(df.mean(numeric_only=True))

print("\nAfter Filling Missing Values with MEAN:")
print(df_mean)

# 3. Fill missing values with MEDIAN
df_median = df.fillna(df.median(numeric_only=True))

print("\nAfter Filling Missing Values with MEDIAN:")
print(df_median)

# 4. Fill missing values with MODE (most frequent value)
# mode() returns a DataFrame, so we use .iloc[0] to get first row
df_mode = df.fillna(df.mode().iloc[0])

print("\nAfter Filling Missing Values with MODE:")
print(df_mode)

# 5. Fill missing values with a CUSTOM VALUE (e.g., 0 or "Unknown")
df_custom = df.fillna(0)  # replace NaN with 0
print("\nAfter Filling Missing Values with Custom Value (0):")
print(df_custom)

