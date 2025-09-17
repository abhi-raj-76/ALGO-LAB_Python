import numpy as np
matrix = np.array([[3,9,1],[8,2,7],[4,6,5]])
for i in range(len(matrix)):
    min_idx = np.argmin(matrix[i])
    matrix[i][min_idx] = -99
print("Matrix with min replaced:\n", matrix)