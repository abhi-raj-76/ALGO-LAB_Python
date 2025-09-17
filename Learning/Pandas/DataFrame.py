import pandas as pd
df = pd.read_csv('business.csv')
print(df)
print(df.head()) # first 5 rows
print(df.tail()) # last 5 rows
print(df.shape) # (rows, columns)
print(df.columns) # column names
print(df.info()) # summary of dataframe
print(df.describe()) # statistical summary of numerical columns
print(df['First Name']) # access a column

print("------------------------------------------------")
for index, row in df[['First Name','Last Name']].iterrows():  # iterate over a column
    print(row['First Name'], row['Last Name'])  

print(df.loc[2])  # access a row by index
print(df.iloc[2])  # access a row by position