import pandas as pd

# Read CSV file
df = pd.read_csv("sample.csv")

for col in df.columns:
    print(f"Column: {col}")
    print(df[col].values)  # Prints all values in this column
    print("-" * 30)
