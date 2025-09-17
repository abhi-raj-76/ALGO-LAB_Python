# a) Negative Slicing
import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])
print("Original array:", arr)
print("Last 3 elements:", arr[-3:])
print("All except last 2:", arr[:-2])
print("From -5 to -2:", arr[-5:-2])

# b) Slicing with Step Size
print("Every 2nd element:", arr[::2])
print("Every 3rd element:", arr[::3])
print("Reverse array:", arr[::-1])
print("Every 2nd from index 1 to 7:", arr[1:8:2])