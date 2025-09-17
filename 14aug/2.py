numbers = input("Enter a list of integers separated by commas: ").split(",")
print(numbers)
numbers = [int(num) for num in numbers if int(num) % 2 != 0]
print("List after removing even numbers:", numbers)

