import pandas as pd
df = pd.read_csv('sample.csv')
print(df)
print("+\n"+"-"*20+"\n+")
df = df.drop_duplicates()
print(df)