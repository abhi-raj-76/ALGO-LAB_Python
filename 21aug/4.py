import pandas as pd

# 1️⃣ Create a simple Series (1D data)
students = pd.Series(["A", "B", "C", "A", "B", "C"])
print("Original Series:")
print(students)

# 2️⃣ Create a mapping dictionary
grade_mapping = {
    "A": "Excellent",
    "B": "Good",
    "C": "Average"
}

# 3️⃣ Use map() to link and replace values
mapped_students = students.map(grade_mapping)

print("\nMapped Series:")
print(mapped_students)
