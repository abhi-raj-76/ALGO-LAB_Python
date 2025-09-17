def find_elements_appearing_twice(input_tuple):
    element_count = {}
    for elem in input_tuple:
        element_count[elem] = element_count.get(elem, 0) + 1
    return tuple(elem for elem in input_tuple if element_count[elem] == 2)

user_input = input("Enter a tuple of integers (comma-separated): ")
input_tuple = tuple(int(x.strip()) for x in user_input.split(","))
result = find_elements_appearing_twice(input_tuple)
print("Elements appearing exactly twice:", result)