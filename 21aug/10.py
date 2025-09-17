import pandas as pd

# Step 1: Read CSV file
df = pd.read_csv("business.csv")

# Step 2: Add a new custom column (e.g. 'Membership Level')
df['Membership Level'] = 'Basic'  # Assigning default value to all rows

# You can also generate custom values based on conditions
# Example: Add a column that checks if subscription date is after 2021
df['Recent Customer'] = pd.to_datetime(df['Subscription Date']).dt.year > 2021

# Step 3: Display first 5 rows
print(df.head())

# Optional: Save to a new CSV
df.to_csv("updated_file.csv", index=False)
