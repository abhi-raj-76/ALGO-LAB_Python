import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'London', 'Paris', 'Tokyo']
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

df['code'] = [1, 2, 3, 4]
print("\nAfter adding Salary:")
print(df)