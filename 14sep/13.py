import numpy as np
arr = np.array([[1,9,3],[8,2,7],[4,6,5]])
for i, row in enumerate(arr):
    print(f"Row {i+1} max: {np.max(row)}")