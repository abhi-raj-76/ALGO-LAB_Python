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

# Calculate average of 'Age' column
avg_age = df['Age'].mean()
print("\nAverage Age:", avg_age)

# Calculate average of 'Salary' column
avg_salary = df['Salary'].mean()
print("Average Salary:", avg_salary)
