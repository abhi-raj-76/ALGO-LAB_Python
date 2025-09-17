import pandas as pd


df = pd.read_csv("sample.csv")

# Sort by Salary in ascending order
df_sorted = df.sort_values(by='Salary', ascending=False)

print(df_sorted)
