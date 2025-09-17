import numpy as np
arr = np.array([1,2,3,4])
arr_copy = arr.copy()
arr_view = arr.view()
arr[0] = 99
print("Original:", arr)
print("Copy:", arr_copy)
print("View:", arr_view)