import numpy as np

# 1. Euclidean distance
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])
euclidean_distance = np.linalg.norm(v1 - v2)
print("Euclidean Distance:", euclidean_distance)

# 2a. Square without vectorization
arr = np.array([1, 2, 3, 4])
squared_loop = np.array([x**2 for x in arr])
print("Squared (Loop):", squared_loop)

# 2b. Square with vectorization
squared_vectorized = arr ** 2
print("Squared (Vectorized):", squared_vectorized)

# 2c. Sum of two arrays
arr2 = np.array([5, 6, 7, 8])
sum_arrays = arr + arr2
print("Sum of Arrays:", sum_arrays)

# 3. Structured array with fields
data = np.array([(1, 'Alice', 25), (2, 'Bob', 17)],
                dtype=[('id', 'i4'), ('name', 'U10'), ('age', 'i4')])
print("Structured Array:", data)

# 4. Print only name fields
print("Names:", data['name'])

# 5. Categorize Major/Minor
ages = np.array([10, 15, 20, 25, 17])
category = np.where(ages < 18, 'Minor', 'Major')
print("Categories:", category)

# 6. Extract every alternate row and column
mat = np.arange(1, 26).reshape(5, 5)
print("Alternate Rows & Columns:\n", mat[::2, ::2])

# 7. Extract 3x3 submatrix from 5x5
print("3x3 Submatrix:\n", mat[1:4, 1:4])

# 8. Centering data
data2 = np.array([[1, 2], [3, 4]])
feature_mean = np.mean(data2, axis=0)
centered_data = data2 - feature_mean
print("Centered Data:\n", centered_data)

# 9. Aggregate functions
print("Max:", np.max(mat))
print("Min:", np.min(mat))
print("Sum:", np.sum(mat))
print("Mean:", np.mean(mat))
print("Std Dev:", np.std(mat))
print("Row-wise Sum:", np.sum(mat, axis=1))
print("Column-wise Sum:", np.sum(mat, axis=0))

# 10a. Random floats
print("Random Floats:", np.random.rand(5))

# 10b. Random integers
print("Random Integers:", np.random.randint(1, 10, 5))

# 10c. Normal distribution
print("Normal Distribution:", np.random.normal(0, 1, 5))

# 10d. Random choice
print("Random Choice:", np.random.choice(arr, 3))

# 10e. Random seed
np.random.seed(42)
print("Random with Seed:", np.random.rand(3))

# 11. Count elements divisible by 3
rand_arr = np.random.randint(1, 100, 100)
count_div3 = np.sum(rand_arr % 3 == 0)
print("Divisible by 3 Count:", count_div3)

# 12. Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("Matrix Multiplication:\n", np.dot(A, B))

# 13. 6x6 matrix with ones on border
border_matrix = np.ones((6, 6))
border_matrix[1:-1, 1:-1] = 0
print("Border Matrix:\n", border_matrix)

# 14. Eigen values and vectors
M = np.array([[4, 2, 1], [2, 3, 0], [1, 0, 2]])
eigen_values, eigen_vectors = np.linalg.eig(M)
print("Eigenvalues:", eigen_values)
print("Eigenvectors:\n", eigen_vectors)

# 15. Random symmetric matrix
sym_matrix = np.random.randint(1, 10, (3, 3))
sym_matrix = (sym_matrix + sym_matrix.T) // 2
print("Symmetric Matrix:\n", sym_matrix)
print("Median Entire Matrix:", np.median(sym_matrix))
print("Median Row-wise:", np.median(sym_matrix, axis=1))
print("Median Column-wise:", np.median(sym_matrix, axis=0))
