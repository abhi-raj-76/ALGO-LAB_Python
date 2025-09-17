
def square_of_numbers(n):
    squares = []
    for i in range(1, n + 1):
        squares.append(i ** 2)
    return squares              
n = int(input("Enter a number: "))
squares = square_of_numbers(n)
print("Squares of numbers from 1 to", n, ":", squares)      

