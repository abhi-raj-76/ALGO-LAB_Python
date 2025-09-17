import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'London', 'Paris', 'Tokyo']
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

df_new = df.drop('Age', axis=1)
print("\nAfter dropping 'Age' column:")
print(df_new)