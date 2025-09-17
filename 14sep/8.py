import numpy as np
A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
print("Dot product:\n", np.dot(A,B))
print("Transpose A:\n", np.transpose(A))
print("Inverse A:\n", np.linalg.inv(A))
print("Determinant A:", np.linalg.det(A))
print("Flatten A:", A.flatten())