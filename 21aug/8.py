import pandas as pd

df = pd.read_csv('business.csv')

# Display first row
print("First row of original data:")
print(df.iloc[0])  
print("\n" + "="*50 + "\n")

# First: Handle specific columns with appropriate fill values
df['Phone 2'] = df['Phone 2'].fillna('Unknown')
#remove rows with missing values in critical columns
df = df.dropna(subset=['Phone 1', 'Email'])

# Display the cleaned data
print("First 5 rows after cleaning:")
print(df.head())  
