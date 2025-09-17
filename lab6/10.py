import pandas as pd

# Read your CSV file
df = pd.read_csv("sample.csv")

# Mean of a column
print("Average Salary:", df["Salary"].mean())

# Sum of a column
print("Total Salary:", df["Salary"].sum())

# Maximum value
print("Max Age:", df["Age"].max())

# Minimum value
print("Min Age:", df["Age"].min())

# Count of non-null values
print("Number of people with salary:", df["Salary"].count())
