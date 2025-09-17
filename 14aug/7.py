def rotate_tuple(input_tuple, n):
    n = n % len(input_tuple)  # Handle cases where n > length of tuple
    return input_tuple[-n:] + input_tuple[:-n]

user_input = input("Enter a tuple of integers (comma-separated): ")
input_tuple = tuple(int(x.strip()) for x in user_input.split(","))
n = int(input("Enter the number of positions to rotate: "))
result = rotate_tuple(input_tuple, n)
print("Rotated tuple:", result) 

