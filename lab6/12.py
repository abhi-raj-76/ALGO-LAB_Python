import pandas as pd
import numpy as np

# Load CSV
df = pd.read_csv("sample.csv")

# Example: Assign weights to each row (you can customize this)
# Let's say we want to weight by 'Salary' (rows with higher salary more likely)
# Fill missing salaries with 0 to avoid issues
weights = df['Salary'].fillna(0)

# Randomly select 3 rows based on the weights
selected_rows = df.sample(n=3, weights=weights, random_state=42)

print(selected_rows)
