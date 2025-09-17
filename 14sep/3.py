import numpy as np

original_array = np.array([1.7, 2.3, 3.9, 4.1, 5.8])
print("Original:", original_array, original_array.dtype)

converted_array = original_array.astype(np.int32)
print("Converted:", converted_array, converted_array.dtype)