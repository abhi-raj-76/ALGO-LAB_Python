import numpy as np
a = np.array([1,2,3])
b = np.array([4,5,6])
print("Stack:", np.stack((a,b)))
print("HStack:", np.hstack((a,b)))
print("VStack:", np.vstack((a,b)))
print("DStack:", np.dstack((a,b)))