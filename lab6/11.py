import pandas as pd

# Read both CSV files
df1 = pd.read_csv("file1.csv")
df2 = pd.read_csv("file2.csv")

# Merge on the 'Name' column
merged_df = pd.merge(df1, df2, on="Name", how="inner")

print("Merged DataFrame:")
print(merged_df)
