import pandas as pd

# Read CSV file
df = pd.read_csv("sample.csv")
print(df)
# Apply a function to Salary column
df["Salary"] = df["Salary"].apply(lambda x: x * 1.10 if pd.notnull(x) else x)

print("After increasing salary by 10%:")
print(df)
