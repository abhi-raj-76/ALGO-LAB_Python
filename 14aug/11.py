#create a dictionary which contains numbers between 1 to n as a keys and square of them as a value
def create_square_dict(n):
    return {i: i**2 for i in range(1, n+1)}

user_input = int(input("Enter a number: "))
result = create_square_dict(user_input)
print("Square dictionary:", result)
