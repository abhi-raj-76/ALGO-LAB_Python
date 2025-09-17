import pandas as pd

# Sample data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'Salary': [50000, 60000, 55000, 62000]
}

df = pd.DataFrame(data)
print("Data:")
print(df)

# Find min value in 'Age'
min_age = df['Age'].min()
print("\nMinimum Age:", min_age)

# Find min value in 'Salary'
min_salary = df['Salary'].min()
print("Minimum Salary:", min_salary)
