import numpy as np
arr = np.array([[10,1,2],[1,3,3],[2,5,4],[4,11,6]])
sorted_arr = arr[arr[:,1].argsort()]
print("Sorted by second column:\n", sorted_arr)