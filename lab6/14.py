import pandas as pd


df = pd.read_csv("sample.csv")

# Transpose the DataFrame (rows become columns and columns become rows)
df_transposed = df.T

print(df_transposed)
