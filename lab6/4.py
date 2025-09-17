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

# Find max value in 'Age'
max_age = df['Age'].max()
print("\nMaximum Age:", max_age)

# Find max value in 'Salary'
max_salary = df['Salary'].max()
print("Maximum Salary:", max_salary)
