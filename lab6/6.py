import pandas as pd

# Read CSV file
df = pd.read_csv("sample.csv")

for index, row in df.iterrows():
    print(f"Row {index}: Name={row['Name']}, Age={row['Age']}, City={row['City']}, Salary={row['Salary']}")
