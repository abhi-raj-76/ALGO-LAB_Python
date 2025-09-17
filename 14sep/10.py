import numpy as np
arr = np.array([3,1,4,1,5,9,2,6,5])
k = 3
top_k = np.partition(arr, -k)[-k:]
print("Top", k, "elements:", top_k)
print(np.partition(arr, -k))